import sys
import re
import os
from pathlib import Path
import markdown
from playwright.sync_api import sync_playwright

def extract_section(file_path, date_str):
    """Extrae TODO el contenido entre ## Semana del <fecha> y la siguiente ## Semana o final."""
    if not file_path.exists():
        return None
    
    content = file_path.read_text(encoding='utf-8')
    header = f"## Semana del {date_str}"
    
    # Patrón: desde el header hasta el siguiente header de semana o final de archivo
    pattern = rf"(?:^|\n){re.escape(header)}\s*\n(.*?)(?=\n## Semana del |\Z)"
    match = re.search(pattern, content, re.DOTALL | re.MULTILINE)
    
    if match:
        texto = match.group(1).strip()
        # Eliminar imágenes markdown y etiquetas img
        texto = re.sub(r'!\[.*?\]\(.*?\)', '', texto)
        texto = re.sub(r'<img.*?>', '', texto, flags=re.IGNORECASE)
        return texto
    return None

def main():
    target_date = sys.argv[1] if len(sys.argv) > 1 else None
    
    if not target_date:
        contexto_file = Path('06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md')
        if contexto_file.exists():
            content = contexto_file.read_text(encoding='utf-8')
            dates = re.findall(r'## Semana del (\d{4}-\d{2}-\d{2})', content)
            if dates:
                target_date = sorted(dates, reverse=True)[0]
    
    if not target_date:
        print("Error: No se pudo determinar la fecha.")
        sys.exit(1)

    # Archivar assets antes de generar el PDF
    archivar_script = Path("_scripts/archivar_assets.py")
    if archivar_script.exists():
        os.system(f"python {archivar_script} > nul 2>&1")

    mapping = [
        ('03_CONTEXTO_SEMANAL.md', 'CONTEXTO'),
        ('01_CALENDARIO_ECONOMICO.md', 'CALENDARIO'),
        ('02_EARNINGS.md', 'EARNINGS'),
        ('04_COT.md', 'COT')
    ]

    sections_html = ""
    missing = []

    for filename, title in mapping:
        file_path = Path('06_ANALISIS_MACRO') / filename
        content = extract_section(file_path, target_date)
        
        if not content:
            missing.append(filename)
            continue
            
        # Limpieza institucional/es
        content = re.sub(r'\binstitucionales?\b', '', content, flags=re.IGNORECASE)
        
        # Markdown a HTML (extra incluye tablas y nl2br para saltos de línea)
        html_body = markdown.markdown(content, extensions=['extra', 'nl2br', 'tables', 'fenced_code'])
        
        sections_html += f"""
        <div class="card">
            <div class="card-accent"></div>
            <div class="card-header">{title}</div>
            <div class="card-content">
                {html_body}
            </div>
        </div>
        """

    if missing:
        print(f"Error: Faltan apartados para {target_date}: {', '.join(missing)}")
        sys.exit(1)

    full_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800&display=swap" rel="stylesheet">
        <style>
            :root {{
                --bg: #151B26;
                --card: #1E2636;
                --border: #2B3548;
                --accent: #E06E47;
                --text: #FFFFFF;
                --text-dim: #A0AAB8;
            }}
            @page {{
                size: A4;
                margin: 15mm 10mm;
            }}
            * {{
                box-sizing: border-box;
            }}
            html, body {{
                margin: 0;
                padding: 0;
                background-color: var(--bg) !important;
                color: var(--text);
                -webkit-print-color-adjust: exact !important;
                print-color-adjust: exact !important;
                font-family: 'Montserrat', sans-serif;
                font-size: 11px;
                line-height: 1.5;
            }}
            .sheet {{
                padding: 20px 25px;
                background-color: var(--bg);
            }}
            .main-header {{
                text-align: center;
                margin-bottom: 20px;
                padding-bottom: 10px;
                border-bottom: 1px solid var(--border);
            }}
            .main-header h1 {{
                font-weight: 800;
                text-transform: uppercase;
                margin: 0;
                font-size: 20px;
                letter-spacing: 2px;
            }}
            .main-header p {{
                font-weight: 600;
                margin-top: 4px;
                font-size: 14px;
                color: var(--accent);
            }}
            .card {{
                background-color: var(--card);
                border: 1px solid var(--border);
                border-radius: 6px;
                margin-bottom: 16px;
                position: relative;
                overflow: visible;
                break-inside: auto;
                page-break-inside: auto;
            }}
            .card-accent {{
                position: absolute;
                left: 0;
                top: 0;
                bottom: 0;
                width: 3px;
                background-color: var(--accent);
            }}
            .card-header {{
                padding: 8px 16px;
                font-weight: 700;
                font-size: 13px;
                color: var(--accent);
                text-transform: uppercase;
                border-bottom: 1px solid var(--border);
                background-color: rgba(255,255,255,0.01);
            }}
            .card-content {{
                padding: 12px 16px;
                font-size: 12px;
                line-height: 1.5;
            }}
            .card-content h3 {{
                font-size: 14px;
                color: var(--accent);
                margin: 16px 0 8px 0;
                page-break-after: avoid;
            }}
            .card-content p {{
                margin: 0 0 8px 0;
                color: var(--text);
            }}
            .card-content ul {{
                padding-left: 18px;
                margin: 8px 0;
            }}
            .card-content li {{
                margin: 4px 0;
                page-break-inside: avoid;
            }}
            .card-content strong {{
                color: var(--text);
                font-weight: 700;
            }}
            .card-content em {{
                color: var(--text-dim);
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin: 12px 0;
                font-size: 10px;
                page-break-inside: auto;
            }}
            thead {{
                display: table-header-group;
            }}
            th {{
                text-align: left;
                border-bottom: 1px solid var(--accent);
                padding: 6px;
                color: var(--accent);
                text-transform: uppercase;
                font-weight: 700;
                font-size: 10px;
            }}
            td {{
                padding: 6px;
                border-bottom: 1px solid var(--border);
                color: var(--text);
            }}
            tr {{
                page-break-inside: avoid;
            }}
        </style>
    </head>
    <body>
        <div class="sheet">
            <div class="main-header">
                <h1>Análisis Semanal DSTRADE</h1>
                <p>Semana del {target_date}</p>
            </div>
            {sections_html}
        </div>
    </body>
    </html>
    """

    assets_dir = Path('99_ASSETS')
    pdf_path = assets_dir / f"{target_date}_Analisis-Semanal-DSTRADE.pdf"
    
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 794, "height": 1123})
        page.set_content(full_html)
        page.wait_for_load_state("networkidle")
        page.pdf(path=str(pdf_path), 
                 format="A4", 
                 print_background=True,
                 margin={"top": "15mm", "right": "10mm", "bottom": "15mm", "left": "10mm"},
                 prefer_css_page_size=True)
        browser.close()

    print(f"PDF generado: {pdf_path}")

if __name__ == '__main__':
    main()