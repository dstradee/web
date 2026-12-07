import re
import os
import sys
from pathlib import Path

def clean_text(text):
    """Limpia el texto según las reglas de DSTRADE."""
    # Eliminar "institucional" e "institucionales"
    text = re.sub(r"\binstitucionales?\b", "", text, flags=re.IGNORECASE)
    # Limpiar espacios extra (pero preservar saltos de línea para markdown)
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.splitlines()]
    return "\n".join(lines).strip()

def update_markdown_file(file_path, date_str, content):
    """Actualiza o añade una sección en un archivo markdown bajo el encabezado '## Semana del YYYY-MM-DD'."""
    header = f"## Semana del {date_str}"
    
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(f"{header}\n\n{content}\n", encoding="utf-8")
        return

    full_content = file_path.read_text(encoding="utf-8")
    
    # Patrón para encontrar la sección: desde el header hasta el siguiente header o fin de archivo
    # Usamos re.escape para el header por si tuviera caracteres especiales, aunque aquí es predecible
    pattern = rf"(^|\n){re.escape(header)}\s*(\n(?!##)|$)(.*?)(?=\n## |$)"
    
    if re.search(pattern, full_content, re.DOTALL):
        # Reemplazar sección existente
        new_content = re.sub(
            pattern, 
            f"\1{header}\n\n{content}\n", 
            full_content, 
            flags=re.DOTALL
        )
    else:
        # Añadir al final si no existe
        if full_content and not full_content.endswith("\n"):
            full_content += "\n"
        new_content = full_content + f"\n{header}\n\n{content}\n"
    
    file_path.write_text(new_content, encoding="utf-8")

def main():
    raw_json_path = Path('_raw_json')
    datos_files = list(raw_json_path.glob('*_datos-semanales.txt'))
    
    if not datos_files:
        print('Error: No se encontró ningún archivo de datos semanales en _raw_json/')
        sys.exit(1)
    
    data_file = datos_files[0]
    filename = data_file.name
    
    # Extraer fecha YYYY-MM-DD del nombre del archivo
    date_match = re.search(r"(\d{4}-\d{2}-\d{2})", filename)
    if not date_match:
        print(f"Error: No se pudo encontrar una fecha válida en el nombre del archivo: {filename}")
        sys.exit(1)
    
    date_str = date_match.group(1)
    raw_content = data_file.read_text(encoding="utf-8")
    
    # Mapeo de secciones a archivos
    mapping = {
        "CONTEXTO": Path("06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md"),
        "CALENDARIO": Path("06_ANALISIS_MACRO/01_CALENDARIO_ECONOMICO.md"),
        "EARNINGS": Path("06_ANALISIS_MACRO/02_EARNINGS.md"),
        "COT": Path("06_ANALISIS_MACRO/04_COT.md")
    }
    
    # Dividir el contenido por bloques ## SECCION
    # Buscamos ## SECCION y capturamos todo hasta el siguiente ## o fin de archivo
    blocks = re.split(r"^##\s+", raw_content, flags=re.MULTILINE)
    
    found_sections = {}
    for block in blocks:
        if not block.strip():
            continue
        
        lines = block.splitlines()
        header = lines[0].strip().upper()
        content = "\n".join(lines[1:]).strip()
        
        if header in mapping:
            found_sections[header] = clean_text(content)
    
    if not found_sections:
        print("Error: No se encontraron secciones válidas (CONTEXTO, CALENDARIO, EARNINGS, COT) en el archivo.")
        sys.exit(1)
    
    # Actualizar cada archivo
    for section_name, file_path in mapping.items():
        if section_name in found_sections:
            update_markdown_file(file_path, date_str, found_sections[section_name])
            print(f"Actualizado {file_path.name} para la semana {date_str}")
        else:
            print(f"Advertencia: Sección {section_name} no encontrada en el archivo original.")

    # Limpieza: Eliminar el archivo original según las reglas v5.0
    data_file.unlink()
    print(f"Archivo original {filename} eliminado.")

    # Post-procesamiento
    os.system("python _scripts/build_web.py")
    os.system("git add .")
    os.system(f'git commit -m "macro: datos semanales {date_str}"')
    os.system("git push origin main")
    print("Procesamiento completado.")

if __name__ == "__main__":
    main()
