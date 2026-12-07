import re
import os
import sys
from pathlib import Path

def clean_text(text):
    """Limpia el texto según las reglas de DSTRADE."""
    # Eliminar "institucional" e "institucionales"
    text = re.sub(r"institucionales?", "", text, flags=re.IGNORECASE)
    # Limpiar espacios extra
    text = re.sub(r"\s+", " ", text).strip()
    return text

def insert_or_replace(file_path, date_str, section_name, content):
    """Inserta o reemplaza una sección en un archivo markdown."""
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text("", encoding="utf-8")

    content_lines = file_path.read_text(encoding="utf-8").splitlines()
    new_lines = []
    section_found = False
    section_start = f"## {section_name} — {date_str}"

    for line in content_lines:
        if line.strip().startswith(f"## {section_name}") and not section_found:
            section_found = True
            new_lines.append(section_start)
            new_lines.extend(content.splitlines())
        elif section_found and (line.strip().startswith("## ") or line.strip() == ""):
            section_found = False
        if not section_found:
            new_lines.append(line)

    if not section_found:
        new_lines.append(section_start)
        new_lines.extend(content.splitlines())

    file_path.write_text("\n".join(new_lines), encoding="utf-8")

# Rutas de archivos de destino
context_file = Path("06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md")
calendar_file = Path("06_ANALISIS_MACRO/01_CALENDARIO_ECONOMICO.md")
earings_file = Path("06_ANALISIS_MACRO/02_EARNINGS.md")
cot_file = Path("06_ANALISIS_MACRO/04_COT.md")

# Leer datos semanales
import glob

raw_json_path = Path('_raw_json')
datos_files = list(raw_json_path.glob('*_datos-semanales.txt'))
if not datos_files:
    print('Error: No se encontró ningún archivo de datos semanales en _raw_json/')
    sys.exit(1)
data_file = datos_files[0]
raw_content = data_file.read_text(encoding="utf-8")

# Dividir en secciones
sections = {
    "CONTEXTO": "",
    "CALENDARIO": "",
    "EARNINGS": "",
    "COT": ""
}

current_section = None
for line in raw_content.splitlines():
    if line.strip().startswith("## ") and line.strip().split(" ")[1] in sections:
        current_section = line.strip().split(" ")[1]
        sections[current_section] = ""
    elif current_section:
        sections[current_section] += line + "\n"

# Limpiar secciones
for key in sections:
    sections[key] = clean_text(sections[key].strip())

# Insertar/reemplazar en los archivos correspondientes
insert_or_replace(context_file, "2026-12-07", "Contexto", sections["CONTEXTO"])
insert_or_replace(calendar_file, "2026-12-07", "Calendario", sections["CALENDARIO"])
insert_or_replace(earnings_file, "2026-12-07", "Earnings", sections["EARNINGS"])
insert_or_replace(cot_file, "2026-12-07", "COT", sections["COT"])

# Limpieza y post-procesamiento
data_file.unlink()  # Eliminar el archivo original

# Ejecutar build_web y commit
os.system("python _scripts/build_web.py")
os.system("git add .")
os.system(f"git commit -m \"macro: datos semanales 2026-12-07\"")
os.system("git push origin main")

print("Procesamiento completado y cambios subidos.")