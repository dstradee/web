import argparse
import os
import sys
import json
import re
import urllib.request
import urllib.error
from datetime import datetime
import shutil

# Configuración de rutas
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLANTILLA_DIR = os.path.join(BASE_DIR, "_plantilla_yt")
EPISODIO_ACTUAL_PATH = os.path.join(PLANTILLA_DIR, "episodio_actual.js")
HISTORIAL_DIR = os.path.join(PLANTILLA_DIR, "historial")
EPISODIOS_DIR = os.path.join(PLANTILLA_DIR, "episodios")

LLM_BASE_URL = "http://127.0.0.1:31415/v1"
API_KEY = os.environ.get("FREELLM_API_KEY") or os.environ.get("FREELLMAPI_KEY")

# Modo de generación: 'api' (FreeLLM), 'directo' (Python directo), 'fallback' (plantilla estática)
DEFAULT_GENERATION_MODE = 'directo'  # Usar generación directa por defecto (sin API)

# Configuración de objetivos de generación
TARGET_SLIDES = 20
MIN_SLIDES = 15
MAX_SLIDES = 22
TARGET_TELEPROMPTER_WORDS = 3250  # Media entre 3000-3500
MIN_TELEPROMPTER_WORDS = 2800
MAX_TELEPROMPTER_WORDS = 3800
MIN_WORDS_PER_SLIDE = 140


# ========================================================================
# CATÁLOGO DE COMPONENTES VISUALES DISPONIBLES
# ========================================================================

COMPONENT_CATALOG = {
    "portada": {
        "descripcion": "Diapositiva de apertura con título, subtítulo, badge y panel visual de ejemplo",
        "datos_requeridos": {
            "etiqueta": "string - Etiqueta del episodio (ej: EPISODIO EDUCATIVO · ORDER FLOW)",
            "mercado": "string - Mercado objetivo (ej: Futuros NQ, ES, CL, GC)",
            "enfoque": "string - Enfoque técnico del episodio"
        },
        "cuando_usar": "Siempre como primera diapositiva obligatoria"
    },
    "concept-card": {
        "descripcion": "Tarjetas de conceptos clave con icono, título, descripción y tags",
        "datos_requeridos": {
            "kicker": "string - Categoría superior",
            "conceptos": [
                {
                    "icono": "string - Emoji representativo",
                    "titulo": "string - Nombre del concepto",
                    "descripcion": "string - Explicación técnica",
                    "tags": ["string - Tags técnicos en inglés"]
                }
            ]
        },
        "cuando_usar": "Para presentar 3-5 conceptos fundamentales que requieren definición y explicación técnica"
    },
    "comparativa": {
        "descripcion": "Comparativa lado a lado de dos enfoques/errores vs mejores prácticas",
        "datos_requeridos": {
            "izquierda": {
                "etiqueta": "string - Etiqueta de la columna",
                "titulo": "string - Título de la columna",
                "items": ["string - Puntos de la comparación"]
            },
            "derecha": {
                "etiqueta": "string - Etiqueta de la columna",
                "titulo": "string - Título de la columna",
                "items": ["string - Puntos de la comparación"]
            }
        },
        "cuando_usar": "Para contrastar lectura superficial vs profunda, errores vs aciertos, antes vs después"
    },
    "proceso": {
        "descripcion": "Secuencia paso a paso numerada con flechas de transición",
        "datos_requeridos": {
            "pasos": [
                {
                    "numero": "string - Número de paso (01, 02...)",
                    "titulo": "string - Título del paso",
                    "descripcion": "string - Descripción del paso"
                }
            ]
        },
        "cuando_usar": "Para explicar secuencias mecánicas, procesos de mercado, anatomía de movimientos"
    },
    "dom": {
        "descripcion": "Tabla de profundidad de mercado con filas Bid/Precio/Ask y barras visuales",
        "datos_requeridos": {
            "instrumento": "string - Instrumento (ej: NQ Futures)",
            "nota_accion": "string - Nota explicativa de lectura",
            "niveles": [
                {
                    "precio": "string - Precio del nivel",
                    "bid_qty": "number - Cantidad en Bid",
                    "ask_qty": "number - Cantidad en Ask",
                    "estado": "string - opcional: 'consumido' para resaltar nivel barrido"
                }
            ]
        },
        "cuando_usar": "Para mostrar liquidez en tiempo real, concentraciones de órdenes, niveles consumidos"
    },
    "footprint": {
        "descripcion": "Gráfico Footprint con dos velas, niveles Bid/Ask y resaltados de imbalance/absorption",
        "datos_requeridos": {
            "vela_1": {
                "tipo": "string - 'alcista' o 'bajista'",
                "etiqueta": "string - Etiqueta descriptiva",
                "niveles": [
                    {
                        "precio": "string - Precio del nivel",
                        "bid": "number - Volumen agresivo vendedor",
                        "ask": "number - Volumen agresivo comprador",
                        "resaltado": "string - 'ask', 'bid', 'absorcion' o 'none'"
                    }
                ]
            },
            "vela_2": {
                "tipo": "string - 'alcista' o 'bajista'",
                "etiqueta": "string - Etiqueta descriptiva",
                "niveles": []
            },
            "explicacion": "string - Clave de lectura diagonal"
        },
        "cuando_usar": "Para mostrar desequilibrios diagonales, stacked imbalances, absorción, single prints dentro de la vela"
    },
    "volume_profile": {
        "descripcion": "Perfil de volumen horizontal con POC, VAH, VAL, Value Area, HVN, LVN",
        "datos_requeridos": {
            "poc": "string - Precio del Point of Control",
            "vah": "string - Precio del Value Area High",
            "val": "string - Precio del Value Area Low",
            "niveles": [
                {
                    "precio": "string - Precio del nivel",
                    "volumen": "number - Volumen relativo (0-100)",
                    "zona": "string - 'poc', 'vah', 'val', 'va', 'hvn', 'lvn'"
                }
            ]
        },
        "cuando_usar": "Para mostrar distribución de volumen, zonas de aceptación/rechazo, contexto estructural"
    },
    "analysis-card": {
        "descripcion": "Tarjeta de análisis profundo con puntos clave y cita destacada",
        "datos_requeridos": {
            "titulo": "string - Título del análisis",
            "points": ["string - Puntos de análisis"],
            "quote": "string - Cita o frase clave para resaltar"
        },
        "cuando_usar": "Para insights operativos, reglas de decisión, síntesis de múltiples factores"
    },
    "definition-card": {
        "descripcion": "Glosario técnico con término, descripción y ejemplo",
        "datos_requeridos": {
            "definiciones": [
                {
                    "termino": "string - Término técnico en inglés",
                    "descripcion": "string - Definición precisa",
                    "ejemplo": "string - Ejemplo aplicado (opcional)",
                    "fonetica": "string - Guía de pronunciación (opcional)"
                }
            ]
        },
        "cuando_usar": "Para definir terminología técnica clave que se usará durante el episodio"
    },
    "key-points-card": {
        "descripcion": "Dos columnas de puntos clave comparados (riesgos vs prácticas, preguntas estructurales vs de flujo)",
        "datos_requeridos": {
            "kicker": "string - Categoría superior",
            "izquierda": {
                "etiqueta": "string - Etiqueta",
                "titulo": "string - Título",
                "items": ["string - Items"]
            },
            "derecha": {
                "etiqueta": "string - Etiqueta",
                "titulo": "string - Título",
                "items": ["string - Items"]
            },
            "nota": "string - Nota adicional opcional"
        },
        "cuando_usar": "Para checklists operativos, errores vs buenas prácticas, preguntas de validación"
    },
    "chart-card": {
        "descripcion": "Gráfico explicativo genérico con métricas laterales",
        "datos_requeridos": {
            "svg": "string - Representación esquemática (texto descriptivo para renderizado futuro)",
            "titulo": "string - Título del gráfico",
            "descripcion": "string - Descripción del escenario",
            "metrics": [
                {
                    "label": "string - Etiqueta de métrica",
                    "value": "string - Valor",
                    "accent": "boolean - Si resaltar en naranja"
                }
            ]
        },
        "cuando_usar": "Para ejemplos de trades, escenarios de mercado, setups con métricas clave"
    },
    "diagram-card": {
        "descripcion": "Diagrama de flujo o relaciones con leyenda y caption",
        "datos_requeridos": {
            "svg": "string - Descripción del diagrama (texto para renderizado futuro)",
            "leyenda": [
                {
                    "color": "string - Color hex",
                    "label": "string - Etiqueta"
                }
            ],
            "caption": "string - Descripción del diagrama"
        },
        "cuando_usar": "Para flujos de decisión, arquitectura de análisis, relaciones entre herramientas"
    },
    "cierre": {
        "descripcion": "Diapositiva final con 3 reglas/resumen y llamada a la acción educativa",
        "datos_requeridos": {
            "puntos": [
                {
                    "numero": "string - 01, 02, 03",
                    "titulo": "string - Título de la regla",
                    "detalle": "string - Detalle de la regla"
                }
            ],
            "llamada": "string - Frase final de cierre educativo (sin marketing)"
        },
        "cuando_usar": "Siempre como última diapositiva obligatoria"
    }
}

# Animaciones disponibles (referencia para el Director Visual)
ANIMATION_CATALOG = {
    "generales": ["anim-fade-up", "anim-fade-in", "anim-slide-left", "anim-slide-right", "anim-scale-in", "anim-blur-in"],
    "stagger": [f"stagger-{i}" for i in range(1, 13)],
    "footprint": ["fp-anim-candle", "fp-anim-col-reveal", "fp-anim-bidask-reveal", "fp-anim-imbalance", "fp-anim-absorption", "fp-anim-stacked", "fp-anim-poc"],
    "volume_profile": ["vp-anim-bar-build", "vp-anim-poc-line", "vp-anim-vahval", "vp-anim-va-fill", "vp-anim-hvn-lvn"],
    "dom": ["dom-anim-row-reveal", "dom-anim-bidask-reveal", "dom-anim-liquidity", "dom-anim-liquidity-change", "dom-anim-concentration"],
    "velas": ["candle-anim-wick", "candle-anim-body", "candle-anim-sequence", "candle-anim-highlight", "candle-anim-zone"],
    "delta_cvd": ["delta-anim-bar", "cvd-anim-line", "cvd-anim-slope", "divergence-anim-mark"],
    "diagramas": ["diagram-anim-line", "diagram-anim-node", "diagram-anim-block", "diagram-anim-arrow", "diagram-anim-connection", "diagram-anim-path"],
    "enfasis": ["emphasis-focus", "emphasis-pulse", "emphasis-glow", "emphasis-sweep", "emphasis-number", "emphasis-callout"]
}


def check_auth():
    if not API_KEY:
        print("\n[!] ERROR: No se detectó la clave de API en las variables de entorno (FREELLM_API_KEY o FREELLMAPI_KEY).")
        print("Para solucionarlo, configura la clave:")
        print("PowerShell: $env:FREELLM_API_KEY='tu_clave'")
        print("CMD: set FREELLM_API_KEY=tu_clave")
        sys.exit(1)


def get_available_models():
    url = f"{LLM_BASE_URL}/models"
    try:
        req = urllib.request.Request(url)
        req.add_header("User-Agent", "DSTRADE-Script")
        req.add_header("Authorization", f"Bearer {API_KEY}")
        with urllib.request.urlopen(req, timeout=10) as response:
            if response.status == 200:
                data = json.loads(response.read().decode('utf-8'))
                models = [m.get('id') for m in data.get('data', []) if m.get('id')]
                return models
    except Exception as e:
        print(f"Error consultando modelos LLM: {e}")
    return []


def select_model(available_models):
    for model in available_models:
        if "nemotron-3.5-bolt" in model.lower() or "nemotron-3.5-super" in model.lower():
            return model
    for model in available_models:
        if any(g in model for g in ["gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.5-flash"]):
            return model
    for model in available_models:
        if any(g in model for g in ["glm-5.3-flash", "glm-5.3", "glm-5"]):
            return model
    for model in available_models:
        if "deepseek" in model.lower() and "flash" in model.lower():
            return model
    for model in available_models:
        if "qwen-3.8" in model or "qwen3.8" in model:
            return model
    for model in available_models:
        if any(l in model for l in ["llama-3.3", "llama-3.1"]):
            return model
    for model in available_models:
        if not any(x in model.lower() for x in ["nemotron", "mini", "nano", "fusion"]):
            return model
    if available_models:
        return available_models[0]
    return "default"


def call_llm(model, prompt, temperature=0.35):
    url = f"{LLM_BASE_URL}/chat/completions"
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "Eres un asistente experto en Order Flow, lectura de mercado y educación financiera avanzada para DSTRADE. Respondes exclusivamente en formato JSON estricto."},
            {"role": "user", "content": prompt}
        ],
        "temperature": temperature,
    }
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=600) as response:
            if response.status == 200:
                res_data = json.loads(response.read().decode('utf-8'))
                content = res_data['choices'][0]['message']['content']
                return content
    except Exception as e:
        print(f"Error al llamar al modelo {model}: {e}")
    return None


def clean_json_string(text):
    text = re.sub(r'```json\s*', '', text, flags=re.IGNORECASE)
    text = re.sub(r'```\s*', '', text)
    text = text.strip()
    return text


def parse_research(content: str) -> dict:
    research = {
        "titulo": "", "canal": "", "url": "", "descripcion": "", "tags": [],
        "tiene_transcripcion": False, "duracion": "", "visualizaciones": 0, "likes": 0,
        "transcript_source": "none", "transcript_chars": 0, "download_error": None
    }
    if not content:
        return research
    lines = content.strip().split('\n')
    transcript_started = False
    transcript_lines = []
    for line in lines:
        line = line.strip()
        if line.startswith('Título:') or line.startswith('Titulo:'):
            research['titulo'] = line.split(':', 1)[1].strip()
        elif line.startswith('Canal:'):
            research['canal'] = line.split(':', 1)[1].strip()
        elif line.startswith('URL:'):
            research['url'] = line.split(':', 1)[1].strip()
        elif line.startswith('DESCRIPCIÓN:') or line.startswith('DESCRIPCION:'):
            research['descripcion'] = line.split(':', 1)[1].strip()
        elif line.startswith('TAGS:') or line.startswith('Tags:'):
            tags_str = line.split(':', 1)[1].strip()
            research['tags'] = [t.strip() for t in tags_str.split(',')]
        elif 'SIN TRANSCRIPCIÓN' in line or 'SIN TRANSCRIPCION' in line:
            research['tiene_transcripcion'] = False
        elif 'Subtítulos manuales:' in line:
            research['tiene_transcripcion'] = 'No' not in line
        elif 'TRANSCRIPCIÓN' in line or 'TRANSCRIPCION' in line:
            transcript_started = True
            # Extraer fuente si está en la línea
            if '(' in line and ')' in line:
                research['transcript_source'] = line.split('(')[1].split(')')[0]
        elif 'Error de descarga:' in line:
            research['download_error'] = line.split(':', 1)[1].strip()
        elif 'Duración:' in line or 'Duracion:' in line:
            research['duracion'] = line.split(':', 1)[1].strip()
        elif 'Visualizaciones:' in line:
            try:
                research['visualizaciones'] = int(re.sub(r'[^\d]', '', line.split(':', 1)[1].strip()))
            except:
                pass
        elif 'Likes:' in line:
            try:
                research['likes'] = int(re.sub(r'[^\d]', '', line.split(':', 1)[1].strip()))
            except:
                pass
        elif transcript_started:
            transcript_lines.append(line)
    if transcript_lines:
        full_transcript = '\n'.join(transcript_lines)
        research['transcript_chars'] = len(full_transcript)
        research['transcript_text'] = full_transcript[:50000]  # Límite para contexto
        research['tiene_transcripcion'] = True
    return research


