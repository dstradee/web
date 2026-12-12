#!/usr/bin/env python3
"""
DSTRADE - Generación Incremental por Bloques Pedagógicos
=========================================================

Genera episodios educativos divididos en bloques independientes con:
- Timeout individual por bloque (180s por llamada a IA)
- Guardado incremental de progreso
- Reanudación parcial tras interrupciones
- Validación por bloque

Uso:
    python _scripts/generar_incremental.py --tema "Título" --archivo investigacion.md --bloque 1
    python _scripts/generar_incremental.py --tema "Título" --archivo investigacion.md --bloque 2
"""

import argparse
import os
import sys
import json
import re
import time
from datetime import datetime
from pathlib import Path

# Configuración de rutas
BASE_DIR = Path(r"X:\DSTRADE")
PLANTILLA_DIR = BASE_DIR / "_plantilla_yt"
EPISODIOS_DIR = PLANTILLA_DIR / "episodios"

LLM_BASE_URL = "http://127.0.0.1:31415/v1"
API_KEY = os.environ.get("FREELLM_API_KEY") or os.environ.get("FREELLMAPI_KEY")

# Timeout por bloque (segundos) - más razonable para llamadas individuales
BLOQUE_TIMEOUT = 180  # 3 minutos por bloque pedagógico

# Configuración de bloques pedagógicos estándar
BLOQUES_STD = {
    1: {"nombre": "Introduccion_Contexto", "componentes": ["portada", "concept-card"]},
    2: {"nombre": "Fundamentos_Conceptos", "componentes": ["concept-card", "definition-card"]},
    3: {"nombre": "Funcionamiento_Principal", "componentes": ["footprint", "volume_profile"]},
    4: {"nombre": "Lectura_Mercado", "componentes": ["analysis-card", "dom"]},
    5: {"nombre": "Ejemplos_Practicos", "componentes": ["chart-card", "chart-card"]},
    6: {"nombre": "Errores_Cierre", "componentes": ["key-points-card", "diagram-card", "cierre"]}
}


def check_auth():
    if not API_KEY:
        print("[ERROR] FREELLM_API_KEY no configurada")
        return False
    return True


def get_model():
    """Obtiene el mejor modelo disponible."""
    import urllib.request
    url = f"{LLM_BASE_URL}/models"
    try:
        req = urllib.request.Request(url)
        req.add_header("Authorization", f"Bearer {API_KEY}")
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode('utf-8'))
            models = [m.get('id') for m in data.get('data', []) if m.get('id')]
            
            for model in models:
                if "nemotron" in model.lower() and "bolt" in model.lower():
                    return model
            for model in models:
                if "gemini" in model.lower() and "flash" in model.lower():
                    return model
            for model in models:
                if "glm" in model.lower() and ("5.3" in model or "5" in model):
                    return model
            if models:
                return models[0]
    except Exception as e:
        print(f"[ERROR] No se pudieron obtener modelos: {e}")
    return None


def call_llm_blocking(model, prompt, timeout=BLOQUE_TIMEOUT):
    """Llamada a LLM con timeout específico."""
    import json
    import urllib.request
    
    url = f"{LLM_BASE_URL}/chat/completions"
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "Eres un experto en Order Flow. Genera JSON estricto."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.35,
    }
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            if response.status == 200:
                result = json.loads(response.read().decode('utf-8'))
                return result['choices'][0]['message']['content']
    except Exception as e:
        print(f"[ERROR] Llamada LLM: {e}")
    return None


def parse_research(content: str) -> dict:
    """Parsea el archivo de investigación."""
    research = {
        "titulo": "", "canal": "", "url": "", "descripcion": "", "tags": [],
        "tiene_transcripcion": False, "transcript_source": "none", 
        "transcript_chars": 0, "download_error": None
    }
    if not content:
        return research
    
    lines = content.strip().split('\n')
    for line in lines:
        line = line.strip()
        if line.startswith('Título:'):
            research['titulo'] = line.split(':', 1)[1].strip()
        elif line.startswith('Canal:'):
            research['canal'] = line.split(':', 1)[1].strip()
        elif line.startswith('URL:'):
            research['url'] = line.split(':', 1)[1].strip()
        elif line.startswith('DESCRIPCIÓN:'):
            research['descripcion'] = line.split(':', 1)[1].strip()
        elif line.startswith('TAGS:'):
            research['tags'] = [t.strip() for t in line.split(':', 1)[1].strip().split(',')]
        elif line.startswith('SIN TRANSCRIPCIÓN') or line.startswith('TRANSCRIPCIÓN'):
            research['tiene_transcripcion'] = 'NO' not in line
        elif 'TRANSCRIPCIÓN' in line and '(' in line and ')' in line:
            research['transcript_source'] = line.split('(')[1].split(')')[0]
        elif line.startswith('Error de descarga'):
            research['download_error'] = line.split(':', 1)[1].strip()
    return research


