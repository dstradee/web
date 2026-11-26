#!/usr/bin/env python3
"""
Analizador visual de gráficos de trading para DSTRADE usando Gemini Flash.
Lee imágenes .webp y genera una lectura técnica objetiva de Order Flow.
Uso: python vision_chart.py <imagen1.webp> [imagen2.webp ...]
"""

import os
import sys
import argparse
import base64
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

try:
    import google.generativeai as genai
except ImportError:
    print("[ERR] Falta google-generativeai. Instala con: pip install google-generativeai python-dotenv")
    sys.exit(1)


# Configuración del modelo
MODEL_NAME = "gemini-2.5-flash"
MAX_IMAGES = 10  # Límite por request

# Prompt técnico para análisis de Order Flow
VISION_PROMPT = """Eres un analista técnico especializado en Order Flow y lectura de gráficos de trading (futuros: NQ, ES, MNQ, MES).

Analiza la(s) imagen(es) proporcionada(s) y genera una **lectura técnica objetiva** de lo que se ve en el gráfico. NO inventes, NO interpretes más allá de lo visible, NO des consejos.

Devuelve SOLO lo siguiente, en formato Markdown limpio:

## Lectura Visual del Gráfico

### Tipo de Gráfico
- [Velás / Footprint / Perfil de Volumen / TPO / Delta / Order Flow / Otro: especificar]

### Niveles Clave Marcados (si son visibles)
- **VAH:** [precio o "no visible"]
- **VAL:** [precio o "no visible"]
- **POC:** [precio o "no visible"]
- **VWAP:** [precio o "no visible"]
- **IB High / IB Low:** [precios o "no visible"]
- **Otros niveles:** [listar si hay]

### Punto de Entrada / Salida (si están marcados en el gráfico)
- **Entrada:** [precio, tipo LONG/SHORT, vela/barra exacta si se ve]
- **Salida / Stop:** [precio, tipo SL/TP, vela/barra exacta si se ve]
- **Si NO hay marcas visibles:** "No hay marcas de entrada/salida visibles en la imagen"

### Desequilibrios / Absorción en Delta (Order Flow)
- **Desequilibrio (Imbalance):** [describir si se ve delta agresivo unilateral, precio donde ocurre, dirección]
- **Absorción:** [describir si se ve delta alto con poco movimiento de precio, nivel, dirección posterior]
- **Delta Acumulado:** [tendencia visible si se ve: creciente/decreciente/neutro]
- **Si NO se ve Order Flow / Delta:** "No se visualiza Order Flow / Delta en esta imagen"

### Dirección Posterior del Precio (lo que ocurre DESPUÉS del punto marcado)
- [Describir objetivamente: subió X ticks/puntos, bajó Y ticks/puntos, lateralizó, volvió al nivel, etc. Basado SOLO en lo que se ve en la imagen]

### Observaciones Adicionales (opcional)
- [Cualquier detalle técnico relevante visible: tipo de vela (Heikin Ashi, Renko, etc.), timeframe si se ve, indicadores superpuestos, etc.]

---
**Regla estricta:** Si algo no se ve en la imagen, escribe "no visible" o "no se aprecia". No supongas, no completes, no infieras."""


def encode_image(image_path: Path) -> str:
    """Codifica imagen a base64 para Gemini."""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def analyze_images(image_paths: list[Path], api_key: str) -> str:
    """Envía imágenes a Gemini y retorna el análisis."""
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(MODEL_NAME)
    
    # Preparar contenido: prompt + imágenes
    content = [VISION_PROMPT]
    
    for img_path in image_paths:
        if not img_path.exists():
            print(f"[WARN] Archivo no encontrado: {img_path}", file=sys.stderr)
            continue
        
        # Verificar que sea .webp o imagen válida
        if img_path.suffix.lower() not in ('.webp', '.png', '.jpg', '.jpeg'):
            print(f"[WARN] Formato no soportado (se omite): {img_path}", file=sys.stderr)
            continue
        
        image_data = encode_image(img_path)
        content.append({
            "mime_type": f"image/{'webp' if img_path.suffix.lower() == '.webp' else 'png' if img_path.suffix.lower() == '.png' else 'jpeg'}",
            "data": image_data
        })
    
    if len(content) == 1:
        return "## Lectura Visual del Gráfico\n\n**Error:** No se proporcionaron imágenes válidas para analizar."
    
    try:
        response = model.generate_content(content)
        return response.text
    except Exception as e:
        return f"## Lectura Visual del Gráfico\n\n**Error en API Gemini:** {str(e)}"


def main():
    parser = argparse.ArgumentParser(
        description="Analiza capturas de gráficos de trading con Gemini Flash (Order Flow)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python vision_chart.py 99_ASSETS/real/2026-11-25_1703_01.webp
  python vision_chart.py 99_ASSETS/backtest/*.webp
  python vision_chart.py img1.webp img2.webp img3.webp --output analisis.md
        """
    )
    parser.add_argument('images', nargs='+', help='Rutas de imágenes .webp a analizar (máx. 10)')
    parser.add_argument('--output', '-o', help='Archivo de salida Markdown (opcional, por defecto stdout)')
    parser.add_argument('--model', default=MODEL_NAME, help=f'Modelo Gemini (default: {MODEL_NAME})')
    
    args = parser.parse_args()
    
    # Validar número de imágenes
    if len(args.images) > MAX_IMAGES:
        print(f"[ERR] Máximo {MAX_IMAGES} imágenes por request. Se recibieron {len(args.images)}.", file=sys.stderr)
        sys.exit(1)
    
    # Resolver rutas
    image_paths = [Path(p).resolve() for p in args.images]
    
    # Obtener API key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("[ERR] GEMINI_API_KEY no encontrada. Configúrala en .env o variable de entorno.", file=sys.stderr)
        sys.exit(1)
    
    # Ejecutar análisis
    print(f"[INFO] Analizando {len(image_paths)} imagen(es) con {args.model}...", file=sys.stderr)
    result = analyze_images(image_paths, api_key)
    
    # Salida
    if args.output:
        output_path = Path(args.output)
        output_path.write_text(result, encoding='utf-8')
        print(f"[OK] Análisis guardado en: {output_path}", file=sys.stderr)
    else:
        print(result)


if __name__ == '__main__':
    main()