def determine_episode_type(research: dict) -> str:
    titulo = research.get('titulo', '').lower()
    tags = [t.lower() for t in research.get('tags', [])]
    descripcion = research.get('descripcion', '').lower()
    if any(kw in titulo for kw in ['stacked imbalance', 'stacked imbalances', 'imbalance apilado']):
        return 'stacked_imbalance'
    if any(kw in titulo for kw in ['footprint chart', 'footprint charts', 'leer footprint', 'read footprint']):
        return 'footprint_general'
    if any(kw in titulo for kw in ['order flow', 'orderflow']):
        return 'order_flow_general'
    if 'stacked imbalance' in tags or 'stacked imbalances' in tags:
        return 'stacked_imbalance'
    if 'footprint' in tags:
        return 'footprint_general'
    if 'order flow' in tags or 'orderflow' in tags:
        return 'order_flow_general'
    return 'order_flow_general'


# ========================================================================
# FASE 1: GUIONISTA EDUCATIVO
# ========================================================================

def build_screenwriter_prompt(tema: str, research: dict, extra_context: str) -> str:
    # Construir catálogo simplificado para el prompt
    catalog_summary = ""
    for comp, info in COMPONENT_CATALOG.items():
        catalog_summary += f"- {comp}: {info['descripcion']}\n  Datos: {list(info['datos_requeridos'].keys())}\n  Cuando usar: {info['cuando_usar']}\n\n"

    prompt_lines = [
        "FASE 1 — GUIONISTA EDUCATIVO DSTRADE",
        "",
        "Tu responsabilidad: Desarrollar el CONTENIDO EDUCATIVO COMPLETO de la clase.",
        "NO decides componentes visuales, animaciones ni layout. Solo el GUION y la ESTRUCTURA PEDAGÓGICA.",
        "",
        f"TEMA PRINCIPAL: {tema}",
        extra_context,
        "",
        "INFORMACIÓN DE LA INVESTIGACIÓN:",
        f"- Título original: {research.get('titulo', 'N/A')}",
        f"- Canal: {research.get('canal', 'N/A')}",
        f"- Duración: {research.get('duracion', 'N/A')}",
        f"- Tiene transcripción: {'SÍ' if research.get('tiene_transcripcion') else 'NO'}",
        f"- Fuente transcripción: {research.get('transcript_source', 'none')}",
        f"- Chars transcripción: {research.get('transcript_chars', 0)}",
        f"- Error descarga: {research.get('download_error', 'ninguno')}",
        "",
        "CATÁLOGO DE COMPONENTES VISUALES (solo para que entiendas qué representaciones existen, NO los elijas tú):",
        catalog_summary,
        "",
        "REGLAS ESTRICTAS — GUIONISTA EDUCATIVO:",
        "",
        "1. **EXTENSIÓN Y PROFUNDIDAD**:",
        f"   - Teleprompter TOTAL: {MIN_TELEPROMPTER_WORDS}-{MAX_TELEPROMPTER_WORDS} palabras (objetivo {TARGET_TELEPROMPTER_WORDS}).",
        f"   - Estructura objetivo: ~{TARGET_SLIDES} segmentos pedagógicos (rango {MIN_SLIDES}-{MAX_SLIDES}).",
        "   - Cada segmento: 150-250 palabras de guion hablado natural.",
        "   - NO rellenes con repeticiones. Desarrolla conceptos con ejemplos, matices, razonamientos.",
        "",
        "2. **TRANSCRIPCIÓN COMO FUENTE PRINCIPAL** (si existe):",
        "   - Extrae ideas, explicaciones, razonamientos, ejemplos, conclusiones del creador.",
        "   - Reorganiza para clase coherente y progresiva (no orden cronológico del video).",
        "   - Redacta con palabras propias. ~60% contenido relevante del original.",
        "   - Condensa repeticiones, intros, partes sin valor educativo.",
        "   - Mantén esencia técnica y razonamiento del creador.",
        "",
        "3. **SIN TRANSCRIPCIÓN**:",
        "   - NO inventes contenido del video ni se lo atribuyas al autor.",
        "   - Genera clase independiente SOLO si investigación (descripción, tags) es suficiente y fiable.",
        "   - Indica claramente cuándo es desarrollo propio vs. basado en fuente.",
        "",
        "4. **ESTRUCTURA PEDAGÓGICA PROGRESIVA** (adaptar al tema):",
        "   1. Introducción y planteamiento del problema",
        "   2. Contexto y fundamentos teóricos",
        "   3. Conceptos principales con profundidad",
        "   4. Desarrollo técnico (cómo/por qué funciona)",
        "   5. Ejemplos prácticos y situaciones de mercado",
        "   6. Interpretación y aplicación operativa",
        "   7. Errores habituales, matices, casos límite",
        "   8. Conclusiones, síntesis y reglas accionables",
        "",
        "5. **ESTILO TELEPROMPTER** (para leer en voz alta):",
        "   - Lenguaje natural, frases fluidas, párrafos bien organizados.",
        "   - Explicaciones progresivas (simple → complejo).",
        "   - NO definiciones de diccionario, NO enumeraciones interminables.",
        "   - Terminología técnica en INGLÉS: Order Flow, Footprint, Volume Profile, DOM, Delta, Bid/Ask, Stacked Imbalance, POC, VAH/VAL, Absorption, CVD, CVD Divergence, VWAP, TPO, Single Prints, Failed Auction, Exhaustion, Liquidity Sweep, Liquidity Pool, Smart Money, Market Maker, Aggressive vs Passive, Market Order, Limit Order, Stop Order, Iceberg Order, Spoofing, Layering, Quote Stuffing.",
        "   - NUNCA traducir términos técnicos.",
        "   - Escrito por alguien que DOMINA Order Flow.",
        "",
        "6. **RIGOR TÉCNICO ABSOLUTO**:",
        "   - Order Flow / Microestructura sin errores.",
        "   - Sin promesas de rentabilidad ni lenguaje sensacionalista.",
        "   - PROHIBIDO: 'institucional/es' → usar 'participantes de gran tamaño', 'manos fuertes', 'operadores profesionales', 'liquidez pasiva'.",
        "",
        "7. **SALIDA JSON REQUERIDA** (estructura exacta):",
        "```json",
        "{",
        '  "guion_educativo": {',
        '    "titulo": "string",',
        '    "objetivo_educativo": "string - qué aprenderá el alumno",',
        '    "tiene_transcripcion_fuente": boolean,',
        '    "segmentos_pedagogicos": [',
        "      {",
        '        "orden": 1,',
        '        "concepto_central": "string - nombre del concepto que se explica",',
        '        "objetivo_segmento": "string - qué se logra entender al terminar",',
        '        "ideas_clave": ["string - lista de ideas/razonamientos principales"],',
        '        "ejemplos_sugeridos": ["string - ejemplos o situaciones prácticas"],',
        '        "guion_teleprompter": "string - GUION COMPLETO DEL SEGMENTO (150-250 palabras)",',
        '        "terminos_tecnicos": ["string - términos en inglés que aparecen"]',
        "      }",
        "    ]",
        "  }",
        "}",
        "```",
        "",
        "Genera UNICAMENTE el JSON válido con la estructura anterior."
    ]
    return "\n".join(prompt_lines)


def call_screenwriter(model, prompt, max_retries=3):
    for attempt in range(max_retries):
        print(f"  [Guionista] Intento {attempt+1}/{max_retries} con modelo: {model}")
        raw = call_llm(model, prompt, temperature=0.3)
        if not raw:
            continue
        cleaned = clean_json_string(raw)
        match = re.search(r'(\{.*\})', cleaned, re.DOTALL)
        if match:
            cleaned = match.group(1)
        try:
            parsed = json.loads(cleaned)
            # Validar estructura básica
            if "guion_educativo" not in parsed:
                raise ValueError("Falta 'guion_educativo'")
            ge = parsed["guion_educativo"]
            required = ["titulo", "objetivo_educativo", "tiene_transcripcion_fuente", "segmentos_pedagogicos"]
            for req in required:
                if req not in ge:
                    raise ValueError(f"Falta campo requerido en guion_educativo: {req}")
            if not isinstance(ge["segmentos_pedagogicos"], list) or len(ge["segmentos_pedagogicos"]) < MIN_SLIDES - 2:  # -2 por portada y cierre
                raise ValueError(f"Pocos segmentos pedagógicos: {len(ge['segmentos_pedagogicos'])} (mínimo {MIN_SLIDES-2})")
            # Validar cada segmento
            for i, seg in enumerate(ge["segmentos_pedagogicos"]):
                if not seg.get("guion_teleprompter") or len(seg["guion_teleprompter"].split()) < 80:
                    raise ValueError(f"Segmento {i+1}: guion_teleprompter muy corto")
            print(f"  [Guionista] OK Generado correctamente: {len(ge['segmentos_pedagogicos'])} segmentos")
            return parsed
        except Exception as e:
            print(f"  [Guionista] Error parseo/validación: {e}")
            if attempt < max_retries - 1:
                prompt += f"\n\n--- FEEDBACK ---\nError: {e}\nCorrige y genera JSON válido con estructura exacta."
    return None


# ========================================================================
# FASE 1 BLOQUES: GUIONISTA EDUCATIVO POR BLOQUES
# ========================================================================

BLOCK_SIZE = 4  # Segmentos por bloque


def build_schema_prompt(tema: str, research: dict, extra_context: str) -> str:
    """Prompt para generar el esquema completo del episodio (título, objetivo, lista de segmentos)."""
    catalog_summary = ""
    for comp, info in COMPONENT_CATALOG.items():
        catalog_summary += f"- {comp}: {info['descripcion']}\n  Datos: {list(info['datos_requeridos'].keys())}\n  Cuando usar: {info['cuando_usar']}\n\n"

    prompt_lines = [
        "FASE 1 — ESQUEMA DEL EPISODIO (SOLO ESTRUCTURA)",
        "",
        "Tu responsabilidad: Diseñar la ESTRUCTURA COMPLETA del episodio educativo.",
        "NO escribas teleprompter. NO desarrolles contenido. SOLO el esquema.",
        "",
        f"TEMA PRINCIPAL: {tema}",
        extra_context,
        "",
        "INFORMACIÓN DE LA INVESTIGACIÓN:",
        f"- Título original: {research.get('titulo', 'N/A')}",
        f"- Canal: {research.get('canal', 'N/A')}",
        f"- Duración: {research.get('duracion', 'N/A')}",
        f"- Tiene transcripción: {'SÍ' if research.get('tiene_transcripcion') else 'NO'}",
        f"- Fuente transcripción: {research.get('transcript_source', 'none')}",
        f"- Chars transcripción: {research.get('transcript_chars', 0)}",
        f"- Error descarga: {research.get('download_error', 'ninguno')}",
        "",
        "CATÁLOGO DE COMPONENTES VISUALES (referencia para estructurar):",
        catalog_summary,
        "",
        "REGLAS ESTRICTAS — ESQUEMA:",
        "",
        "1. **EXTENSIÓN OBJETIVO**:",
        f"   - Total diapositivas (incluyendo portada y cierre): {MIN_SLIDES}-{MAX_SLIDES} (objetivo {TARGET_SLIDES}).",
        f"   - Segmentos pedagógicos centrales: {MIN_SLIDES-2} a {MAX_SLIDES-2} (sin portada ni cierre).",
        "   - Teleprompter total objetivo: ~{TARGET_TELEPROMPTER_WORDS} palabras ({MIN_TELEPROMPTER_WORDS}-{MAX_TELEPROMPTER_WORDS}).",
        "   - Cada segmento central: 150-250 palabras de guion hablado.",
        "",
        "2. **ESTRUCTURA PEDAGÓGICA PROGRESIVA** (adaptar al tema):",
        "   1. Introducción y planteamiento del problema",
        "   2. Contexto y fundamentos teóricos",
        "   3. Conceptos principales con profundidad",
        "   4. Desarrollo técnico (cómo/por qué funciona)",
        "   5. Ejemplos prácticos y situaciones de mercado",
        "   6. Interpretación y aplicación operativa",
        "   7. Errores habituales, matices, casos límite",
        "   8. Conclusiones, síntesis y reglas accionables",
        "",
        "3. **SALIDA JSON REQUERIDA** (estructura exacta):",
        "```json",
        "{",
        '  "esquema_episodio": {',
        '    "titulo": "string - Título del episodio",',
        '    "objetivo_educativo": "string - Qué aprenderá el alumno",',
        '    "tiene_transcripcion_fuente": boolean,',
        '    "total_segmentos_centrales": number,',
        '    "segmentos_planificados": [',
        "      {",
        '        "orden": 1,',
        '        "concepto_central": "string - Nombre del concepto",',
        '        "objetivo_segmento": "string - Qué se logra entender",',
        '        "ideas_clave_esperadas": ["string - Ideas principales a desarrollar"],',
        '        "ejemplos_sugeridos": ["string - Ejemplos o situaciones"],',
        '        "terminos_tecnicos_esperados": ["string - Términos en inglés"]',
        "      }",
        "    ]",
        "  }",
        "}",
        "```",
        "",
        "Genera UNICAMENTE el JSON válido con la estructura anterior.",
        "NO incluyas guion_teleprompter ni datos_componente.",
    ]
    return "\n".join(prompt_lines)


def call_screenwriter_schema(model, prompt, max_retries=3):
    """Genera el esquema completo del episodio."""
    for attempt in range(max_retries):
        print(f"  [Esquema] Intento {attempt+1}/{max_retries} con modelo: {model}")
        raw = call_llm(model, prompt, temperature=0.25)
        if not raw:
            continue
        cleaned = clean_json_string(raw)
        match = re.search(r'(\{.*\})', cleaned, re.DOTALL)
        if match:
            cleaned = match.group(1)
        try:
            parsed = json.loads(cleaned)
            if "esquema_episodio" not in parsed:
                raise ValueError("Falta 'esquema_episodio'")
            ep = parsed["esquema_episodio"]
            required = ["titulo", "objetivo_educativo", "tiene_transcripcion_fuente", "total_segmentos_centrales", "segmentos_planificados"]
            for req in required:
                if req not in ep:
                    raise ValueError(f"Falta campo requerido en esquema_episodio: {req}")
            if not isinstance(ep["segmentos_planificados"], list) or len(ep["segmentos_planificados"]) < MIN_SLIDES - 2:
                raise ValueError(f"Pocos segmentos planificados: {len(ep['segmentos_planificados'])} (mínimo {MIN_SLIDES-2})")
            if len(ep["segmentos_planificados"]) > MAX_SLIDES - 2:
                raise ValueError(f"Muchos segmentos planificados: {len(ep['segmentos_planificados'])} (máximo {MAX_SLIDES-2})")
            for i, seg in enumerate(ep["segmentos_planificados"]):
                req_fields = ["orden", "concepto_central", "objetivo_segmento", "ideas_clave_esperadas", "ejemplos_sugeridos", "terminos_tecnicos_esperados"]
                for rf in req_fields:
                    if rf not in seg:
                        raise ValueError(f"Segmento {i+1}: falta campo '{rf}'")
                if seg["orden"] != i + 1:
                    raise ValueError(f"Segmento {i+1}: orden incorrecto ({seg['orden']})")
            print(f"  [Esquema] OK Generado correctamente: {len(ep['segmentos_planificados'])} segmentos centrales")
            return parsed
        except Exception as e:
            print(f"  [Esquema] Error parseo/validación: {e}")
            if attempt < max_retries - 1:
                prompt += f"\n\n--- FEEDBACK ---\nError: {e}\nCorrige y genera JSON válido con estructura exacta."
    return None