def get_progressive_outline(tema: str, research: dict) -> dict:
    """Genera un índice pedagógico progresivo usando IA."""
    model = get_model()
    if not model:
        raise ValueError("No se pudo obtener modelo LLM")
    
    prompt = f"""
FASE 1 — ÍNDICE PEDAGÓGICO PROGRESIVO

TEMA: {tema}
Canal: {research.get('canal', 'N/A')}
Transcripción disponible: {"SÍ" if research.get('tiene_transcripcion') else "NO"}

Genera un índice pedagógico para un episodio de Order Flow con:
- Título profesional del episodio
- Objetivo educativo claro  
- 6 bloques pedagógicos numerados (1-6)
- Cada bloque con: nombre, conceptos clave, diapositivas estimadas, ejemplos

Formato JSON estricto:
{{
    "titulo": "string",
    "objetivo_educativo": "string",
    "bloques": [
        {{
            "numero": 1,
            "nombre": "string",
            "conceptos_clave": ["string"],
            "diapositivas_estimadas": [1-3],
            "ejemplos_sugeridos": ["string"]
        }}
    ]
}}

No generes contenido adicional, solo el esquema.
"""
    
    resp = call_llm_blocking(model, prompt)
    if not resp:
        raise ValueError("No se obtuvo respuesta del modelo")
    
    # Limpiar y parsear JSON
    match = re.search(r'\{.*\}', resp, re.DOTALL)
    if match:
        return json.loads(match.group(0))
    raise ValueError("Respuesta no es JSON válido")


def generate_block(bloque_num: int, outline_bloque: dict, contexto_anterior: str, tema: str, research: dict) -> dict:
    """Genera un bloque pedagógico específico."""
    model = get_model()
    if not model:
        raise ValueError("No se pudo obtener modelo LLM")
    
    prompt = f"""
FASE 1 — BLOQUE {bloque_num} PEDAGÓGICO

TEMA: {tema}
Bloque: {outline_bloque['nombre']}
Conceptos clave: {', '.join(outline_bloque['conceptos_clave'])}

CONTEXTO DE BLOQUES ANTERIORES (NO REPETIR):
{contexto_anterior}

Genera los contenidos para este bloque:

1. DIAPOSITIVA PRINCIPAL (central):
   - Concepto central del bloque
   - Guion teleprompter completo (150-250 palabras, natural, para leer en voz alta)
   - Terminología técnica en INGLÉS (Order Flow, Footprint, etc.)

2. DIAPOSITIVAS RESALTANTES (2-4 adicionales según necesidad):
   - Portada o introducción del bloque (guion + datos)
   - Ejemplos prácticos si son relevantes
   - Definiciones de términos clave (Definition Card)
   - Comparativas de errores comunes (Key Points Card)

Formato JSON:
    {{
        "bloque_num": {bloque_num},
        "nombre": "{outline_bloque['nombre']}",
        "conceptos_clave": {json.dumps(outline_bloque['conceptos_clave'])},
        "diapositivas": [
            {{
                "orden": 1,
                "tipo": "concept-card|definition-card|comparativa|proceso|footprint|volume_profile|...",
                "titulo": "string",
                "subtitulo": "string",
                "datos": {{ ... datos según tipo ... }},
                "guion_teleprompter": "string completo (150-250 palabras)",
                "terminos_tecnicos": ["string"]
            }},
            {{
                "orden": 2,
                "tipo": "concept-card|definition-card|comparativa|proceso|footprint|volume_profile|...",
                "titulo": "string",
                "subtitulo": "string",
                "datos": {{ ... datos según tipo ... }},
                "guion_teleprompter": "string completo (150-250 palabras)",
                "terminos_tecnicos": ["string"]
            }},
            {{
                "orden": 3,
                "tipo": "concept-card|definition-card|comparativa|proceso|footprint|volume_profile|...",
                "titulo": "string",
                "subtitulo": "string",
                "datos": {{ ... datos según tipo ... }},
                "guion_teleprompter": "string completo (150-250 palabras)",
                "terminos_tecnicos": ["string"]
            }}
        ],
        "total_palabras": number
    }}

Reglas:
- Teleprompter: 150-250 palabras por diapositiva central
- Protege la coherencia con bloques anteriores
- Usa transcripción como fuente principal si existe
- Cero muletillas, cero marketing, rigor técnico Order Flow
"""
    
    resp = call_llm_blocking(model, prompt)
    if not resp:
        raise ValueError(f"No se obtuvo respuesta para bloque {bloque_num}")
    
    # Parsear respuesta
    match = re.search(r'\{.*\}', resp, re.DOTALL)
    if match:
        return json.loads(match.group(0))
    raise ValueError("Respuesta no es JSON válido")


