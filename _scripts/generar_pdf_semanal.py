import sys
import re
import os
from pathlib import Path
import markdown
from playwright.sync_api import sync_playwright

def extract_section(file_path, date_str):
    """Extrae el contenido de un archivo MD bajo el encabezado '## Semana del YYYY-MM-DD'."""
    if not file_path.exists():
        return None
    
    content = file_path.read_text(encoding='utf-8')
    header = f"## Semana del {date_str}"
    
    # Buscamos desde el header hasta el siguiente header o el fin del archivo
    # Usamos re.escape para el header
    pattern = rf"(^|\n){re.escape(header)}\s*\n(.*?)(?=\n## |$)"
    match = re.search(pattern, content, re.DOTALL | re.MULTILINE)
    
    if match:
        return match.group(2).strip()
    return None

def clean_content(text):
    """Limpieza final del contenido (eliminar institucional/es si quedó algo)."""
    text = re.sub(r'\binstitucionales?\b', '', text, flags=re.IGNORECASE)
    # Limpiar espacios múltiples manteniendo saltos de línea
    lines = [re.sub(r'[ \t]+', ' ', line).strip() for line in text.splitlines()]
    return '\n'.join(lines).strip()

def main():
    # Intentar obtener la fecha de los argumentos o detectar la más reciente en CONTEXTO
    target_date = sys.argv[1] if len(sys.argv) > 1 else None
    
    contexto_file = Path('06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md')
    
    if not target_date:
        if not contexto_file.exists():
            print('Error: No se encontró 03_CONTEXTO_SEMANAL.md para detectar fecha')
            sys.exit(1)
        
        content = contexto_file.read_text(encoding='utf-8')
        dates = re.findall(r'## Semana del (\d{4}-\d{2}-\d{2})', content)
        if not dates:
            print('Error: No se encontraron fechas en 03_CONTEXTO_SEMANAL.md')
            sys.exit(1)
        target_date = sorted(dates, reverse=True)[0]

    print(f"Generando PDF para la semana: {target_date}")

    mapping = [
        ('03_CONTEXTO_SEMANAL.md', 'CONTEXTO'),
        ('01_CALENDARIO_ECONOMICO.md', 'CALENDARIO'),
        ('02_EARNINGS.md', 'EARNINGS'),
        ('04_COT.md', 'COT')
    ]

    sections_html = ""
    found_any = False

    for filename, title in mapping:
        file_path = Path('06_ANALISIS_MACRO') / filename
        content = extract_section(file_path, target_date)
        
        if content:
            found_any = True
            clean_text = clean_content(content)
            html_body = markdown.markdown(clean_text, extensions=['tables', 'fenced_code'])
            
            sections_html += f"""
            <div class="section">
                <div class="section-header">{title}</div>
                <div class="content">
                    {html_body}
                </div>
            </div>
            """

    if not found_any:
        print(f"Error: No se encontró contenido para la fecha {target_date} en ningún archivo.")
        sys.exit(1)

    # Construir HTML completo con estilos DSTRADE
    full_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700;800&family=Inter:wght@400;500&family=JetBrains+Mono&display=swap" rel="stylesheet">
        <style>
            :root {{
                --bg: #151B26;
                --card-bg: #1E2636;
                --text-primary: #FFFFFF;
                --text-secondary: #A0AAB8;
                --accent: #E06E47;
                --border: rgba(255,255,255,0.06);
            }}
            body {{
                background-color: var(--bg);
                color: var(--text-primary);
                font-family: 'Inter', sans-serif;
                margin: 0;
                padding: 40px;
                line-height: 1.6;
            }}
            .header-main {{
                text-align: center;
                margin-bottom: 50px;
                border-bottom: 2px solid var(--accent);
                padding-bottom: 20px;
            }}
            .header-main h1 {{
                font-family: 'Montserrat', sans-serif;
                font-weight: 800;
                text-transform: uppercase;
                margin: 0;
                font-size: 28px;
                letter-spacing: -0.02em;
            }}
            .header-main p {{
                color: var(--text-secondary);
                margin: 10px 0 0 0;
                font-family: 'Montserrat', sans-serif;
            }}
            .section {{
                margin-bottom: 40px;
            }}
            .section-header {{
                font-family: 'Montserrat', sans-serif;
                font-weight: 700;
                color: var(--accent);
                font-size: 18px;
                text-transform: uppercase;
                margin-bottom: 15px;
                border-left: 4px solid var(--accent);
                padding-left: 15px;
            }}
            .content {{
                background-color: var(--card-bg);
                padding: 25px;
                border-radius: 8px;
                border: 1px solid var(--border);
            }}
            h1, h2, h3 {{ font-family: 'Montserrat', sans-serif; color: var(--text-primary); }}
            p {{ margin-bottom: 15px; }}
            ul, ol {{ margin-bottom: 15px; padding-left: 20px; }}
            li {{ margin-bottom: 8px; }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin: 20px 0;
                font-size: 14px;
            }}
            th {{
                background-color: rgba(255,255,255,0.03);
                text-align: left;
                padding: 12px;
                border-bottom: 1px solid var(--border);
                color: var(--accent);
                text-transform: uppercase;
            }}
            td {{
                padding: 12px;
                border-bottom: 1px solid var(--border);
            }}
            code {{
                font-family: 'JetBrains Mono', monospace;
                background-color: rgba(0,0,0,0.2);
                padding: 2px 4px;
                border-radius: 4px;
            }}
        </style>
    </head>
    <body>
        <div class="header-main">
            <h1>Análisis Semanal DSTRADE</h1>
            <p>Semana del {target_date}</p>
        </div>
        {sections_html}
    </body>
    </html>
    """

    assets_dir = Path('99_ASSETS')
    assets_dir.mkdir(exist_ok=True)
    pdf_path = assets_dir / f'{target_date}_Analisis-Semanal-DSTRADE.pdf'

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content(full_html)
        # Esperar a que las fuentes se carguen si fuera necesario
        page.wait_for_load_state("networkidle")
        page.pdf(
            path=str(pdf_path),
            format='A4',
            print_background=True,
            margin={"top": "20mm", "bottom": "20mm", "left": "15mm", "right": "15mm"}
        )
        browser.close()

    print(f'PDF generado exitosamente: {pdf_path}')

if __name__ == '__main__':
    main()
