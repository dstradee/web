import os
import sys
import re
import asyncio
from datetime import datetime
from pathlib import Path

# Configuración de estética DSTRADE
BG_COLOR = "#151B26"
CARD_BG = "#1E2636"
TEXT_COLOR = "#FFFFFF"
ACCENT_COLOR = "#E06E47"
SECONDARY_TEXT = "#A0AAB8"

def detect_latest_date():
    """Detecta la fecha más reciente en _raw_json o 99_ASSETS."""
    dates = []
    # Buscar en _raw_json
    raw_path = Path("_raw_json")
    if raw_path.exists():
        for f in raw_path.glob("*_contexto-semanal.txt"):
            match = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
            if match:
                dates.append(match.group(1))
    
    # Buscar en 99_ASSETS
    assets_path = Path("99_ASSETS")
    if assets_path.exists():
        for f in assets_path.glob("*_calendario-semanal.png"):
            match = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
            if match:
                dates.append(match.group(1))
                
    if not dates:
        return datetime.now().strftime("%Y-%m-%d")
    
    return sorted(dates, reverse=True)[0]

def clean_text(text):
    """Limpia el texto según las reglas de DSTRADE."""
    # Eliminar "institucional" e "institucionales"
    text = re.sub(r"institucionales?", "", text, flags=re.IGNORECASE)
    # Limpiar espacios extra
    text = re.sub(r"\s+", " ", text).strip()
    return text

def get_contexto(date_str):
    # Implementación existente...

def get_calendar(date_str):
    # Buscar en el histórico de calendario
    calendar_file = Path("06_ANALISIS_MACRO/01_CALENDARIO_ECONOMICO.md")
    if calendar_file.exists():
        with open(calendar_file, "r", encoding="utf-8") as f:
            content = f.read()
            pattern = rf"## Calendario — {date_str}.*?(?=## |\Z)"
            match = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
            if match:
                return match.group(0)
    return "No se encontró el calendario para esta semana."

def get_earnings(date_str):
    # Buscar en el histórico de earnings
    earnings_file = Path("06_ANALISIS_MACRO/02_EARNINGS.md")
    if earnings_file.exists():
        with open(earnings_file, "r", encoding="utf-8") as f:
            content = f.read()
            pattern = rf"## Earnings — {date_str}.*?(?=## |\Z)"
            match = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
            if match:
                return match.group(0)
    return "No se encontraron earnings para esta semana."

def get_cot(date_str):
    # Buscar en el histórico de COT
    cot_file = Path("06_ANALISIS_MACRO/04_COT.md")
    if cot_file.exists():
        with open(cot_file, "r", encoding="utf-8") as f:
            content = f.read()
            pattern = rf"## COT — {date_str}.*?(?=## |\Z)"
            match = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
            if match:
                return match.group(0)
    return "No se encontró el informe COT para esta semana."
    """Obtiene el contexto semanal desde _raw_json o del histórico .md."""
    raw_file = Path(f"_raw_json/{date_str}_contexto-semanal.txt")
    if raw_file.exists():
        with open(raw_file, "r", encoding="utf-8") as f:
            return f.read()
    
    # Si no está en raw, buscar en el histórico
    historico_file = Path("06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md")
    if historico_file.exists():
        with open(historico_file, "r", encoding="utf-8") as f:
            content = f.read()
            # Intentar extraer la sección de la fecha
            pattern = rf"## Semana del {date_str}.*?(?=## Semana del|\Z)"
            match = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
            if match:
                return match.group(0)
    
    return "No se encontró el contexto para esta semana."