def divide_into_blocks(segmentos_planificados: list, block_size: int = BLOCK_SIZE) -> list:
    """Divide la lista de segmentos planificados en bloques de tamaño fijo."""
    bloques = []
    for i in range(0, len(segmentos_planificados), block_size):
        bloque_segmentos = segmentos_planificados[i:i + block_size]
        bloques.append({
            "bloque_num": len(bloques) + 1,
            "segmentos": bloque_segmentos,
            "orden_inicio": bloque_segmentos[0]["orden"],
            "orden_fin": bloque_segmentos[-1]["orden"]
        })
    return bloques


def build_block_prompt(tema: str, research: dict, esquema: dict, bloque: dict, segmentos_previos: list, extra_context: str) -> str:
    """Prompt para generar un bloque específico de segmentos con contexto de bloques anteriores."""
    
    # Resumen de segmentos ya generados (solo concepto_central y objetivo)
    contexto_previo = ""
    if segmentos_previos:
        contexto_previo = "SEGMENTOS YA GENERADOS (BLOQUES ANTERIORES):\n"
        for seg in segmentos_previos:
            contexto_previo += f"  - Orden {seg['orden']}: {seg['concepto_central']} — {seg['objetivo_segmento']}\n"
            contexto_previo += f"    Guion: {seg['guion_teleprompter'][:200]}...\n"
        contexto_previo += "\n"
    
    # Segmentos que debe generar ESTE bloque
    segmentos_este_bloque = ""
    for seg_plan in bloque["segmentos"]:
        segmentos_este_bloque += f"\n--- SEGMENTO {seg_plan['orden']}: {seg_plan['concepto_central']} ---\n"
        segmentos_este_bloque += f"Objetivo: {seg_plan['objetivo_segmento']}\n"
        segmentos_este_bloque += f"Ideas clave a desarrollar: {'; '.join(seg_plan['ideas_clave_esperadas'])}\n"
        segmentos_este_bloque += f"Ejemplos sugeridos: {'; '.join(seg_plan['ejemplos_sugeridos'])}\n"
        segmentos_este_bloque += f"Términos técnicos obligatorios: {', '.join(seg_plan['terminos_tecnicos_esperados'])}\n"

    prompt_lines = [
        "FASE 1 — GUIONISTA EDUCATIVO DSTRADE (BLOQUE)",
        "",
        f"Tu responsabilidad: Desarrollar el CONTENIDO EDUCATIVO COMPLETO del BLOQUE {bloque['bloque_num']}.",
        "NO decides componentes visuales, animaciones ni layout. Solo el GUION y la ESTRUCTURA PEDAGÓGICA.",
        "",
        f"TEMA PRINCIPAL: {tema}",
        extra_context,
        "",
        "INFORMACIÓN DE LA INVESTIGACIÓN:",
        f"- Título original: {research.get('titulo', 'N/A')}",
        f"- Canal: {research.get('canal', 'N/A')}",
        f"- Duración: {research.get('duracion', 'N/A')}",
        f"- Tiene transcripción: {'SÍ' if research.get('tiene_transcripcion') else 'NO'}",
        f"- Fuente transcripción: {research.get('transcript_source', 'none')}",
        f"- Chars transcripción: {research.get('transcript_chars', 0)}",
        f"- Error descarga: {research.get('download_error', 'ninguno')}",
        "",
        "ESQUEMA COMPLETO DEL EPISODIO (para coherencia global):",
        f"- Título: {esquema['titulo']}",
        f"- Objetivo educativo: {esquema['objetivo_educativo']}",
        f"- Total segmentos centrales: {esquema['total_segmentos_centrales']}",
        f"- Este bloque cubre segmentos {bloque['orden_inicio']} a {bloque['orden_fin']} de {esquema['total_segmentos_centrales']}",
        "",
        contexto_previo,
        "SEGMENTOS A GENERAR EN ESTE BLOQUE:",
        segmentos_este_bloque,
        "",
        "REGLAS ESTRICTAS — GUIONISTA EDUCATIVO (BLOQUE):",
        "",
        "1. **EXTENSIÓN Y PROFUNDIDAD**:",
        f"   - Cada segmento: 150-250 palabras de guion hablado natural (mínimo 140).",
        "   - NO rellenes con repeticiones. Desarrolla conceptos con ejemplos, matices, razonamientos.",
        "",
        "2. **TRANSCRIPCIÓN COMO FUENTE PRINCIPAL** (si existe):",
        "   - Extrae ideas, explicaciones, razonamientos, ejemplos, conclusiones del creador.",
        "   - Reorganiza para clase coherente y progresiva (no orden cronológico del video).",
        "   - Redacta con palabras propias. ~60% contenido relevante del original.",
        "   - Condensa repeticiones, intros, partes sin valor educativo.",
        "   - Mantén esencia técnica y razonamiento del creador.",
        "",
        "3. **SIN TRANSCRIPCIÓN**:",
        "   - NO inventes contenido del video ni se lo atribuyas al autor.",
        "   - Genera clase independiente SOLO si investigación (descripción, tags) es suficiente y fiable.",
        "   - Indica claramente cuándo es desarrollo propio vs. basado en fuente.",
        "",
        "4. **COHERENCIA CON BLOQUES ANTERIORES**:",
        "   - NO repitas conceptos ya cubiertos en segmentos previos.",
        "   - Haz referencias explícitas cuando conectes con lo anterior (ej: 'Como vimos en el segmento anterior...').",
        "   - Mantén progresión pedagógica: simple → complejo.",
        "",
        "5. **ESTILO TELEPROMPTER** (para leer en voz alta):",
        "   - Lenguaje natural, frases fluidas, párrafos bien organizados.",
        "   - Explicaciones progresivas (simple → complejo).",
        "   - NO definiciones de diccionario, NO enumeraciones interminables.",
        "   - Terminología técnica en INGLÉS: Order Flow, Footprint, Volume Profile, DOM, Delta, Bid/Ask, Stacked Imbalance, POC, VAH/VAL, Absorption, CVD, CVD Divergence, VWAP, TPO, Single Prints, Failed Auction, Exhaustion, Liquidity Sweep, Liquidity Pool, Smart Money, Market Maker, Aggressive vs Passive, Market Order, Limit Order, Stop Order, Iceberg Order, Spoofing, Layering, Quote Stuffing.",
        "   - NUNCA traducir términos técnicos.",
        "   - Escrito por alguien que DOMINA Order Flow.",
        "",
        "6. **RIGOR TÉCNICO ABSOLUTO**:",
        "   - Order Flow / Microestructura sin errores.",
        "   - Sin promesas de rentabilidad ni lenguaje sensacionalista.",
        "   - PROHIBIDO: 'institucional/es' → usar 'participantes de gran tamaño', 'manos fuertes', 'operadores profesionales', 'liquidez pasiva'.",
        "",
        "7. **SALIDA JSON REQUERIDA** (estructura exacta):",
        "```json",
        "{",
        '  "bloque_guion": {',
        '    "bloque_num": number,',
        '    "segmentos_generados": [',
        "      {",
        '        "orden": number,',
        '        "concepto_central": "string",',
        '        "objetivo_segmento": "string",',
        '        "ideas_clave": ["string"],',
        '        "ejemplos_sugeridos": ["string"],',
        '        "guion_teleprompter": "string - GUION COMPLETO DEL SEGMENTO (150-250 palabras)",',
        '        "terminos_tecnicos": ["string"]',
        "      }",
        "    ]",
        "  }",
        "}",
        "```",
        "",
        "Genera UNICAMENTE el JSON válido con la estructura anterior.",
        "El campo 'orden' debe coincidir exactamente con el esquema original.",
    ]
    return "\n".join(prompt_lines)


def call_screenwriter_block(model, prompt, bloque_num: int, max_retries=3):
    """Genera un bloque específico de segmentos con validación."""
    for attempt in range(max_retries):
        print(f"  [Guionista-Bloque {bloque_num}] Intento {attempt+1}/{max_retries} con modelo: {model}")
        raw = call_llm(model, prompt, temperature=0.3)
        if not raw:
            continue
        cleaned = clean_json_string(raw)
        match = re.search(r'(\{.*\})', cleaned, re.DOTALL)
        if match:
            cleaned = match.group(1)
        try:
            parsed = json.loads(cleaned)
            if "bloque_guion" not in parsed:
                raise ValueError("Falta 'bloque_guion'")
            bg = parsed["bloque_guion"]
            required = ["bloque_num", "segmentos_generados"]
            for req in required:
                if req not in bg:
                    raise ValueError(f"Falta campo requerido en bloque_guion: {req}")
            if bg["bloque_num"] != bloque_num:
                raise ValueError(f"Número de bloque incorrecto: {bg['bloque_num']} (esperado {bloque_num})")
            segmentos = bg["segmentos_generados"]
            if not isinstance(segmentos, list) or len(segmentos) == 0:
                raise ValueError("Lista de segmentos vacía o inválida")
            # Validar cada segmento
            for i, seg in enumerate(segmentos):
                req_fields = ["orden", "concepto_central", "objetivo_segmento", "ideas_clave", "ejemplos_sugeridos", "guion_teleprompter", "terminos_tecnicos"]
                for rf in req_fields:
                    if rf not in seg:
                        raise ValueError(f"Segmento {i+1}: falta campo '{rf}'")
                if not seg.get("guion_teleprompter") or len(seg["guion_teleprompter"].split()) < 80:
                    raise ValueError(f"Segmento {seg.get('orden', i+1)}: guion_teleprompter muy corto ({len(seg.get('guion_teleprompter', '').split())} palabras, mínimo 80)")
                if len(seg["guion_teleprompter"].split()) < 140:
                    print(f"  [Guionista-Bloque {bloque_num}] Advertencia: Segmento {seg['orden']} tiene {len(seg['guion_teleprompter'].split())} palabras (recomendado >=140)")
            print(f"  [Guionista-Bloque {bloque_num}] OK Generado correctamente: {len(segmentos)} segmentos")
            return parsed
        except Exception as e:
            print(f"  [Guionista-Bloque {bloque_num}] Error parseo/validación: {e}")
            if attempt < max_retries - 1:
                prompt += f"\n\n--- FEEDBACK ---\nError: {e}\nCorrige y genera JSON válido con estructura exacta. Cada segmento debe tener guion_teleprompter de 150-250 palabras."
    return None


def join_blocks(esquema: dict, bloques_generados: list) -> dict:
    """Une todos los bloques generados en un guion_educativo completo."""
    # Verificar que todos los bloques están presentes y en orden
    bloques_ordenados = sorted(bloques_generados, key=lambda b: b["bloque_guion"]["bloque_num"])
    total_bloques_esperados = (esquema["total_segmentos_centrales"] + BLOCK_SIZE - 1) // BLOCK_SIZE
    if len(bloques_ordenados) != total_bloques_esperados:
        raise ValueError(f"Faltan bloques: generados {len(bloques_ordenados)}, esperados {total_bloques_esperados}")
    
    # Verificar números de bloque consecutivos
    for i, bloque in enumerate(bloques_ordenados):
        if bloque["bloque_guion"]["bloque_num"] != i + 1:
            raise ValueError(f"Bloque fuera de orden: esperado {i+1}, recibido {bloque['bloque_guion']['bloque_num']}")
    
    # Unir segmentos preservando orden original
    todos_segmentos = []
    for bloque in bloques_ordenados:
        for seg in bloque["bloque_guion"]["segmentos_generados"]:
            todos_segmentos.append(seg)
    
    # Verificar orden consecutivo global
    for i, seg in enumerate(todos_segmentos):
        if seg["orden"] != i + 1:
            raise ValueError(f"Orden de segmento incorrecto tras unión: posición {i+1}, orden {seg['orden']}")
    
    # Verificar que coinciden con el esquema
    if len(todos_segmentos) != esquema["total_segmentos_centrales"]:
        raise ValueError(f"Número de segmentos no coincide con esquema: {len(todos_segmentos)} vs {esquema['total_segmentos_centrales']}")
    
    for i, seg in enumerate(todos_segmentos):
        plan = esquema["segmentos_planificados"][i]
        if seg["concepto_central"] != plan["concepto_central"]:
            print(f"  [Union] Advertencia: Segmento {i+1} concepto_central diverge del esquema ('{seg['concepto_central']}' vs '{plan['concepto_central']}')")
    
    print(f"  [Union] OK - Bloques unidos correctamente: {len(todos_segmentos)} segmentos")
    
    return {
        "guion_educativo": {
            "titulo": esquema["titulo"],
            "objetivo_educativo": esquema["objetivo_educativo"],
            "tiene_transcripcion_fuente": esquema["tiene_transcripcion_fuente"],
            "segmentos_pedagogicos": todos_segmentos
        }
    }


def generate_screenwriter_by_blocks(model, tema: str, research: dict, extra_context: str, max_retries_per_block=3):
    """Orquesta la generación completa del Guionista por bloques."""
    print(f"\n=== GUIONISTA POR BLOQUES (modelo: {model}) ===")
    
    # Paso 1: Generar esquema completo
    print("  [1/3] Generando esquema completo del episodio...")
    schema_prompt = build_schema_prompt(tema, research, extra_context)
    schema_result = call_screenwriter_schema(model, schema_prompt)
    if not schema_result:
        raise ValueError("Falló la generación del esquema tras reintentos")
    esquema = schema_result["esquema_episodio"]
    
    # Paso 2: Dividir en bloques
    bloques = divide_into_blocks(esquema["segmentos_planificados"])
    print(f"  [2/3] Episodio dividido en {len(bloques)} bloques de ~{BLOCK_SIZE} segmentos")
    
    # Paso 3: Generar cada bloque secuencialmente
    bloques_generados = []
    segmentos_previos = []  # Acumula segmentos ya generados para contexto
    
    for bloque in bloques:
        bloque_num = bloque["bloque_num"]
        print(f"  [3/3] Generando bloque {bloque_num}/{len(bloques)} (segmentos {bloque['orden_inicio']}-{bloque['orden_fin']})...")
        
        block_prompt = build_block_prompt(tema, research, esquema, bloque, segmentos_previos, extra_context)
        block_result = call_screenwriter_block(model, block_prompt, bloque_num, max_retries_per_block)
        
        if not block_result:
            raise ValueError(f"Falló la generación del bloque {bloque_num} tras {max_retries_per_block} reintentos")
        
        bloques_generados.append(block_result)
        # Acumular segmentos para contexto del siguiente bloque
        segmentos_previos.extend(block_result["bloque_guion"]["segmentos_generados"])
    
    # Paso 4: Unir bloques
    print("  [Unión] Uniéndose bloques generados...")
    guion_completo = join_blocks(esquema, bloques_generados)
    
    return guion_completo


