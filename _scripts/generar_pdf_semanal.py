import sys
import re
from pathlib import Path
import markdown
from bs4 import BeautifulSoup
import playwright
from playwright.sync_api import sync_playwright

def extract_section(file_path, target_date):
    content = file_path.read_text(encoding='utf-8')
    pattern = rf'##\s*Semana\s*del\s*{target_date}.*?##|(?=\Z)'
    match = re.search(pattern, content, re.DOTALL)
    return match.group(0).strip() if match else None

def clean_content(text):
    text = re.sub(r'\binstitucional\b', '', text, flags=re.IGNORECASE)
    return text

def main():
    target_date = sys.argv[1] if len(sys.argv) > 1 else None
    if not target_date:
        contexto_file = Path('06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md')
        if not contexto_file.exists():
            print('Error: No se encontró 03_CONTEXTO_SEMANAL.md para detectar fecha')
            sys.exit(1)
        content = contexto_file.read_text(encoding='utf-8')
        dates = re.findall(r'##\s*Semana\s*del\s*(\d{4}-\d{2}-\d{2})', content)
        if not dates:
            print('Error: No se encontraron fechas en 03_CONTEXTO_SEMANAL.md')
            sys.exit(1)
        target_date = max(dates)

    required_files = [
        ('06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md', 'CONTEXTO'),
        ('06_ANALISIS_MACRO/01_CALENDARIO_ECONOMICO.md', 'CALENDARIO'),
        ('06_ANALISIS_MACRO/02_EARNINGS.md', 'EARNINGS'),
        ('06_ANALISIS_MACRO/04_COT.md', 'COT')
    ]

    sections = {}
    missing = []
    for file_path, section_name in required_files:
        file_path = Path(file_path)
        if not file_path.exists():
            missing.append(section_name)
            continue
        section = extract_section(file_path, target_date)
        if not section:
            missing.append(section_name)
        else:
            sections[section_name] = clean_content(section)

    if missing:
        print(f'Error: Faltan apartados para {target_date}: {', '.join(missing)}')
        sys.exit(1)

    html_content = ''
    for section_name, content in sections.items():
        html = markdown.markdown(content)
        soup = BeautifulSoup(html, 'html.parser')
        html_content += f'<h1>{section_name}</h1>' + soup.decode_contents() + '<br><br>'

    assets_dir = Path('99_ASSETS')
    assets_dir.mkdir(exist_ok=True)
    pdf_path = assets_dir / f'{target_date}_Analisis-Semanal-DSTRADE.pdf'

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content(html_content)
        page.pdf(path=str(pdf_path), format='A4', print_background=True,
                 style='''
                 body { background-color: #151B26; color: #FFFFFF; font-family: Montserrat, sans-serif; }
                 h1 { color: #E06E47; }
                 .card { background-color: #1E2636; padding: 15px; border-radius: 8px; }
                 ''')
        browser.close()

    print(f'PDF generado: {pdf_path}')

if __name__ == '__main__':
    main()