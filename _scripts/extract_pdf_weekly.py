#!/usr/bin/env python3
"""
Extractor de PDFs de preparación semanal del mentor
Extrae texto e imágenes, organiza por fecha en 02_BIAS_MENTOR/Analisis_Semanales/
"""

import fitz  # PyMuPDF
import os
import sys
import shutil
from pathlib import Path
from datetime import datetime
import re
from PIL import Image
import io

# Configuración
RAW_JSON_DIR = Path(r"X:\DSTRADE\_raw_json")
WIKI_WEEKLY_DIR = Path(r"X:\DSTRADE\02_BIAS_MENTOR\Analisis_Semanales")
ASSETS_MENTOR_DIR = Path(r"X:\DSTRADE\99_ASSETS\mentor")
COURSE_NOTES_DIR = Path(r"X:\DSTRADE\01_WIKI\Apuntes_Curso")

# Crear directorios si no existen
WIKI_WEEKLY_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_MENTOR_DIR.mkdir(parents=True, exist_ok=True)
COURSE_NOTES_DIR.mkdir(parents=True, exist_ok=True)


def extract_date_from_filename(filename):
    """Extrae fecha del nombre del archivo."""
    # Patrones: "La-Mina-semana-2026-11-09.pdf", "La Mina - Preparacion semanal 26-30 oct (v3).pdf"
    patterns = [
        r'(\d{4}-\d{2}-\d{2})',  # 2026-11-09
        r'(\d{1,2}-\d{1,2}\s+\w+)',  # 26-30 oct
    ]
    for pattern in patterns:
        match = re.search(pattern, filename)
        if match:
            return match.group(1)
    return datetime.now().strftime("%Y-%m-%d")


def normalize_date(date_str):
    """Normaliza fecha a YYYY-MM-DD."""
    # Si ya está en formato YYYY-MM-DD
    if re.match(r'\d{4}-\d{2}-\d{2}', date_str):
        return date_str
    # Formato como "26-30 oct"
    match = re.match(r'(\d{1,2})-(\d{1,2})\s+(\w+)', date_str, re.IGNORECASE)
    if match:
        start_day, end_day, month = match.groups()
        month_map = {
            'ene': '01', 'feb': '02', 'mar': '03', 'abr': '04',
            'may': '05', 'jun': '06', 'jul': '07', 'ago': '08',
            'sep': '09', 'oct': '10', 'nov': '11', 'dic': '12'
        }
        month_num = month_map.get(month[:3].lower(), '01')
        year = datetime.now().year
        return f"{year}-{month_num}-{end_day.zfill(2)}"
    return datetime.now().strftime("%Y-%m-%d")


def optimize_image(img_bytes, max_dim=1920, quality=80):
    """Optimiza imagen a WebP."""
    try:
        img = Image.open(io.BytesIO(img_bytes))
        if img.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        if max(img.size) > max_dim:
            img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
        output = io.BytesIO()
        img.save(output, 'WEBP', quality=quality, method=6)
        return output.getvalue()
    except Exception as e:
        print(f"Error optimizando imagen: {e}")
        return img_bytes