# ========================================================================
# FASE 2: DIRECTOR VISUAL
# ========================================================================

def build_director_prompt(guion_educativo: dict, research: dict) -> str:
    # Catálogo simplificado para el director
    catalog_summary = ""
    for comp, info in COMPONENT_CATALOG.items():
        catalog_summary += f"### {comp}\n{info['descripcion']}\n**Datos requeridos:** {json.dumps(info['datos_requeridos'], ensure_ascii=False)}\n**Cuándo usar:** {info['cuando_usar']}\n\n"

    anim_summary = ""
    for cat, anims in ANIMATION_CATALOG.items():
        if isinstance(anims, list) and anims:
            anim_summary += f"- {cat}: {', '.join(anims[:5])}{'...' if len(anims)>5 else ''}\n"

    segmentos_text = ""
    for seg in guion_educativo["segmentos_pedagogicos"]:
        segmentos_text += f"\n--- SEGMENTO {seg['orden']}: {seg['concepto_central']} ---\n"
        segmentos_text += f"Objetivo: {seg['objetivo_segmento']}\n"
        segmentos_text += f"Ideas clave: {'; '.join(seg['ideas_clave'])}\n"
        segmentos_text += f"Ejemplos sugeridos: {'; '.join(seg['ejemplos_sugeridos'])}\n"
        segmentos_text += f"Términos técnicos: {', '.join(seg['terminos_tecnicos'])}\n"

    prompt_lines = [
        "FASE 2 — DIRECTOR VISUAL DSTRADE",
        "",
        "Tu responsabilidad: Convertir el GUION EDUCATIVO en DIRECCIÓN VISUAL DETALLADA.",
        "Recibes el guion completo y decides CÓMO representarlo visualmente.",
        "NO reescribes el teleprompter. NO inventas contenido educativo. NO resumas el teleprompter.",
        "NO incluyas el teleprompter en tu respuesta. El programa lo asociará automáticamente.",
        "",
        f"TÍTULO DEL EPISODIO: {guion_educativo['titulo']}",
        f"OBJETIVO EDUCATIVO: {guion_educativo['objetivo_educativo']}",
        f"TIENE TRANSCRIPCIÓN FUENTE: {guion_educativo['tiene_transcripcion_fuente']}",
        "",
        "SEGMENTOS PEDAGÓGICOS DEL GUIONISTA (para que entiendas el contenido y decidas la representación visual):",
        segmentos_text,
        "",
        "CATÁLOGO DE COMPONENTES VISUALES DISPONIBLES (usa SOLO estos tipos):",
        catalog_summary,
        "",
        "ANIMACIONES DISPONIBLES (referencia, elige apropiadas):",
        anim_summary,
        "",
        "REGLAS ESTRICTAS — DIRECTOR VISUAL:",
        "",
        "1. **MAPEO 1:1 SEGMENTO → DIAPOSITIVA**:",
        "   - Cada segmento pedagógico se convierte en UNA diapositiva (salvo casos excepcionales).",
        "   - Añade diapositiva de PORTADA al inicio y CIERRE al final.",
        f"   - Total diapositivas objetivo: {TARGET_SLIDES} (rango {MIN_SLIDES}-{MAX_SLIDES}).",
        "",
        "2. **EL DIRECTOR NO GENERA TELEPROMPTER**:",
        "   - Tu respuesta NO debe incluir ningún campo 'guion_teleprompter'.",
        "   - El programa fusionará automáticamente el teleprompter original del Guionista con tus decisiones visuales.",
        "   - La correspondencia se hace por 'orden' y 'concepto_central' (identificadores estables).",
        "",
        "3. **SELECCIÓN INTELIGENTE DE COMPONENTES**:",
        "   - Footprint: cuando se explica Bid/Ask diagonal, stacked imbalance, absorption, single prints DENTRO de la vela.",
        "   - Volume Profile: cuando se explica POC, VAH/VAL, Value Area, HVN/LVN, distribución histórica.",
        "   - DOM: cuando se explica liquidez en tiempo real, concentraciones, niveles consumidos, muros.",
        "   - Diagramas: para flujos de decisión, relaciones VP→FP→CVD, procesos multi-paso.",
        "   - Chart-card: para ejemplos de trades con métricas (entrada, stop, target, CVD alignment).",
        "   - Analysis-card: para insights operativos, reglas de decisión, síntesis multi-factor.",
        "   - Concept-card: para 3-5 definiciones técnicas fundamentales.",
        "   - Comparativa: para errores vs aciertos, lectura superficial vs profunda, antes/después.",
        "   - Proceso: para secuencias mecánicas (líquidez → agresión → consumo → desplazamiento).",
        "   - Definition-card: para glosario de términos técnicos clave.",
        "   - Key-points-card: para checklists, preguntas de validación, riesgos vs prácticas.",
        "",
        "4. **PRINCIPIOS DE DIRECCIÓN VISUAL**:",
        "   - Prioriza gráficos/esquemas financieros sobre tarjetas de texto.",
        "   - NO uses un gráfico si no ayuda a explicar el concepto.",
        "   - NO repitas el mismo diseño de diapositiva consecutivamente.",
        "   - Destaca visualmente elementos importantes (resaltados, animaciones específicas).",
        "   - Evita diapositivas saturadas; una idea principal por slide.",
        "   - Mantén jerarquía visual clara.",
        "   - NO inventes datos financieros como reales; usa datos ilustrativos y márcalos como 'ejemplo'.",
        "   - NO añadas conceptos no explicados en el guion.",
        "   - PROHIBIDO: 'institucional/es' → usar 'participantes de gran tamaño', 'manos fuertes', 'operadores profesionales', 'liquidez pasiva'.",
        "",
        "5. **ANIMACIONES APROPIADAS**:",
        "   - Asigna clases de animación por componente (ej: fp-anim-imbalance para celdas de imbalance).",
        "   - Usa stagger-1..stagger-12 para entrada escalonada de elementos.",
        "   - Animaciones de énfasis (emphasis-sweep, emphasis-glow) solo en elementos clave del guion.",
        "",
        "6. **JUSTIFICACIÓN INTERNA**:",
        "   - Para cada diapositiva, incluye campo '_justificacion_visual' explicando POR QUÉ elegiste ese componente y esos datos.",
        "   - Este campo NO se muestra en la presentación; es metadato para auditoría.",
        "",
        "7. **SALIDA JSON REQUERIDA**:",
        "```json",
        "{",
        '  "direccion_visual": {',
        '    "titulo": "string",',
        '    "total_diapositivas": number,',
        '    "diapositivas": [',
        "      {",
        '        "orden": 1,',
        '        "tipo_componente": "portada|concept-card|comparativa|proceso|dom|footprint|volume_profile|analysis-card|definition-card|key-points-card|chart-card|diagram-card|cierre",',
        '        "concepto_central": "string - del segmento original",',
        '        "datos_componente": { ... estructura exacta según catálogo ... },',
        '        "animaciones_sugeridas": {',
        '          "contenedor": "anim-fade-up stagger-1",',
        '          "elementos_internos": {"selector": "clase-animacion"}',
        '        },',
        '        "_justificacion_visual": "string - por qué este componente, por qué estos datos, qué destaca"',
        "      }",
        "    ]",
        "  }",
        "}",
        "```",
        "",
        "**NOTA IMPORTANTE SOBRE TELEPROMPTER EN PORTADA Y CIERRE:**",
        "El Guionista NO genera segmentos para portada ni cierre. Por tanto, para las diapositivas",
        "con tipo_componente 'portada' (orden=1) y 'cierre' (orden=total), DEBES incluir un campo",
        "'guion_teleprompter' con el texto completo para esa diapositiva. Para el resto de diapositivas",
        "(segmentos centrales), NO incluyas guion_teleprompter — el programa lo tomará del Guionista.",
        "",
        "Genera UNICAMENTE el JSON válido con la estructura anterior."
    ]
    return "\n".join(prompt_lines)


def call_director(model, prompt, guion_educativo, max_retries=3):
    for attempt in range(max_retries):
        print(f"  [Director] Intento {attempt+1}/{max_retries} con modelo: {model}")
        raw = call_llm(model, prompt, temperature=0.25)
        if not raw:
            continue
        cleaned = clean_json_string(raw)
        match = re.search(r'(\{.*\})', cleaned, re.DOTALL)
        if match:
            cleaned = match.group(1)
        try:
            parsed = json.loads(cleaned)
            if "direccion_visual" not in parsed:
                raise ValueError("Falta 'direccion_visual'")
            dv = parsed["direccion_visual"]
            required = ["titulo", "total_diapositivas", "diapositivas"]
            for req in required:
                if req not in dv:
                    raise ValueError(f"Falta campo requerido en direccion_visual: {req}")
            slides = dv["diapositivas"]
            if not isinstance(slides, list) or len(slides) < MIN_SLIDES:
                raise ValueError(f"Pocas diapositivas: {len(slides)} (mínimo {MIN_SLIDES})")
            if len(slides) > MAX_SLIDES:
                raise ValueError(f"Muchas diapositivas: {len(slides)} (máximo {MAX_SLIDES})")
            # Validar estructura de cada slide (sin guion_teleprompter)
            for i, slide in enumerate(slides):
                req_fields = ["orden", "tipo_componente", "concepto_central", "datos_componente", "_justificacion_visual"]
                for rf in req_fields:
                    if rf not in slide:
                        raise ValueError(f"Slide {i+1}: falta campo '{rf}'")
                if slide["tipo_componente"] not in COMPONENT_CATALOG:
                    raise ValueError(f"Slide {i+1}: tipo_componente inválido '{slide['tipo_componente']}'")
                # Verificar que portada es primera y cierre es última
                if i == 0 and slide["tipo_componente"] != "portada":
                    raise ValueError("Primera diapositiva debe ser 'portada'")
                if i == len(slides) - 1 and slide["tipo_componente"] != "cierre":
                    raise ValueError("Última diapositiva debe ser 'cierre'")
            print(f"  [Director] OK Generado correctamente: {len(slides)} diapositivas")
            return parsed
        except Exception as e:
            print(f"  [Director] Error parseo/validación: {e}")
            if attempt < max_retries - 1:
                prompt += f"\n\n--- FEEDBACK ---\nError: {e}\nCorrige y genera JSON válido. Usa SOLO tipos de componente del catálogo. Estructura exacta. NO incluyas guion_teleprompter."
    return None


# ========================================================================
# CONSTRUCCIÓN FINAL DEL EPISODIO (fusionar ambas fases)
# ========================================================================

def build_final_episode(guion_educativo: dict, direccion_visual: dict) -> dict:
    """Combina el guion educativo con la dirección visual en el formato final esperado por la presentación.
    
    El teleprompter se toma EXCLUSIVAMENTE del Guionista (guion_educativo) para garantizar
    fidelidad carácter por carácter. La correspondencia se hace por 'orden' y 'concepto_central'.
    
    Nota: El Guionista genera solo los segmentos pedagógicos centrales (sin portada ni cierre).
    El Director añade portada (orden=1) y cierre (orden=total) y numera consecutivamente.
    La fusión debe mapear correctamente: portada y cierre usan teleprompter del Director
    (ya que el Guionista no los genera), mientras que los segmentos centrales usan
    el teleprompter original del Guionista.
    """
    # Manejar ambos formatos: con o sin wrapper "direccion_visual"
    dv = direccion_visual.get("direccion_visual", direccion_visual)
    
    # Crear mapa de segmentos del Guionista por orden para búsqueda rápida
    # El Guionista numera sus segmentos desde 1, pero el Director añade portada al inicio
    # Por tanto: Director orden 1 = portada, Director orden 2 = Guionista orden 1, etc.
    segmentos_guionista = {seg["orden"]: seg for seg in guion_educativo["segmentos_pedagogicos"]}
    num_segmentos_guionista = len(guion_educativo["segmentos_pedagogicos"])
    
    slides = []
    for slide_dv in dv["diapositivas"]:
        orden = slide_dv["orden"]
        concepto_central = slide_dv["concepto_central"]
        tipo_componente = slide_dv["tipo_componente"]
        
        # Determinar si es portada o cierre (añadidos por Director, no en Guionista)
        es_portada = (orden == 1 and tipo_componente == "portada")
        es_cierre = (orden == len(dv["diapositivas"]) and tipo_componente == "cierre")
        
        if es_portada or es_cierre:
            # Para portada y cierre, el Director SÍ debe proporcionar el teleprompter
            # ya que el Guionista no genera estos segmentos
            guion_original = slide_dv.get("guion_teleprompter", "")
            if not guion_original:
                # Fallback: generar teleprompter básico si el Director no lo proveyó
                if es_portada:
                    guion_original = f"Bienvenidos a DSTRADE. En este episodio exploraremos {guion_educativo['titulo']}."
                else:
                    guion_original = "Gracias por ver este episodio de DSTRADE. Aplica lo aprendido en tu operativa diaria."
            segmento_ref = {"orden": orden, "concepto_central": concepto_central}
        else:
            # Segmento central: mapear al Guionista
            # Director orden N (N>=2) -> Guionista orden N-1
            guionista_orden = orden - 1
            segmento_guionista = segmentos_guionista.get(guionista_orden)
            
            # Verificación de correspondencia: si no coincide por orden ajustado, buscar por concepto_central
            if not segmento_guionista or segmento_guionista["concepto_central"] != concepto_central:
                # Buscar por concepto_central como fallback
                for seg in guion_educativo["segmentos_pedagogicos"]:
                    if seg["concepto_central"] == concepto_central:
                        segmento_guionista = seg
                        guionista_orden = seg["orden"]
                        break
            
            if not segmento_guionista:
                # Esto no debería ocurrir si la arquitectura funciona, pero por seguridad
                raise ValueError(f"No se encontró segmento del Guionista para Director orden={orden} (Guionista orden={guionista_orden}), concepto='{concepto_central}'")
            
            # Teleprompter ORIGINAL del Guionista (inmutable, carácter por carácter)
            guion_original = segmento_guionista["guion_teleprompter"]
            segmento_ref = {"orden": guionista_orden, "concepto_central": segmento_guionista["concepto_central"]}
        
        slide = {
            "id": orden,
            "tipo": tipo_componente,
            "titulo": concepto_central,
            "subtitulo": "",  # Se puede inferir o dejar vacío
            "datos": slide_dv["datos_componente"],
            "guion_teleprompter": guion_original
        }
        # Añadir metadatos internos para auditoría (no usados por la presentación)
        slide["_meta"] = {
            "justificacion_visual": slide_dv.get("_justificacion_visual", ""),
            "animaciones_sugeridas": slide_dv.get("animaciones_sugeridas", {}),
            "segmento_guionista_orden": segmento_ref["orden"],
            "segmento_guionista_concepto": segmento_ref["concepto_central"],
            "es_portada_o_cierre": es_portada or es_cierre
        }
        slides.append(slide)
    
    return {
        "titulo": dv["titulo"],
        "marca": "DSTRADE",
        "diapositivas": slides
    }


# ========================================================================
# VALIDACIÓN FINAL
# ========================================================================

