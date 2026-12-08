import re
import os
import sys
from pathlib import Path

def clean_text(text):
    """Limpia el texto según las reglas de DSTRADE preservando estructura."""
    # Eliminar "institucional" e "institucionales"
    text = re.sub(r"\binstitucionales?\b", "", text, flags=re.IGNORECASE)
    return text.strip()

def update_markdown_file(file_path, date_str, content):
    """Inserta o actualiza la sección de la semana al principio del archivo (debajo del título H1)."""
    header = f"## Semana del {date_str}"
    new_section = f"{header}\n\n{content}\n"
    
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        # Crear con título por defecto si no existe
        title = file_path.name.replace('.md', '').replace('_', ' ').title()
        file_path.write_text(f"# {title}\n\n{new_section}", encoding="utf-8")
        return

    full_content = file_path.read_text(encoding="utf-8")
    
    # Patrón para encontrar una sección de semana existente
    existing_section_pattern = rf"## Semana del {re.escape(date_str)}.*?(?=\n## Semana del |\Z)"
    
    if re.search(existing_section_pattern, full_content, re.DOTALL):
        # Reemplazar sección existente
        new_full_content = re.sub(existing_section_pattern, new_section.strip(), full_content, flags=re.DOTALL)
    else:
        # Insertar después del primer H1 (# Título) o al principio
        h1_match = re.search(r"^# .*?\n", full_content)
        if h1_match:
            pos = h1_match.end()
            new_full_content = full_content[:pos] + "\n" + new_section + full_content[pos:]
        else:
            new_full_content = new_section + "\n" + full_content
            
    file_path.write_text(new_full_content.strip() + "\n", encoding="utf-8")

def main():
    raw_json_path = Path('_raw_json')
    datos_files = list(raw_json_path.glob('*_datos-semanales.txt'))
    
    if not datos_files:
        print('Error: No se encontró archivo *_datos-semanales.txt en _raw_json/')
        sys.exit(1)
    
    data_file = datos_files[0]
    filename = data_file.name
    date_match = re.search(r"(\d{4}-\d{2}-\d{2})", filename)
    if not date_match:
        print(f"Error: Sin fecha en {filename}")
        sys.exit(1)
    
    date_str = date_match.group(1)
    raw_content = data_file.read_text(encoding="utf-8")
    
    mapping = {
        "CONTEXTO": Path("06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md"),
        "CALENDARIO": Path("06_ANALISIS_MACRO/01_CALENDARIO_ECONOMICO.md"),
        "EARNINGS": Path("06_ANALISIS_MACRO/02_EARNINGS.md"),
        "COT": Path("06_ANALISIS_MACRO/04_COT.md")
    }
    
    # Split por cabeceras exactas nivel 2
    # El patrón busca ## SECCION al inicio de línea
    parts = re.split(r"^##\s+(CONTEXTO|CALENDARIO|EARNINGS|COT)\s*$", raw_content, flags=re.MULTILINE | re.IGNORECASE)
    
    # re.split con grupos devuelve [prefijo, grupo1, resto1, grupo2, resto2...]
    found_sections = {}
    for i in range(1, len(parts), 2):
        section_name = parts[i].upper()
        section_content = parts[i+1].strip()
        if section_content:
            found_sections[section_name] = clean_text(section_content)
    
    if not found_sections:
        print("Error: No se encontraron secciones ## (CONTEXTO|CALENDARIO|EARNINGS|COT)")
        sys.exit(1)
    
    for section_name, file_path in mapping.items():
        if section_name in found_sections:
            update_markdown_file(file_path, date_str, found_sections[section_name])
            print(f"OK: {file_path.name}")
    
    # Archivar assets antes de generar el PDF
    archivar_script = Path("_scripts/archivar_assets.py")
    if archivar_script.exists():
        os.system(f"python {archivar_script} > nul 2>&1")

    # Generar PDF
    generar_script = Path("_scripts/generar_pdf_semanal.py")
    if generar_script.exists():
        os.system(f"python {generar_script} {date_str} > nul 2>&1")

    # Limpieza y Git
    data_file.unlink()
    os.system("python _scripts/build_web.py")
    os.system("git add .")
    os.system(f'git commit -m "macro: datos semanales {date_str}"')
    os.system("git push origin main")
    print(f"Procesamiento {date_str} completado.")

if __name__ == "__main__":
    main()