def build_final_episode(titulo_episodio: str, bloques_completos: list, research: dict) -> dict:
    """Construye el episodio final uniendo todos los bloques."""
    diapositivas = []
    
    # Portada
    diapositivas.append({
        "id": 1,
        "tipo": "portada",
        "titulo": titulo_episodio,
        "subtitulo": f"Título del episodio basado en '{research.get('titulo', 'N/A')}' del canal {research.get('canal', 'N/A')}",
        "datos": {
            "etiqueta": "EPISODIO EDUCATIVO · ORDER FLOW",
            "mercado": "Futuros (NQ, ES, CL, GC)",
            "enfoque": "Microestructura, Liquidez, Footprint"
        },
        "guion_teleprompter": f"Bienvenido a DSTRADE. En este episodio exploraremos en profundidad {titulo_episodio}. Vamos a desglosar los conceptos de Order Flow paso a paso, desde los fundamentos de liquidez y agresividad, hasta la lectura avanzada de Footprint y Volume Profile. Este contenido está basado en la investigación del video '{research.get('titulo', 'N/A')}'."
    })
    
    # Unir diapositivas de bloques
    orden_slide = 2
    for bloque in bloques_completos:
        for slide in bloque.get('diapositivas', []):
            slide_copy = slide.copy()
            slide_copy['id'] = orden_slide
            if 'orden' in slide_copy:
                del slide_copy['orden']
            diapositivas.append(slide_copy)
            orden_slide += 1
    
    # Cierre
    diapositivas.append({
        "id": orden_slide,
        "tipo": "cierre",
        "titulo": "TRES REGLAS OPERATIVAS CLAVE",
        "subtitulo": "Resumen práctico para tu operativa diaria",
        "datos": {
            "puntos": [
                {"numero": "01", "titulo": "LA LIQUIDEZ ATRAE", "detalle": "Los bloques pasivos son imanes que atraen el precio"},
                {"numero": "02", "titulo": "DESEQUILIBRIO CONFIRMA", "detalle": "Sin volumen agresivo real, es ruido y trampa"},
                {"numero": "03", "titulo": "ABSORCIÓN ANUNCIA GIRO", "detalle": "Alto volumen sin avance = agotamiento y reversión"}
            ],
            "llamada": "Aplica este marco de validación cruzada en tu próxima sesión. DSTRADE."
        },
        "guion_teleprompter": "Para concluir, recuerda: la liquidez pasiva atrae al precio, el desequilibrio confirma la intención, y la absorción anuncia el giro. Estos tres principios te permiten operar con la claridad de quien lee la mecánica real de la subasta, no los falsos indicadores del precio."
    })
    
    # Calcular palabras totales
    total_palabras = sum(len(s.get('guion_teleprompter', '').split()) for s in diapositivas)
    
    return {
        "titulo": titulo_episodio,
        "marca": "DSTRADE",
        "diapositivas": diapositivas,
        "total_palabras": total_palabras
    }