async def generate_pdf(date_str):
    # Verificar que las 4 secciones tengan contenido para la semana
    required_sections = {
        "CONTEXTO": get_contexto(date_str),
        "CALENDARIO": get_calendar(date_str),
        "EARNINGS": get_earnings(date_str),
        "COT": get_cot(date_str)
    }

    missing = [sec for sec, content in required_sections.items() if not content.strip()]
    if missing:
        print(f"Faltan secciones para la semana {date_str}: {', '.join(missing)}")
        return

    # Continuar con la generación si todas las secciones están presentes
    contexto_cleaned = clean_text(required_sections["CONTEXTO"])
    from playwright.async_api import async_playwright

    
    contexto_cleaned = clean_text(required_sections["CONTEXTO"])
    
    # Rutas de imágenes
    img_calendario = Path(f"99_ASSETS/{date_str}_calendario-semanal.png")
    img_earnings = Path(f"99_ASSETS/{date_str}_earnings-semanales.png")
    
    # Maquetación HTML
    html_content = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800&display=swap');
            body {{
                font-family: 'Montserrat', sans-serif;
                background-color: {BG_COLOR};
                color: {TEXT_COLOR};
                margin: 0;
                padding: 40px;
                line-height: 1.6;
            }}
            header {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                border-bottom: 2px solid {ACCENT_COLOR};
                padding-bottom: 10px;
                margin-bottom: 30px;
            }}
            header h1 {{
                margin: 0;
                font-weight: 800;
                font-size: 24px;
                letter-spacing: -0.02em;
            }}
            header .week {{
                font-weight: 600;
                color: {ACCENT_COLOR};
            }}
            .card {{
                background-color: {CARD_BG};
                padding: 25px;
                border-radius: 8px;
                margin-bottom: 30px;
            }}
            h2 {{
                color: {ACCENT_COLOR};
                font-size: 18px;
                margin-top: 0;
                border-left: 4px solid {ACCENT_COLOR};
                padding-left: 15px;
                margin-bottom: 20px;
            }}
            .section-content {{
                white-space: pre-wrap;
                font-size: 14px;
                margin-bottom: 30px;
            }}
            .footer {{
                text-align: center;
                font-size: 10px;
                color: {SECONDARY_TEXT};
                margin-top: 50px;
            }}
        </style>
    </head>
    <body>
        <header>
            <h1>DSTRADE · ANÁLISIS SEMANAL</h1>
            <div class="week">Semana {date_str}</div>
        </header>

        <div class="card">
            <h2>CONTEXTO DE MERCADO</h2>
            <div class="section-content">{contexto_cleaned}</div>
            <h2>CALENDARIO ECONÓMICO</h2>
            <div class="section-content">{clean_text(required_sections["CALENDARIO"])}</div>
            <h2>EARNINGS DE LA SEMANA</h2>
            <div class="section-content">{clean_text(required_sections["EARNINGS"])}</div>
            <h2>COT (COMMITMENTS OF TRADERS)</h2>
            <div class="section-content">{clean_text(required_sections["COT"])}</div>
        </div>

        <div class="footer">
            Generado automáticamente por DSTRADE Engine — {datetime.now().strftime("%Y-%m-%d %H:%M")}
        </div>
    </body>
    </html>
"""
    
    if img_calendario.exists():
        html_content += f"""
        <div class="visual-section">
            <h2>CALENDARIO ECONÓMICO</h2>
            <img src="file:///{img_calendario.absolute()}" alt="Calendario Económico">
        </div>
        """
        
    if img_earnings.exists():
        html_content += f"""
        <div class="visual-section">
            <h2>EARNINGS DE LA SEMANA</h2>
            <img src="file:///{img_earnings.absolute()}" alt="Earnings">
        </div>
        """
        
    html_content += f"""
        <div class="footer">
            Generado automáticamente por DSTRADE Engine — {datetime.now().strftime("%Y-%m-%d %H:%M")}
        </div>
    </body>
    </html>
    """

    output_path = Path(f"99_ASSETS/{date_str}_Analisis-Semanal-DSTRADE.pdf")
    
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.set_content(html_content)
        await page.pdf(path=str(output_path), format="A4", print_background=True)
        await browser.close()
    
    print(f"PDF generado exitosamente: {output_path}")

if __name__ == "__main__":
    target_date = sys.argv[1] if len(sys.argv) > 1 else detect_latest_date()
    asyncio.run(generate_pdf(target_date))