def count_teleprompter_words(parsed_json):
    total = 0
    slides = parsed_json.get("diapositivas", [])
    for slide in slides:
        guion = slide.get("guion_teleprompter", "")
        words = len(guion.split())
        total += words
    return total


def tiene_texto_repetitivo(guion: str, umbral_similitud: float = 0.8) -> bool:
    parrafos = [p.strip() for p in guion.split('\n') if p.strip()]
    if len(parrafos) < 2:
        return False
    for i in range(len(parrafos)):
        for j in range(i + 1, len(parrafos)):
            palabras_i = set(parrafos[i].lower().split())
            palabras_j = set(parrafos[j].lower().split())
            if not palabras_i or not palabras_j:
                continue
            interseccion = palabras_i & palabras_j
            union = palabras_i | palabras_j
            similitud = len(interseccion) / len(union) if union else 0
            if similitud > umbral_similitud:
                return True
    return False


def validate_episode(parsed_json):
    print(">>> VALIDATE_EPISODE ENTRY <<<", file=sys.stderr, flush=True)
    errors = []
    warnings = []

    slides = parsed_json.get("diapositivas", [])

    if len(slides) < MIN_SLIDES:
        errors.append(f"Demasiadas pocas diapositivas: {len(slides)} (mínimo {MIN_SLIDES})")
    elif len(slides) > MAX_SLIDES:
        warnings.append(f"Muchas diapositivas: {len(slides)} (recomendado máximo {MAX_SLIDES})")
    elif len(slides) < TARGET_SLIDES:
        warnings.append(f"Pocas diapositivas: {len(slides)} (objetivo {TARGET_SLIDES})")

    if slides:
        if slides[0].get("tipo") != "portada":
            errors.append("La primera diapositiva debe ser tipo 'portada'")
        if slides[-1].get("tipo") != "cierre":
            errors.append("La ultima diapositiva debe ser tipo 'cierre'")

    for i, slide in enumerate(slides):
        guion = slide.get("guion_teleprompter", "")
        if not guion or len(guion.strip()) < 50:
            errors.append(f"Diapositiva {i+1} ({slide.get('tipo', 'unknown')}): guion_teleprompter demasiado corto o ausente")
        if not slide.get("tipo"):
            errors.append(f"Diapositiva {i+1}: falta campo 'tipo'")
        if tiene_texto_repetitivo(guion):
            errors.append(f"Diapositiva {i+1} ({slide.get('tipo', 'unknown')}): guion_teleprompter contiene párrafos repetidos o muy similares")
        words = len(guion.split())
        if words < MIN_WORDS_PER_SLIDE:
            warnings.append(f"Diapositiva {i+1} ({slide.get('tipo', 'unknown')}): teleprompter corto ({words} palabras, mínimo {MIN_WORDS_PER_SLIDE})")

    total_words = count_teleprompter_words(parsed_json)
    if total_words < MIN_TELEPROMPTER_WORDS:
        errors.append(f"Teleprompter demasiado corto: {total_words} palabras (mínimo {MIN_TELEPROMPTER_WORDS}, objetivo {TARGET_TELEPROMPTER_WORDS})")
    elif total_words > MAX_TELEPROMPTER_WORDS:
        warnings.append(f"Teleprompter muy largo: {total_words} palabras (máximo {MAX_TELEPROMPTER_WORDS}, objetivo {TARGET_TELEPROMPTER_WORDS})")
    elif total_words < TARGET_TELEPROMPTER_WORDS:
        warnings.append(f"Teleprompter por debajo del objetivo: {total_words} palabras (objetivo {TARGET_TELEPROMPTER_WORDS})")

    full_text = json.dumps(parsed_json, ensure_ascii=False).lower()
    if "institucional" in full_text or "institucionales" in full_text:
        errors.append("Contiene palabra prohibida: 'institucional/es'")

    if slides:
        cierre = slides[-1]
        llamada = cierre.get("datos", {}).get("llamada", "").lower()
        marketing_keywords = ["suscribete", "suscribete", "like", "comenta", "comparte", "campana", "notificaciones", "dale like"]
        for kw in marketing_keywords:
            if kw in llamada:
                errors.append(f"Cierre contiene CTA de marketing prohibido: '{kw}'")

    return errors, warnings, count_teleprompter_words(parsed_json)


# ========================================================================
# FALLBACK LOCAL (usa lógica original completa adaptada)
# ========================================================================

def build_fallback_slide(tipo: str, id_num: int, titulo: str, subtitulo: str, datos: dict, guion: str) -> dict:
    return {"id": id_num, "tipo": tipo, "titulo": titulo, "subtitulo": subtitulo, "datos": datos, "guion_teleprompter": guion}