def main():
    parser = argparse.ArgumentParser(description="Generación incremental de episodios DSTRADE")
    parser.add_argument("--tema", required=True, help="Título del episodio")
    parser.add_argument("--archivo", required=True, help="Archivo de investigación")
    parser.add_argument("--bloque", type=int, required=True, help="Número de bloque (1-6)")
    parser.add_argument("--nombre", required=True, help="Nombre de la carpeta del episodio")
    parser.add_argument("--continuar", action="store_true", help="Reanudar desde bloques completados")
    
    args = parser.parse_args()
    
    if not check_auth():
        sys.exit(1)
    
    # Cargar investigación
    with open(args.archivo, 'r', encoding='utf-8') as f:
        contenido_inv = f.read()
    research = parse_research(contenido_inv)
    
    # Ruta del episodio
    episode_dir = EPISODIOS_DIR / args.nombre
    progress_file = episode_dir / ".bloques_progreso.json"
    
    # Crear carpeta si no existe
    episode_dir.mkdir(parents=True, exist_ok=True)
    
    # Cargar progreso existente
    bloques_guardados = []
    outline = None
    
    if args.continuar and progress_file.exists():
        with open(progress_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            bloques_guardados = data.get('bloques_guardados', [])
            outline = data.get('outline')
        print(f"[INFO] Cargados {len(bloques_guardados)} bloques previamente completados")
    
    # Si no existe outline, generarlo (solo una vez)
    if not outline:
        print(f"[INFO] Generando índice pedagógico...")
        outline = get_progressive_outline(args.tema, research)
        outline_path = episode_dir / "outline.json"
        with open(outline_path, 'w', encoding='utf-8') as f:
            json.dump(outline, f, indent=2, ensure_ascii=False)
        print(f"[OK] Outline guardado en {outline_path}")
    
    # Si el bloque solicitado ya está completado, saltar
    bloques_completos = [b['bloque_num'] for b in bloques_guardados]
    if args.bloque in bloques_completos:
        print(f"[SKIP] Bloque {args.bloque} ya está completado")
        sys.exit(0)
    
    # Generar bloque
    print(f"[INFO] Generando bloque {args.bloque}: {outline['bloques'][args.bloque-1]['nombre']}")
    
    bloque_plan = outline['bloques'][args.bloque - 1]
    
    # Contexto de bloques anteriores
    contexto_previo = ""
    for b in bloques_guardados:
        contexto_previo += f"Bloque {b['bloque_num']}: {b['nombre']}\n"
    
    # Contenido previo de segmentos
    for seg in bloques_guardados:
        for slide in seg.get('diapositivas', []):
            contexto_previo += f"- {slide.get('titulo', 'N/A')}: {slide.get('guion_teleprompter', '')[:100]}...\n"
    
    try:
        bloque_result = generate_block(
            args.bloque, 
            bloque_plan, 
            contexto_previo,
            args.tema, 
            research
        )
        
        bloques_guardados.append(bloque_result)
        
        # Guardar progreso
        data = {
            "outline": outline,
            "bloques_guardados": bloques_guardados,
            "bloque_actual": args.bloque
        }
        with open(progress_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"[OK] Bloque {args.bloque} guardado exitosamente")
        print(f"     Diapositivas: {len(bloque_result.get('diapositivas', []))}")
        print(f"     Palabras: {bloque_result.get('total_palabras', 0)}")
        
        # Si todos los bloques están completados, generar episodio final
        if len(bloques_guardados) == len(outline['bloques']):
            print("[INFO] Todos los bloques completados. Generando episodio final...")
            episodio_final = build_final_episode(outline['titulo'], bloques_guardados, research)
            
            # Guardar episodio
            episodio_js = episode_dir / "episodio_actual.js"
            with open(episodio_js, 'w', encoding='utf-8') as f:
                f.write(f"window.EPISODIO_EXTERNO = {json.dumps(episodio_final, indent=2, ensure_ascii=False)};\n")
            
            # Copiar plantillas
            import shutil
            shutil.copy2(PLANTILLA_DIR / "presentacion_yt.html", episode_dir / "presentacion_yt.html")
            shutil.copy2(PLANTILLA_DIR / "teleprompter_yt.html", episode_dir / "teleprompter_yt.html")
            
            print(f"[OK] Episodio final generado: {episodio_js}")
            print(f"     Total diapositivas: {len(episodio_final['diapositivas'])}")
            print(f"     Total palabras: {episodio_final['total_palabras']}")
            
            # Limpiar archivo de progreso
            progress_file.unlink()
        
    except Exception as e:
        print(f"[ERROR] Falló generación del bloque {args.bloque}: {e}")
        if os.getenv('VERBOSE'):
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()