def extract_pdf(pdf_path, output_dir, assets_dir):
    """Extrae texto e imágenes de un PDF."""
    doc = fitz.open(pdf_path)
    pdf_name = Path(pdf_path).stem
    date_str = extract_date_from_filename(pdf_name)
    norm_date = normalize_date(date_str)
    
    print(f"Procesando: {pdf_name}")
    print(f"  Fecha detectada: {norm_date}")
    
    full_text = []
    image_count = 0
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        
        # Extraer texto
        text = page.get_text()
        if text.strip():
            full_text.append(f"## Página {page_num + 1}\n\n{text.strip()}")
        
        # Extraer imágenes
        images = page.get_images(full=True)
        for img_index, img in enumerate(images):
            xref = img[0]
            base_image = doc.extract_image(xref)
            img_bytes = base_image["image"]
            img_ext = base_image["ext"]
            
            # Optimizar
            optimized = optimize_image(img_bytes)
            
            # Nombre de archivo
            image_count += 1
            img_filename = f"{norm_date}_semanal_p{page_num+1}_img{image_count}.webp"
            img_path = assets_dir / img_filename
            
            with open(img_path, 'wb') as f:
                f.write(optimized)
            
            full_text.append(f"\n![Página {page_num+1} Imagen {image_count}](../99_ASSETS/mentor/{img_filename})\n")
    
    doc.close()
    
    # Crear nota Markdown
    markdown_content = f"""---
fecha: {norm_date}
tipo: analisis_semanal
autor: "Mentor"
fuente: "{pdf_name}.pdf"
tags: ["analisis_semanal", "mentor", "preparacion"]
---

# Análisis Semanal: {norm_date}

**Fuente:** {pdf_name}.pdf
**Fecha de procesamiento:** {datetime.now().strftime("%Y-%m-%d %H:%M")}

---

{''.join(full_text)}
"""
    
    # Guardar nota
    note_filename = f"{norm_date}_Analisis_Semanal.md"
    note_path = output_dir / note_filename
    with open(note_path, 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    
    print(f"  [OK] Nota guardada: {note_filename}")
    print(f"  [OK] {image_count} imagenes extraidas a {assets_dir}")
    
    return note_path, image_count


def move_apuntes_to_wiki():
    """Mueve apuntes_extraidos.md a la wiki como apuntes del curso."""
    source = RAW_JSON_DIR / "apuntes_extraidos.md"
    if not source.exists():
        print("No se encuentra apuntes_extraidos.md")
        return
    
    dest = COURSE_NOTES_DIR / "Apuntes_Completos_Curso.md"
    shutil.move(str(source), str(dest))
    print(f"[OK] apuntes_extraidos.md movido a {dest}")
    
    # Crear índice si no existe
    index_path = COURSE_NOTES_DIR / "00_Indice_Apuntes.md"
    if not index_path.exists():
        index_content = """---
fecha: 2026-11-25
tipo: indice
autor: "DSTRADE"
---

# Índice de Apuntes del Curso

## Apuntes Completos
- [[Apuntes_Completos_Curso|Apuntes Completos del Curso (116 páginas, 149 imágenes)]]

## Notas por Tema (extraídos de los apuntes)
*Esta sección se irá completando conforme se organicen los apuntes.*
"""
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(index_content)
        print(f"[OK] Indice creado: {index_path}")


def delete_processed_files():
    """Elimina archivos procesados de _raw_json."""
    files_to_delete = [
        "Trading.pdf",
        "La Mina - Preparacion semanal 26-30 oct (v3).pdf",
        "La-Mina-semana-2026-11-09.pdf",
        "La-Mina-semana-2026-11-16.pdf",
        "La-Mina-semana-2026-11-23.pdf"
    ]
    
    for fname in files_to_delete:
        fpath = RAW_JSON_DIR / fname
        if fpath.exists():
            fpath.unlink()
            print(f"[OK] Eliminado: {fname}")


def main():
    print("=" * 60)
    print("EXTRACTOR DE PDFs SEMANALES DEL MENTOR")
    print("=" * 60)
    
    # 1. Procesar los 4 PDFs nuevos
    pdf_files = [
        "La Mina - Preparacion semanal 26-30 oct (v3).pdf",
        "La-Mina-semana-2026-11-09.pdf",
        "La-Mina-semana-2026-11-16.pdf",
        "La-Mina-semana-2026-11-23.pdf"
    ]
    
    total_images = 0
    for pdf_name in pdf_files:
        pdf_path = RAW_JSON_DIR / pdf_name
        if pdf_path.exists():
            _, img_count = extract_pdf(pdf_path, WIKI_WEEKLY_DIR, ASSETS_MENTOR_DIR)
            total_images += img_count
        else:
            print(f"[WARN] No encontrado: {pdf_name}")
    
    print(f"\nTotal imágenes extraídas: {total_images}")
    
    # 2. Mover apuntes a wiki
    print("\n" + "=" * 60)
    move_apuntes_to_wiki()
    
    # 3. Eliminar archivos procesados
    print("\n" + "=" * 60)
    print("LIMPIEZA DE _raw_json")
    print("=" * 60)
    delete_processed_files()
    
    print("\n[OK] PROCESO COMPLETADO")


if __name__ == "__main__":
    main()