def generate_fallback_episode(tema: str, research_content: str = "") -> dict:
    research = parse_research(research_content)
    episode_type = determine_episode_type(research)
    
    # Textos base para fallback
    def traducir_titulo_si_ingles(titulo: str) -> str:
        traducciones = {
            "I STUDIED ORDER FLOW TRADING FOR 5 YEARS FOOTPRINT CHARTS BEAT EVERYTHING": "ESTUDIE ORDER FLOW TRADING DURANTE 5 AÑOS: LOS FOOTPRINT CHARTS SUPERAN A TODO",
            "HOW I READ STACKED IMBALANCES ON A FOOTPRINT": "CÓMO LEO DESEQUILIBRIOS APILADOS EN UN FOOTPRINT",
        }
        if titulo.upper() == titulo and len(titulo.split()) > 3:
            for eng, esp in traducciones.items():
                if eng.upper() in titulo.upper():
                    return titulo.upper().replace(eng.upper(), esp.upper())
        return titulo
    
    titulo_principal = traducir_titulo_si_ingles(tema.upper())
    subtitulos = {
        'stacked_imbalance': "Lectura avanzada de desequilibrios apilados en Footprint: identificación, interpretación y aplicación práctica.",
        'footprint_general': "Fundamentos de lectura de Footprint: desequilibrios, absorción y estructura de mercado.",
        'order_flow_general': "Fundamentos de Order Flow: microestructura, liquidez y lectura de mercado."
    }
    subtitulo_portada = subtitulos.get(episode_type, subtitulos['order_flow_general'])
    
    # Guiones largos para cumplir mínimos
    guion_portada = f"""Bienvenidos a DSTRADE. En este episodio vamos a explorar {research.get('titulo', 'el tema seleccionado')}, un concepto fundamental para entender como se mueve realmente el precio en los mercados de futuros. No nos basaremos en indicadores rezagados, sino en la microestructura real: quien compra, quien vende, y por que el precio se desplaza de un tick a otro. La lectura del mercado a traves del Order Flow nos permite ver lo que los indicadores tradicionales no muestran: la intencion real de los participantes, la lucha entre compradores y vendedores en cada nivel de precio, y la dinamica que genera el movimiento. Vamos a desglosar los conceptos fundamentales, analizar como leer el Footprint, el DOM y el Volume Profile, y entender como aplicar esto en nuestra operativa diaria. No buscamos promesas de rentabilidad ni metodos magicos, sino una comprension profunda de la mecanica del mercado. El Order Flow es la ventana a la intencion real de los participantes: nos muestra quien compra, quien vende, con que urgencia, y en que niveles. Cuando leemos el Footprint, vemos dentro de cada vela: separa el volumen ejecutado en el Bid de las ventas agresivas, del volumen en el Ask de las compras agresivas. El Delta nos da el balance neto por vela, y el CVD nos muestra la intencion acumulada de los grandes participantes a lo largo de la sesion. El Volume Profile nos dice donde se ha negociado mas volumen: el POC marca el punto de control, el VAH y VAL delimitan la zona de valor. El DOM nos muestra la liquidez en tiempo real. Todo esto junto forma un mapa completo de la subasta. En este episodio, basandonos en la investigacion del video "{research.get('titulo', 'el tema')}" del canal {research.get('canal', 'desconocido')}, vamos a desarrollar estos conceptos con profundidad tecnica y ejemplos practicos. No buscamos promesas de rentabilidad ni metodos magicos, sino una comprension profunda y aplicable de la mecanica del mercado para que puedas operar con claridad y precision."""
    
    guion_conceptos = """Para entender Order Flow, primero hay que separar dos fuerzas opuestas que conviven en el libro de ordenes. La liquidez pasiva son ordenes limite que esperan pacientemente un precio fijo en el BID o en el ASK. Son los participantes que proporcionan profundidad al mercado, que ponen contrapartida disponible para quien quiera ejecutar ya. La agresion a mercado son ordenes que cruzan el spread al instante, consumen esa liquidez y obligan al precio a desplazarse al siguiente tick. No hay movimiento de precio sin consumo de liquidez. El Delta nos dice quien está ganando esa batalla vela a vela: si hay mas volumen agresivo comprador que vendedor, el Delta es positivo y el precio tiende a subir. El CVD, o Cumulative Volume Delta, acumula esa diferencia en el tiempo y nos muestra la intencion neta acumulada de los participantes de gran tamano a lo largo de la sesion. Si el CVD sube mientras el precio se mantiene plano, hay acumulacion silenciosa. Si el CVD diverge del precio, hay una señal de alerta. Estos conceptos no son teoricos: son la base de toda lectura de Order Flow profesional. La liquidez pasiva no es estatica: se coloca, se cancela, se modifica. Los market makers y participantes de gran tamano gestionan su liquidez activamente. Cuando vemos un muro de liquidez en el DOM, no significa que vaya a aguantar: puede ser retirado en milisegundos. Por eso el Footprint es clave: nos muestra lo que realmente se ejecuto, no lo que se anuncio. El Delta por vela nos dice el balance neto de agresividad. Un Delta positivo sostenido indica presion compradora real. Un Delta negativo sostenido indica presion vendedora real. El CVD nos da el contexto temporal: si el CVD hace maximos crecientes mientras el precio hace maximos decrecientes, hay divergencia bajista. Si el CVD hace minimos decrecientes mientras el precio hace minimos crecientes, hay divergencia alcista. Estas divergencias son senales de alerta temprana de posibles giros."""
    
    guion_comparativa = """Cuando miramos un gráfico de velas tradicional solo vemos el resultado final: cuatro precios aislados: apertura, maximo, minimo y cierre. No sabemos si esa vela alcista se construyo con conviccion real o con muy poca liquidez en el libro. No sabemos cuantos contratos fueron necesarios para romper un nivel, ni si un giro es por falta de demanda o por absorcion. Con el Footprint abrimos la vela por dentro y separamos quien espera con ordenes limite y quien golpea a mercado. El desequilibrio diagonal entre Bid y Ask nos dice si hay conviccion real o si el movimiento es frágil. Una vela tradicional te dice el que: abrio aqui, cerro aqui, maximo aqui, minimo aqui. El Footprint te dice el como y el por que: en cada nivel de precio, cuantos contratos se compraron agresivamente en el Ask y cuantos se vendieron agresivamente en el Bid. El desequilibrio diagonal es la clave: comparas el Bid de un precio con el Ask del tick superior. Si el Ask supera ampliamente al Bid en varios niveles consecutivos, hay desequilibrio comprador. Si el Bid supera al Ask, hay desequilibrio vendedor. Un Stacked Imbalance —tres o mas niveles consecutivos con desequilibrio en la misma direccion— confirma iniciativa agresiva sostenida. La absorcion es lo opuesto: volumen agresivo elevado en un extremo pero sin avance de precio. La liquidez pasiva absorbe la agresividad y frena el movimiento. La lectura tradicional reacciona; la lectura de flujo anticipa."""
    
    guion_proceso = """Todo movimiento de precio, sin excepción, sigue esta secuencia de cuatro pasos. Primero, la liquidez pasiva se establece en el Order Book, en los niveles de BID y ASK, creando los puntos de interés que luego serán probados. Segundo, un participante agresivo entra con una Market Order, buscando ejecutar inmediatamente contra esa liquidez. Tercero, y crucial, esa agresividad consume *todos* los contratos disponibles en ese tick. Si solo consume la mitad, el precio se detiene en ese nivel. Cuarto, solo cuando el nivel queda completamente agotado, la subasta no tiene otra opción que saltar al siguiente precio disponible. Entender esta mecánica es clave porque te permite saber dónde *debe* detenerse el precio, no solo dónde *terminó*. Si ves un nivel con baja liquidez pasiva, una inyección agresiva lo atravesará rápido. Si ves un nivel con alta liquidez pasiva, es probable que se detenga ahí, ya sea por absorción o por rechazo. Esta comprensión te da una ventaja predictiva sobre la simple observación del cierre de vela."""
    
    guion_footprint = """El poder del Footprint reside en su lectura diagonal: comparamos el volumen agresivo en el Bid de un nivel con el volumen agresivo en el Ask del tick inmediatamente superior. En la vela alcista, si el Ask domina consistentemente al Bid, estamos ante un Stacked Imbalance alcista, indicando iniciativa agresiva sostenida, ideal para confirmar rupturas. Pero el caso de la vela bajista es más revelador: observamos un volumen masivo de compras agresivas (Ask) en los máximos, pero el precio no avanza; en cambio, el Bid se infla. Esto es Absorción. La liquidez pasiva está absorbiendo la agresividad, frenando el movimiento y señalando un rechazo inminente. Un Stacked Imbalance requiere tres o más niveles consecutivos con una ratio clara, típicamente 3:1 o más. La Absorción, en cambio, es la incapacidad del precio de moverse a pesar de la alta agresividad. Dominar esta distinción es crucial: no todo volumen agresivo es convicción; parte es simplemente liquidez pasiva conteniendo el movimiento. Este es el secreto que la lectura tradicional ignora por completo."""
    
    guion_vp = """El Volume Profile es la memoria horizontal de la subasta. No nos dice qué pasó hoy, sino dónde se ha negociado más volumen históricamente. El POC, Point of Control, es el nivel de máxima aceptación, donde el equilibrio entre agresividad compradora y vendedora fue más fuerte. El VAH y VAL definen la Value Area, el 70% de la actividad; es la zona de consenso. Cuando el precio sale de esta área con un Stacked Imbalance confirmado por Footprint, estamos ante una subasta direccional válida. Los LVN (Low Volume Nodes) son zonas de rechazo rápido; el precio las atraviesa sin detenerse. Los HVN (High Volume Nodes) son zonas de consolidación. Usar el Volume Profile como mapa es vital: te dice dónde están los bloques de liquidez pasiva más grandes. No entres a una ruptura sin saber si está rompiendo un LVN (fácil) o un POC (difícil y con alta probabilidad de retroceso). El mapa te da el contexto estructural necesario antes de aplicar el microscopio del Footprint."""
    
    guion_analisis = """El error más grande es usar una herramienta aislada. El Volume Profile te da el mapa: dónde están los niveles importantes de liquidez pasiva. El Footprint te da el microscopio: qué está pasando *dentro* de la vela en ese nivel (¿absorción o desequilibrio?). Pero el CVD, Cumulative Volume Delta, te da la confirmación de la tendencia: ¿la agresividad es sostenida? Si el precio sube, pero el CVD diverge (hace máximos más bajos), significa que la agresividad compradora no es sostenible y es una señal de agotamiento. La estrategia robusta requiere la alineación: precio en un POC, Footprint mostrando Stacked Imbalance, y CVD confirmando el delta positivo. Esto elimina las falsas rupturas. No es sobre predecir, es sobre confirmar la mecánica de la subasta en tiempo real. Entender esta tríada te permite operar con la certeza de que estás alineado con la intención real de los participantes de gran tamaño, no solo con el movimiento superficial del precio."""
    
    guion_dom = """El DOM, o Depth of Market, es la ventana a la liquidez pasiva *actual*. Mientras el Footprint te muestra lo que *ya pasó* dentro de la vela, el DOM te muestra lo que *está esperando* en este instante. Observar el DOM te ayuda a contextualizar la absorción: si hay una inyección agresiva de compra, pero el Ask está muy profundo, esa agresividad será absorbida por esa liquidez pasiva, frenando el movimiento. Si el BID está muy delgado, una venta agresiva lo consumirá rápido. Usar el DOM junto al Footprint es poderoso: el Footprint te dice que hubo absorción en el máximo, y el DOM te muestra *cuánta* liquidez pasiva quedó esperando en ese nivel o cerca. Esto permite definir stops y objetivos con precisión estructural, no con porcentajes arbitrarios. Es la confirmación en tiempo real de dónde está el 'muro' de liquidez que detiene o impulsa el precio. No es solo ver números; es entender la disposición de la contraparte."""
    
    guion_glosario = """Para operar con rigor, la terminología debe ser precisa. Un Stacked Imbalance no es solo un desequilibrio; es una secuencia de tres o más niveles con una ratio clara, confirmando convicción. La Absorción es el contrapunto: mucha agresividad sin movimiento, porque la liquidez pasiva está conteniendo. El POC es el ancla estructural, el nivel de máxima aceptación. El CVD Divergence es una alerta de agotamiento, más fiable que solo mirar el precio. Y los Single Prints, niveles con iniciativa sin oposición, son confirmaciones potentes. Dominar estos conceptos te permite dejar de interpretar velas y empezar a leer la mecánica de la subasta. No son jerga; son el lenguaje técnico que describe la interacción real entre agresividad y liquidez pasiva. Si no entiendes la diferencia entre Absorción y Stacked Imbalance, estás operando a ciegas, asumiendo que todo volumen agresivo es positivo."""
    
    guion_errores = """Los errores más costosos provienen de la simplificación. El error número uno es confiar solo en el Delta; el Footprint te dice *cómo* se generó ese delta. El segundo es entrar en rupturas sin ver el volumen agresivo real; una ruptura sin pies es una trampa de liquidez. El tercer error es operar sin el mapa del Volume Profile; ignorar el POC es ignorar el punto de máxima aceptación histórica. La solución es un proceso secuencial: primero, identifica la zona estructural con Volume Profile. Segundo, espera el pullback. Tercero, usa Footprint para confirmar si es un Stacked Imbalance o Absorción. Cuarto, usa CVD para confirmar la sostenibilidad. Finalmente, tu stop loss no es un número arbitrario; es estructural: debe ir detrás de un LVN o en el lado opuesto de un POC. Esta disciplina te protege de las trampas de liquidez y te enfoca en la mecánica real de la subasta."""
    
    guion_cierre = """Para concluir, quiero que te lleves estas tres reglas operativas como tu guía diaria. Primero, recuerda que la liquidez pasiva atrae al precio; los grandes participantes ejecutan donde hay contraparte disponible en el DOM y en los POC del Volume Profile. Segundo, toda ruptura debe ser validada por el Footprint: si no hay un Stacked Imbalance real, es ruido y trampa. Tercero, la Absorción es tu señal de alerta de agotamiento; mucho volumen sin avance de precio significa que la liquidez pasiva está conteniendo la agresividad y un giro es probable. Aplica este marco de validación cruzada en tu próxima sesión. El Order Flow no es una estrategia mágica, es la lectura precisa de la mecánica de la subasta. Deja de adivinar y empieza a leer la evidencia de lo que está sucediendo en tiempo real. Esto ha sido DSTRADE, enfocado en la comprensión técnica profunda. Hasta la próxima sesión de análisis de mercado."""
    
    slides = [
        build_fallback_slide("portada", 1, titulo_principal, subtitulo_portada, 
            {"etiqueta": "EPISODIO EDUCATIVO · ORDER FLOW", "mercado": "Futuros (NQ, ES, CL, GC)", "enfoque": "Microestructura, Liquidez, Footprint, Volume Profile"},
            guion_portada),
        build_fallback_slide("concept-card", 2, "CONCEPTOS FUNDAMENTALES: LIQUIDEZ Y AGRESIÓN",
            "Las dos fuerzas que mueven el mercado: quien provee y quien consume.",
            {"kicker": "FUNDAMENTOS DE ORDER FLOW", "conceptos": [
                {"icono": "📊", "titulo": "Liquidez Pasiva", "descripcion": "Órdenes limite que descansan en el libro (BID/ASK) esperando contrapartida. Proporcionan profundidad y actuan como freno o muro.", "tags": ["BID", "ASK", "PROFUNDIDAD"]},
                {"icono": "⚡", "titulo": "Iniciativa Agresiva", "descripcion": "Órdenes a mercado (Market) que cruzan el spread al instante. Consumen la liquidez disponible y son el unico combustible capaz de desplazar el precio tick a tick.", "tags": ["MARKET", "CONSUMO", "URGENCIA"]},
                {"icono": "🔄", "titulo": "Delta y CVD", "descripcion": "El Delta mide la diferencia neta entre volumen agresivo comprador y vendedor por vela. El CVD acumula esa diferencia en el tiempo, revelando la intencion neta de los participantes de gran tamano.", "tags": ["DELTA", "CVD", "INTENCIÓN NETA"]}
            ]}, guion_conceptos),
        build_fallback_slide("comparativa", 3, "LECTURA TRADICIONAL VS ORDER FLOW",
            "Lo que muestra una vela japonesa frente a lo que ocurre dentro del libro de ordenes.",
            {"izquierda": {"etiqueta": "ANALISIS SUPERFICIAL", "titulo": "LIMITACIONES DE VELAS TRADICIONALES", "items": [
                "Muestra solo apertura, maximo, minimo y cierre.",
                "Oculta cuantos contratos fueron necesarios para romper un nivel.",
                "No distingue si un giro es por falta de demanda o por absorcion.",
                "Obliga a reaccionar cuando el desplazamiento ya termino."
            ]}, "derecha": {"etiqueta": "LECTURA DE FLUJO", "titulo": "VISIÓN INTERNA CON FOOTPRINT", "items": [
                "Separa volumen ejecutado en BID (ventas agresivas) vs ASK (compras agresivas).",
                "Identifica donde la liquidez pasiva frena una iniciativa agresiva.",
                "Detecta desequilibrios reales (Delta) antes del cierre de vela.",
                "Permite validar si una ruptura tiene participacion real detras."
            ]}}, guion_comparativa),
        build_fallback_slide("proceso", 4, "ANATOMÍA DE UN DESPLAZAMIENTO DE PRECIO",
            "Secuencia exacta desde el reposo de liquidez hasta el cambio de cotizacion.",
            {"pasos": [
                {"numero": "01", "titulo": "LIQUIDEZ PASIVA", "descripcion": "Órdenes limite descansan en BID y ASK esperando contrapartida a precio fijo."},
                {"numero": "02", "titulo": "INICIATIVA AGRESIVA", "descripcion": "Entran ordenes Market con urgencia aceptando pagar el ASK o vender directo al BID."},
                {"numero": "03", "titulo": "CONSUMO DEL NIVEL", "descripcion": "Los contratos agresivos agotan la totalidad de la liquidez pasiva en ese tick especifico."},
                {"numero": "04", "titulo": "DESPLAZAMIENTO", "descripcion": "Al quedar vacio el escalon, la subasta salta automaticamente al siguiente precio disponible."}
            ]}, guion_proceso),
        build_fallback_slide("footprint", 5, "FOOTPRINT: DESEQUILIBRIO Y ABSORCIÓN EN ACCIÓN",
            "La clave es la comparación diagonal: Bid vs Ask en niveles adyacentes.",
            {"vela_1": {"tipo": "alcista", "etiqueta": "VELA ALCISTA · DESEQUILIBRIO EN ASK", "niveles": [
                {"precio": "21451.00", "bid": 14, "ask": 68, "resaltado": "ask"},
                {"precio": "21450.75", "bid": 22, "ask": 118, "resaltado": "ask"},
                {"precio": "21450.50", "bid": 19, "ask": 94, "resaltado": "ask"},
                {"precio": "21450.25", "bid": 31, "ask": 42, "resaltado": "none"}
            ]}, "vela_2": {"tipo": "bajista", "etiqueta": "VELA BAJISTA · ABSORCIÓN EN MÁXIMOS", "niveles": [
                {"precio": "21451.50", "bid": 45, "ask": 312, "resaltado": "absorcion"},
                {"precio": "21451.25", "bid": 140, "ask": 285, "resaltado": "absorcion"},
                {"precio": "21451.00", "bid": 168, "ask": 64, "resaltado": "bid"},
                {"precio": "21450.75", "bid": 195, "ask": 29, "resaltado": "bid"}
            ]}, "explicacion": "La comparacion siempre es diagonal: el BID de un precio frente al ASK del tick inmediatamente superior."}, guion_footprint),
        build_fallback_slide("volume_profile", 6, "VOLUME PROFILE: MEMORIA DE LA SUBASTA",
            "Identificando zonas de aceptación (POC) y rechazo (LVN) en la historia del precio.",
            {"poc": "21448.50", "vah": "21451.25", "val": "21445.75", "niveles": [
                {"precio": "21452.50", "volumen": 24, "zona": "lvn"},
                {"precio": "21451.25", "volumen": 68, "zona": "vah"},
                {"precio": "21450.00", "volumen": 82, "zona": "va"},
                {"precio": "21448.50", "volumen": 100, "zona": "poc"},
                {"precio": "21447.25", "volumen": 79, "zona": "va"},
                {"precio": "21445.75", "volumen": 64, "zona": "val"},
                {"precio": "21444.50", "volumen": 21, "zona": "lvn"}
            ]}, guion_vp),
        build_fallback_slide("analysis-card", 7, "CLAVE OPERATIVA: CONTEXTO INTEGRAL",
            "Volume Profile (MAP) + Footprint (MICROSCOPE) + CVD (CONFIRMACIÓN).",
            {"titulo": "La Alineación de la Subasta", "points": [
                "El Volume Profile define las zonas estructurales (POC, VAH, VAL) donde los participantes de gran tamaño tienen posiciones.",
                "El Footprint confirma la *calidad* del movimiento: ¿es Absorción o Stacked Imbalance?",
                "El CVD confirma la *sostenibilidad* de la intención: ¿el flujo agresivo se mantiene acumulativo o diverge del precio?",
                "La entrada debe ocurrir en un nivel estructural (POC, VAH) con alineación de los tres elementos."
            ], "quote": "El precio no sigue a la acción, sigue a la liquidez y la convicción real que esta liquidez soporta."}, guion_analisis),
        build_fallback_slide("dom", 8, "DOM: LIQUIDEZ EN TIEMPO REAL",
            "Observar el Order Book para ver dónde se está acumulando la liquidez pasiva AHORA.",
            {"instrumento": "NQ Futures", "nota_accion": "El DOM muestra las órdenes límite pendientes en BID y ASK. Es la fuente de la liquidez pasiva que el Footprint consume.", "niveles": [
                {"precio": "21451.50", "bid_qty": 500, "ask_qty": 1200},
                {"precio": "21451.25", "bid_qty": 800, "ask_qty": 1500},
                {"precio": "21451.00", "bid_qty": 1200, "ask_qty": 900},
                {"precio": "21450.75", "bid_qty": 1500, "ask_qty": 600}
            ]}, guion_dom),
        build_fallback_slide("definition-card", 9, "GLOSARIO AVANZADO: CONCEPTOS CLAVE",
            "Definiciones precisas para operar con la mentalidad de la subasta.",
            {"definiciones": [
                {"termino": "Stacked Imbalance", "descripcion": "Secuencia de tres o más niveles consecutivos donde el volumen agresivo de un lado supera significativamente al otro (ej. Ask > 3x Bid). Indica convicción agresiva sostenida.", "ejemplo": "Un Stacked Imbalance alcista en el Footprint confirma la ruptura del VAH."},
                {"termino": "Absorption", "descripcion": "Gran volumen agresivo en un extremo (ej. máximos) sin avance de precio, porque la liquidez pasiva lo absorbe. Señal de agotamiento y posible giro.", "ejemplo": "Vimos absorción clara en el VAH: 300 contratos comprados y precio estancado."},
                {"termino": "POC", "descripcion": "Point of Control. Nivel de precio con el mayor volumen negociado en el periodo, zona de máxima aceptación y equilibrio.", "ejemplo": "El precio tiende a regresar al POC tras una expansión direccional."},
                {"termino": "CVD Divergence", "descripcion": "Cuando el precio hace un nuevo máximo, pero el CVD hace un máximo más bajo. Indica que la agresividad subyacente no es sostenible y hay agotamiento.", "ejemplo": "Precio sube, pero CVD diverge a la baja, señal de posible reversión."},
                {"termino": "Single Prints", "descripcion": "Niveles donde solo una dirección ejecutó volumen agresivo (solo Bid o solo Ask), indicando iniciativa sin oposición inmediata.", "ejemplo": "Consecutivos Single Prints en dirección de un Stacked Imbalance son confirmación potente."}
            ]}, guion_glosario),
        build_fallback_slide("key-points-card", 10, "ERRORES HABITUALES Y MATICES CRÍTICOS",
            "Evitando trampas: la diferencia entre correlación y causalidad en Order Flow.",
            {"kicker": "RIESGO OPERATIVO", "izquierda": {"etiqueta": "RIESGOS COMUNES", "titulo": "Lo que NO debes hacer", "items": [
                "Operar solo por Delta sin validar la naturaleza del volumen en Footprint.",
                "Entrar en rupturas sin confirmar volumen agresivo real en el nivel roto.",
                "Ignorar el contexto estructural del Volume Profile (POC, VAH, VAL).",
                "Persistir en una dirección tras señales claras de Absorción o CVD Divergence."
            ]}, "derecha": {"etiqueta": "PRÁCTICA AVANZADA", "titulo": "La metodología DSTRADE", "items": [
                "Validar Stacked Imbalance (3+ niveles, 3:1+) en Footprint antes de entrar.",
                "Esperar pullbacks a zonas de liquidez estructural (POC, VAH/VAL).",
                "Usar CVD para confirmar la sostenibilidad de la intención agresiva.",
                "Definir Stop Loss basado en estructura (LVN, zona de absorción), no en porcentaje."
            ]}}, guion_errores),
        build_fallback_slide("chart-card", 11, "EJEMPLO PRÁCTICO: ALINEACIÓN PERFECTA",
            "Trade exit en POC con confirmación de Stacked Imbalance y CVD.",
            {"svg": "Representación esquemática de un pullback al POC con Stacked Imbalance alcista en Footprint y CVD haciendo HH.", "titulo": "Entrada en POC con Confirmación", "descripcion": "El precio retrocede a un nivel de alto volumen (POC). En ese nivel, el Footprint muestra un Stacked Imbalance alcista, y el CVD confirma que la agresividad compradora es sostenida, alineando todos los elementos para una entrada de alta probabilidad.", "metrics": [{"label": "POC hit", "value": "Sí", "accent": True}, {"label": "Stacked Imbalance (3+)", "value": "Confirmado", "accent": True}, {"label": "CVD Alignment", "value": "HH/HL", "accent": True}, {"label": "Stop below LVN", "value": "Estructural", "accent": False}]},
            """Imaginemos un escenario ideal: el mercado está en tendencia alcista, pero retrocede a nuestro POC. En ese nivel clave, no vemos solo un rebote; vemos en el Footprint un Stacked Imbalance alcista claro, confirmando que la agresividad compradora está reingresando con convicción. Simultáneamente, el CVD está haciendo Higher Highs junto con el precio. Esta alineación de tres elementos —Mapa (VP), Microscopio (FP), Confirmación (CVD)— es la señal de alta probabilidad. Entramos en Long en el POC, definiendo el stop loss no arbitrariamente, sino estructuralmente, por debajo de un LVN reciente o del mínimo de la absorción previa. Este enfoque elimina la subjetividad. No estamos adivinando; estamos leyendo la evidencia de la subasta. Este es el nivel de precisión que ofrece el Order Flow, permitiendo que el riesgo esté definido por la estructura del mercado, no por la emoción del trader."""),
        build_fallback_slide("chart-card", 12, "EJEMPLO PRÁCTICO: TRAMPA DE ABSORCIÓN",
            "Fallo de ruptura: volumen agresivo sin avance de precio.",
            {"svg": "Representación esquemática de una ruptura de VAH que falla, mostrando Absorción en el Footprint y CVD aplanándose.", "titulo": "Fallo de Ruptura por Absorción", "descripcion": "El precio rompe el VAH con aparente momentum, pero el Footprint muestra Absorción masiva en los máximos. El CVD se aplana o diverge, indicando que la agresividad fue contenida por liquidez pasiva, llevando a una reversión fuerte al Value Area.", "metrics": [{"label": "VAH Break", "value": "Sí", "accent": True}, {"label": "Footprint Absorption", "value": "Masiva", "accent": True}, {"label": "CVD Flattening", "value": "Confirmado", "accent": True}, {"label": "Reversal to VA", "value": "Completo", "accent": False}]},
            """El ejemplo de la trampa es tan importante como el de la entrada. El precio rompe el VAH, generando euforia, pero al mirar el Footprint, vemos que esa vela de ruptura es, en realidad, una vela de Absorción: enormes compras agresivas en los máximos, pero el precio no avanza significativamente. El CVD no confirma la fuerza; se aplana. Esto es una señal de agotamiento. La liquidez pasiva está absorbiendo la agresividad, conteniendo el movimiento. El resultado es una reversión violenta de vuelta al Value Area. Esta lección es vital: nunca confíes en una ruptura solo por el precio. Siempre valida la *calidad* del movimiento con el Footprint. Si la agresividad no se traduce en avance de precio sostenido, es una trampa de liquidez diseñada para capturar a los traders reactivos. La absorción es el aviso de que la subasta se está deteniendo en ese nivel."""),
        build_fallback_slide("analysis-card", 13, "LA VISIÓN COMPLETA: MAPA, MICROSCOPIO, CONFIRMACIÓN",
            "Integrando Volume Profile, Footprint y CVD en un único marco de decisión.",
            {"titulo": "Marco de Decisión DSTRADE", "points": [
                "1. Volume Profile: Identifica el contexto estructural (POC, VAH/VAL). ¿Dónde está la liquidez pasiva clave?",
                "2. Footprint: Analiza la microestructura en el nivel clave. ¿Es Stacked Imbalance o Absorción?",
                "3. CVD: Confirma la sostenibilidad de la intención. ¿El flujo agresivo es acumulativo o divergente?",
                "4. DOM: Verifica la liquidez pasiva *actual* para definir riesgos precisos."
            ], "quote": "No es una herramienta, es un sistema de validación cruzada de la mecánica de la subasta."},
            """Para resumir la aplicación, necesitamos un sistema de validación cruzada. Primero, el Volume Profile nos da el mapa: dónde están los puntos de interés estructurales como el POC. Segundo, el Footprint es el microscopio: nos dice si el precio en ese POC está siendo impulsado por convicción (Stacked Imbalance) o frenado (Absorción). Tercero, el CVD es el termómetro de la intención: ¿es una fuerza real o un pico temporal? Finalmente, el DOM nos da la realidad en tiempo real de la liquidez pasiva disponible. Un trade solo es válido cuando estos cuatro elementos convergen. Si el precio está en el POC, pero el Footprint muestra absorción, no hay trade. Si hay Stacked Imbalance, pero el CVD diverge, tampoco hay trade. Este enfoque sistemático elimina la subjetividad y te permite operar con la certeza de que estás alineado con la mecánica real de la subasta, no con el ruido del mercado."""),
        build_fallback_slide("concept-card", 14, "SINGLE PRINTS: INICIATIVA SIN OPOSICIÓN",
            "Identificando niveles donde solo una dirección ejecutó volumen agresivo.",
            {"kicker": "CONFIRMACIÓN DE INICIATIVA", "conceptos": [
                {"icono": "➡️", "titulo": "Definición", "descripcion": "Niveles de precio donde solo hay volumen agresivo en el Bid (solo ventas) o solo en el Ask (solo compras), sin contraparte inmediata.", "tags": ["INICIATIVA", "SIN OPOSICIÓN"]},
                {"icono": "🔥", "titulo": "Importancia", "descripcion": "Muestran iniciativa pura sin fricción de liquidez pasiva en ese tick. Son confirmaciones potentes cuando ocurren consecutivamente en dirección de un Stacked Imbalance.", "tags": ["CONFIRMACIÓN", "FUERZA"]},
                {"icono": "💡", "titulo": "Aplicación", "descripcion": "Busca Single Prints consecutivos en la misma dirección del desequilibrio para aumentar la confianza en la tesis de entrada, validando la fuerza del Stacked Imbalance.", "tags": ["VALIDACIÓN", "FUERZA_AGRESIVA"]}
            ]},
            """Los Single Prints son una herramienta de confirmación de alta pureza. Representan niveles donde la agresividad fue total y no hubo oposición inmediata en el libro de órdenes. Si un nivel solo registra volumen en el Ask, significa que hubo compras agresivas sin que existiera una liquidez pasiva de venta inmediata para consumirlas. Esto indica una iniciativa muy fuerte. Cuando observamos una secuencia de Single Prints en la dirección de un Stacked Imbalance, la convicción de los participantes de gran tamaño se refuerza exponencialmente. No es un indicador de entrada por sí solo, sino un validador de la tesis. Nos ayuda a diferenciar un desequilibrio frágil de uno sostenido por una fuerza agresiva ininterrumpida. Esta capa de análisis, sumada a los otros tres elementos, nos lleva de una simple observación a una lectura mecánica y robusta de la subasta."""),
        build_fallback_slide("key-points-card", 15, "RESUMEN DEL MARCO DE DECISIÓN",
            "Checklist final antes de ejecutar cualquier operación.",
            {"kicker": "CHECKLIST OPERATIVO", "izquierda": {"etiqueta": "PREGUNTA ESTRUCTURAL", "titulo": "¿Dónde está la liquidez pasiva clave?", "items": [
                "¿El precio está en POC, VAH o VAL?",
                "¿Hay un LVN o HVN relevante cerca?",
                "¿El DOM muestra profundidad en la zona de interés?"
            ]}, "derecha": {"etiqueta": "PREGUNTA DE FLUJO", "titulo": "¿Cuál es la calidad del movimiento?", "items": [
                "¿Footprint muestra Stacked Imbalance (3+ niveles, 3:1+)?",
                "¿O muestra Absorción (volumen alto sin avance de precio)?",
                "¿CVD confirma la sostenibilidad de la intención agresiva?"
            ]}},
            """Antes de presionar el botón de entrada, hazte estas preguntas de manera secuencial. Primero, el mapa: ¿estamos en un nivel estructural importante definido por el Volume Profile? Si no, el contexto es débil. Segundo, el microscopio: ¿el Footprint confirma una convicción sostenida (Stacked Imbalance) o es un rechazo (Absorción)? Tercero, la confirmación: ¿el CVD soporta esa convicción? Si respondes afirmativamente a todos los puntos, tienes una tesis mecánica sólida. Si hay inconsistencias, el trade no se ejecuta. Este proceso de validación cruzada es lo que transforma la especulación en análisis mecánico. No buscamos el movimiento perfecto, sino la alineación de la mecánica de la subasta. Esta disciplina es lo que separa la operación emocional de la operación basada en evidencia de mercado."""),
        build_fallback_slide("analysis-card", 16, "LA MENTALIDAD DEL OPERADOR DE ORDER FLOW",
            "De la predicción a la lectura de la realidad del mercado.",
            {"titulo": "El Mercado es una Subasta, no un Oráculo", "points": [
                "No se trata de predecir el futuro, sino de leer la intención actual de los participantes de gran tamaño.",
                "El mercado recompensa la ejecución basada en la mecánica de la subasta, no en opiniones o pronósticos.",
                "El riesgo se define por la estructura (LVN, POC, Absorción), no por porcentajes arbitrarios.",
                "La comprensión profunda de la interacción agresivo-pasivo es tu ventaja competitiva."
            ], "quote": "El Order Flow es la ventana a la intención real; es la mecánica, no la magia."},
            """Es crucial cambiar la mentalidad: el mercado no es un oráculo que podemos predecir con certeza, es una subasta dinámica donde la liquidez pasiva y la agresividad compiten. Tu ventaja no es saber qué pasará, sino saber *por qué* está pasando ahora. El Order Flow te da esa respuesta mecánica. El riesgo debe estar anclado a la estructura del mercado —por ejemplo, por debajo de un LVN o en el lado opuesto de un POC—, no a un porcentaje de riesgo inventado. Esta disciplina te protege de la sobreconfianza. La comprensión de que el precio busca liquidez es el principio rector. Los participantes de gran tamaño necesitan contrapartida, y esa contrapartida está en los bloques pasivos. Operar bajo esta premisa te permite ser paciente, esperar la alineación perfecta de Mapa, Microscopio y Confirmación, y ejecutar con la máxima convicción técnica."""),
        build_fallback_slide("concept-card", 17, "RESUMEN DE LA MECÁNICA DE LA SUBASTA",
            "El ciclo completo: Liquidez -> Agresividad -> Consumo -> Desplazamiento.",
            {"kicker": "CICLO DE MERCADO", "conceptos": [
                {"icono": "💧", "titulo": "Liquidez Pasiva (DOM)", "descripcion": "Provee la contraparte en BID/ASK, creando puntos de interés estructurales.", "tags": ["LIQUIDEZ", "ESTRUCTURA"]},
                {"icono": "⚡", "titulo": "Agresividad (Market Orders)", "descripcion": "Consume la liquidez pasiva, siendo el motor del movimiento tick a tick.", "tags": ["CONSUMO", "IMPULSO"]},
                {"icono": "🔍", "titulo": "Footprint (Microscopio)", "descripcion": "Muestra el consumo en cada nivel, identificando Absorción o Stacked Imbalance.", "tags": ["ANÁLISIS", "INTENCIÓN"]},
                {"icono": "🗺️", "titulo": "Volume Profile (Mapa)", "descripcion": "Define el contexto estructural (POC, VAH/VAL) donde la liquidez pasiva es más significativa.", "tags": ["CONTEXTO", "ESTRUCTURA"]}
            ]},
            """Para finalizar la parte técnica, visualicemos el ciclo completo. Todo comienza con la Liquidez Pasiva en el DOM, creando los puntos de interés. Luego, entra la Agresividad, consumiendo esa liquidez. El Footprint nos registra ese consumo en detalle, permitiéndonos distinguir si fue una absorción o un desequilibrio sostenido. Finalmente, el Volume Profile nos da el mapa de dónde está la liquidez más importante históricamente. Estos cuatro elementos no son independientes; son secuenciales y dependientes. El POC (VP) te dice dónde buscar; el Footprint te dice qué buscar; el CVD te dice si es real; y el DOM te da la confirmación en tiempo real. Entender este ciclo completo es entender la mecánica de la subasta. No estás adivinando; estás leyendo el registro de transacciones de los participantes de gran tamaño. Esta comprensión te otorga una ventaja mecánica sobre cualquier indicador basado en el precio pasado."""),
        build_fallback_slide("key-points-card", 18, "REGLAS DE OPERACIÓN DSTRADE",
            "Síntesis práctica para la ejecución disciplinada.",
            {"kicker": "DISCIPLINA", "izquierda": {"etiqueta": "NUNCA", "titulo": "Evitar Trampas", "items": [
                "Operar solo por el color de la vela (verde/rojo).",
                "Entrar en rupturas sin Footprint confirmation.",
                "Ignorar el contexto del POC/VAH/VAL.",
                "Definir stop loss basado en porcentajes arbitrarios."
            ]}, "derecha": {"etiqueta": "SIEMPRE", "titulo": "Validar Mecánica", "items": [
                "Validar Stacked Imbalance (3+ niveles, 3:1+) en Footprint.",
                "Esperar pullback a zona de liquidez estructural (POC, VAH/VAL).",
                "Usar CVD para confirmar la sostenibilidad de la intención.",
                "Definir stop loss en estructura (LVN, zona de absorción)."
            ]}},
            """La disciplina es el puente entre el conocimiento técnico y la rentabilidad. Hay reglas claras que definen la operativa basada en Order Flow. Nunca operes solo por el color de la vela; eso es reactivo y erróneo. Siempre valida cualquier ruptura con el Footprint; sin desequilibrio real, es ruido. Nunca ignores el contexto del Volume Profile; el POC es tu ancla estructural. Y nunca definas tu riesgo por un porcentaje; defínelo por la estructura de la subasta, por ejemplo, detrás de un LVN o en la zona de absorción. La regla de oro es: espera el pullback a una zona de liquidez estructural, y solo entra si el Footprint y el CVD confirman una convicción agresiva sostenida. Esta metodología te protege de las trampas de liquidez y te enfoca en la mecánica real, no en la emoción del mercado. Esta es la diferencia entre operar y gestionar una subasta."""),
        build_fallback_slide("diagram-card", 19, "FLUJO DE ANÁLISIS INTEGRADO",
            "De la macroestructura (VP) al microdetalle (FP) y confirmación (CVD).",
            {"svg": "Diagrama de flujo: VP -> Identificar POC/VAH -> Precio toca POC -> FP analiza (SI vs Abs) -> CVD confirma (Align vs Div) -> Entrada con Stop Estructural.", "leyenda": [
                {"color": "#E06E47", "label": "VP: Mapa de liquidez pasiva histórica"},
                {"color": "#4A8FE7", "label": "FP: Microscopio de la interacción agresivo-pasivo actual"},
                {"color": "#6BCB77", "label": "CVD: Termómetro de la sostenibilidad de la intención"},
                {"color": "#FFD93D", "label": "DOM: Verificación de liquidez pasiva en tiempo real"}
            ], "caption": "La convergencia de estos cuatro elementos define una tesis de alta probabilidad en la mecánica de la subasta."},
            """Visualicemos el proceso completo como un flujo de decisión. Comenzamos con el Volume Profile para mapear las zonas de liquidez pasiva clave, como el POC. Esperamos a que el precio llegue a esa zona. En ese punto, cambiamos al Footprint para ver la microestructura: ¿hay un Stacked Imbalance o es Absorción? Si es un desequilibrio, verificamos el CVD para asegurar que la agresividad es sostenible y no un pico temporal. Finalmente, el DOM nos da la confirmación en tiempo real de la liquidez disponible. Este flujo no es lineal, es de validación cruzada. Cada herramienta refina la tesis de la anterior. No se trata de usar todas las herramientas, sino de saber *cuándo* usar cada una y *qué* pregunta responder. Esta integración es lo que transforma la observación en una ventaja mecánica y sistemática en el trading de Order Flow."""),
        build_fallback_slide("cierre", 20, "TRES REGLAS PARA TU OPERATIVA DIARIA",
            "Síntesis práctica: Liquidez atrae, Desequilibrio confirma, Absorción anuncia giro.",
            {"puntos": [
                {"numero": "01", "titulo": "LA LIQUIDEZ ATRAE AL PRECIO", "detalle": "Los bloques pasivos en el DOM y VP son imanes; el precio busca donde hay contraparte disponible para ejecutar grandes órdenes."},
                {"numero": "02", "titulo": "EL DESEQUILIBRIO CONFIRMA LA INTENCION", "detalle": "Una ruptura sin volumen agresivo real en el Footprint es una trampa de liquidez y no una subasta válida."},
                {"numero": "03", "titulo": "LA ABSORCIÓN ANUNCIA EL GIRO", "detalle": "Alto volumen agresivo sin avance de precio indica que la liquidez pasiva está frenando el movimiento y señalando agotamiento."}
            ], "llamada": "Guarda este esquema, aplícalo en tu próxima sesión y observa la diferencia en la claridad de tu toma de decisiones. DSTRADE."}, guion_cierre)
    ]
    
    return {"titulo": titulo_principal, "marca": "DSTRADE", "diapositivas": slides}


# ========================================================================
# MAIN
# ========================================================================

def main():
    check_auth()

    parser = argparse.ArgumentParser(description="Generar episodio para YouTube en DSTRADE (Dos Fases)")
    parser.add_argument("--tema", type=str, required=True, help="Idea o título del episodio")
    parser.add_argument("--archivo", type=str, help="Ruta opcional a .md o .txt con investigación/transcripción")
    parser.add_argument("--nombre", type=str, help="Nombre de la carpeta independiente para el episodio")
    parser.add_argument("--force", action="store_true", help="Forzar sobrescritura si la carpeta ya existe")
    parser.add_argument("--fallback", action="store_true", help="Usar generador local de respaldo (sin API)")
    parser.add_argument("--bloques", action="store_true", help="Usar Guionista por bloques (Fase 1 segmentada)")
    parser.add_argument("--solo-guionista", action="store_true", help="Detener tras Guionista y guardar guion_educativo (para pruebas)")

    args = parser.parse_args()

    if args.nombre:
        target_dir = os.path.join(EPISODIOS_DIR, args.nombre)
        if os.path.exists(target_dir) and not args.force:
            print(f"Error: La carpeta '{target_dir}' ya existe. Deteniendo para evitar sobrescribir.")
            sys.exit(1)
        os.makedirs(target_dir, exist_ok=True)
        output_js = os.path.join(target_dir, "episodio_actual.js")
    else:
        output_js = EPISODIO_ACTUAL_PATH

    if not os.path.exists(EPISODIO_ACTUAL_PATH):
        print(f"Error: No existe el archivo base {EPISODIO_ACTUAL_PATH} para usar como referencia.")
        sys.exit(1)

    with open(EPISODIO_ACTUAL_PATH, "r", encoding="utf-8") as f:
        reference_js = f.read()

    extra_context = ""
    research = {}
    if args.archivo:
        if os.path.exists(args.archivo):
            with open(args.archivo, "r", encoding="utf-8") as f:
                content = f.read()
                extra_context = f"\n\nINVESTIGACIÓN Y TRANSCRIPCIÓN DISPONIBLE ({args.archivo}):\n" + content
                research = parse_research(content)
        else:
            print(f"Advertencia: El archivo de investigación {args.archivo} no existe. Se ignorará.")

    if args.fallback:
        print("Modo fallback activado: generando episodio localmente sin API...")
        parsed_json = generate_fallback_episode(args.tema, extra_context)
        print("Episodio generado localmente (fallback).")
        errors, warnings, word_count = validate_episode(parsed_json)
        if errors:
            print(f"Validación fallida en modo fallback ({len(errors)} errores):")
            for err in errors:
                print(f"  - {err}")
            sys.exit(1)
        if warnings:
            for w in warnings:
                print(f"  Advertencia: {w}")
    else:
        models = get_available_models()
        if not models:
            print("No se encontraron modelos disponibles en la API Local LLM.")
            sys.exit(1)

        print(f"Modelos detectados: {models}")

        selected_models = []
        first_choice = select_model(models)
        selected_models.append(first_choice)
        for m in models:
            if m not in selected_models:
                selected_models.append(m)

        parsed_json = None
        last_guion = None

        # Configuración de reintentos
        MAX_MODEL_ATTEMPTS = 3  # Máximo modelos a probar
        MAX_DIRECTOR_RETRIES_PER_MODEL = 2  # Reintentos del Director por modelo (además de los internos de call_director)
        MAX_FINAL_VALIDATION_RETRIES = 2  # Reintentos de validación final con feedback al Director

        for model_idx, model in enumerate(selected_models[:MAX_MODEL_ATTEMPTS]):
            print(f"\n=== Probando modelo: {model} ({model_idx+1}/{min(MAX_MODEL_ATTEMPTS, len(selected_models))}) ===")
            
            # FASE 1: GUIONISTA (monolítico o por bloques)
            if args.bloques:
                print("  [Guionista] Modo por bloques activado")
                try:
                    guion_result = generate_screenwriter_by_blocks(model, args.tema, research, extra_context)
                except Exception as e:
                    print(f"  [Guionista-Bloques] Error: {e}")
                    print(f"  [Guionista-Bloques] Falló con modelo {model}, probando siguiente modelo...")
                    continue
                
                if not guion_result:
                    print(f"  [Guionista-Bloques] Falló con modelo {model}, probando siguiente modelo...")
                    continue
                
                guion_educativo = guion_result["guion_educativo"]
                print(f"  [Guionista] Título: {guion_educativo['titulo']}")
                print(f"  [Guionista] Segmentos: {len(guion_educativo['segmentos_pedagogicos'])}")
                print(f"  [Guionista] Tiene transcripción: {guion_educativo['tiene_transcripcion_fuente']}")
                last_guion = guion_educativo
            else:
                # FASE 1: GUIONISTA monolítico (original)
                screenwriter_prompt = build_screenwriter_prompt(args.tema, research, extra_context)
                guion_result = call_screenwriter(model, screenwriter_prompt)
                
                if not guion_result:
                    print(f"  [Guionista] Falló con modelo {model} tras reintentos internos, probando siguiente modelo...")
                    continue
                
                guion_educativo = guion_result["guion_educativo"]
                print(f"  [Guionista] Título: {guion_educativo['titulo']}")
                print(f"  [Guionista] Segmentos: {len(guion_educativo['segmentos_pedagogicos'])}")
                print(f"  [Guionista] Tiene transcripción: {guion_educativo['tiene_transcripcion_fuente']}")
                last_guion = guion_educativo

            # OPCIÓN: Solo Guionista (para pruebas)
            if args.solo_guionista:
                print("\n=== MODO SOLO GUIONISTA: Guardando guion_educativo intermedio ===")
                if args.nombre:
                    guion_path = os.path.join(target_dir, "guion_educativo.json")
                    with open(guion_path, "w", encoding="utf-8") as f:
                        json.dump({"guion_educativo": guion_educativo}, f, indent=2, ensure_ascii=False)
                    print(f"Guion educativo guardado en: {guion_path}")
                    
                    # Estadísticas
                    total_words = sum(len(seg.get("guion_teleprompter", "").split()) for seg in guion_educativo["segmentos_pedagogicos"])
                    print(f"Total segmentos: {len(guion_educativo['segmentos_pedagogicos'])}")
                    print(f"Total palabras teleprompter (segmentos centrales): {total_words}")
                    for i, seg in enumerate(guion_educativo["segmentos_pedagogicos"]):
                        words = len(seg.get("guion_teleprompter", "").split())
                        status = "OK" if words >= 140 else "CORTO"
                        print(f"  Segmento {seg['orden']}: {seg['concepto_central']} - {words} palabras [{status}]")
                sys.exit(0)

            # FASE 2: DIRECTOR VISUAL - con reintentos a nivel de modelo
            director_prompt = build_director_prompt(guion_educativo, research)
            director_result = None
            
            for director_attempt in range(MAX_DIRECTOR_RETRIES_PER_MODEL + 1):  # +1 para el intento inicial
                if director_attempt > 0:
                    print(f"  [Director] Reintento {director_attempt}/{MAX_DIRECTOR_RETRIES_PER_MODEL} con modelo {model}...")
                
                director_result = call_director(model, director_prompt, guion_educativo)
                
                if director_result:
                    break  # Director éxito, salir del bucle de reintentos
                
                if director_attempt < MAX_DIRECTOR_RETRIES_PER_MODEL:
                    # El call_director ya añade feedback al prompt, pero añadimos más contexto
                    director_prompt += f"\n\n--- FEEDBACK ADICIONAL ---\nEl intento anterior falló. Asegúrate de: (1) NO incluir guion_teleprompter en la respuesta, (2) usar SOLO tipos de componente del catálogo, (3) incluir _justificacion_visual en cada slide, (4) portada primera y cierre última."
            
            if not director_result:
                print(f"  [Director] Falló con modelo {model} tras {MAX_DIRECTOR_RETRIES_PER_MODEL+1} intentos, probando siguiente modelo...")
                continue

            direccion_visual = director_result["direccion_visual"]
            print(f"  [Director] Diapositivas: {direccion_visual['total_diapositivas']}")

            # CONSTRUIR EPISODIO FINAL Y VALIDAR - con reintentos de validación
            validation_success = False
            validation_prompt = director_prompt  # Copia base para feedback
            
            for validation_attempt in range(MAX_FINAL_VALIDATION_RETRIES + 1):
                if validation_attempt > 0:
                    print(f"  [Validación] Reintento {validation_attempt}/{MAX_FINAL_VALIDATION_RETRIES} tras errores de validación final...")
                
                try:
                    parsed_json = build_final_episode(guion_educativo, direccion_visual)
                except Exception as e:
                    print(f"  [Fusión] Error construyendo episodio final: {e}")
                    errors = [f"Error en fusión: {e}"]
                    warnings = []
                    word_count = 0
                else:
                    # VALIDAR
                    errors, warnings, word_count = validate_episode(parsed_json)
                
                if not errors:
                    validation_success = True
                    if warnings:
                        for w in warnings:
                            print(f"  Advertencia: {w}")
                    print(f"  [OK] Episodio generado y validado correctamente ({word_count} palabras, {len(parsed_json['diapositivas'])} slides)")
                    break
                
                # Hay errores de validación - mostrar y preparar feedback para Director
                print(f"  Validación final fallida ({len(errors)} errores):")
                for err in errors:
                    print(f"  - {err}")
                if warnings:
                    for w in warnings:
                        print(f"  Advertencia: {w}")
                
                if validation_attempt < MAX_FINAL_VALIDATION_RETRIES:
                    # Construir feedback específico para el Director
                    feedback_parts = []
                    for err in errors:
                        if "palabras" in err.lower() or "word" in err.lower():
                            feedback_parts.append(f"EXTENSIÓN: {err} - Desarrolla más el contenido visual o ajusta animaciones.")
                        elif "diapositiva" in err.lower() or "slide" in err.lower():
                            feedback_parts.append(f"ESTRUCTURA: {err} - Ajusta número y orden de diapositivas.")
                        elif "tipo_componente" in err.lower() or "tipo" in err.lower():
                            feedback_parts.append(f"COMPONENTE: {err} - Usa solo tipos válidos del catálogo.")
                        elif "institucional" in err.lower():
                            feedback_parts.append(f"CONTENIDO PROHIBIDO: {err} - Revisa datos_componente y justificaciones.")
                        elif "marketing" in err.lower() or "cta" in err.lower():
                            feedback_parts.append(f"CIERRE: {err} - Elimina CTAs de marketing del cierre.")
                        else:
                            feedback_parts.append(f"VALIDACIÓN: {err}")
                    
                    validation_prompt += f"\n\n--- FEEDBACK DE VALIDACIÓN FINAL ---\nLos siguientes errores deben corregirse en la dirección visual:\n" + "\n".join(f"- {fp}" for fp in feedback_parts) + "\nGenera JSON corregido manteniendo la misma estructura."
                    
                    # Reintentar Director con feedback de validación
                    director_result = call_director(model, validation_prompt, guion_educativo)
                    if not director_result:
                        print(f"  [Director] Falló al corregir con feedback, probando siguiente modelo...")
                        break  # Salir al siguiente modelo
                    direccion_visual = director_result["direccion_visual"]
                    print(f"  [Director] Diapositivas corregidas: {direccion_visual['total_diapositivas']}")
                else:
                    print(f"  Agotados reintentos de validación final para modelo {model}")
            
            if validation_success:
                break  # Éxito total, salir del bucle de modelos
            else:
                print(f"  Modelo {model} no produjo episodio válido tras todos los reintentos")
                parsed_json = None  # Asegurar que no quede episodio inválido

        if not parsed_json:
            print("Advertencia: Todos los modelos fallaron o API no disponible. Generando episodio de respaldo local...")
            parsed_json = generate_fallback_episode(args.tema, extra_context)
            print("Episodio de respaldo generado localmente.")
            errors, warnings, word_count = validate_episode(parsed_json)
            if errors:
                print(f"Validación fallida en modo fallback ({len(errors)} errores):")
                for err in errors:
                    print(f"  - {err}")
                sys.exit(1)
            if warnings:
                for w in warnings:
                    print(f"  Advertencia: {w}")

    if not args.nombre:
        if not os.path.exists(HISTORIAL_DIR):
            os.makedirs(HISTORIAL_DIR)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"episodio_{timestamp}.js"
        backup_path = os.path.join(HISTORIAL_DIR, backup_filename)
        shutil.copyfile(EPISODIO_ACTUAL_PATH, backup_path)
        print(f"Copia de seguridad guardada en: {backup_path}")

    if args.nombre:
        os.makedirs(target_dir, exist_ok=True)
        shutil.copy2(os.path.join(PLANTILLA_DIR, "presentacion_yt.html"), target_dir)
        shutil.copy2(os.path.join(PLANTILLA_DIR, "teleprompter_yt.html"), target_dir)
        print(f"Carpeta de episodio creada y plantillas copiadas en: {target_dir}")

    new_content = f"window.EPISODIO_EXTERNO = {json.dumps(parsed_json, indent=2, ensure_ascii=False)};\n"
    with open(output_js, "w", encoding="utf-8") as f:
        f.write(new_content)

    print(f"Nuevo episodio guardado en: {output_js}")
    print(f"Total palabras teleprompter: {count_teleprompter_words(parsed_json)}")
    print(f"Total diapositivas: {len(parsed_json.get('diapositivas', []))}")


if __name__ == "__main__":
    main()