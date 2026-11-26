#!/usr/bin/env python3
"""
extraer_pdf.py
Extrae texto e imágenes de _raw_json/trading.pdf
Genera _raw_json/apuntes_extraidos.md con encabezados Markdown detectados
y guarda las imágenes en 99_ASSETS/curso/ con sus enlaces Markdown.
"""

import pathlib
import re
import sys

try:
    import fitz  # pymupdf
except ImportError:
    print("ERROR: pymupdf no está instalado.")
    print("Instálalo con:")
    print('  "C:\\Users\\Samsung\\AppData\\Local\\Programs\\Python\\Python312\\python.exe" -m pip install pymupdf')
    sys.exit(1)

ROOT = pathlib.Path(__file__).parent.parent.resolve()
PDF_PATH = ROOT / "_raw_json" / "trading.pdf"
MD_OUT = ROOT / "_raw_json" / "apuntes_extraidos.md"
IMG_DIR = ROOT / "99_ASSETS" / "curso"

IMG_DIR.mkdir(parents=True, exist_ok=True)

# ── Heurística de tamaño de fuente para encabezados ──────────────────────────
# Estos umbrales se ajustan automáticamente al máximo encontrado en el PDF.
H1_RATIO = 0.85   # >= 85 % del mayor tamaño → h1
H2_RATIO = 0.70   # >= 70 % → h2
H3_RATIO = 0.55   # >= 55 % → h3


def detectar_nivel(size: float, max_size: float) -> int:
    """Devuelve 1, 2, 3 ó 0 (párrafo) según el tamaño relativo."""
    ratio = size / max_size if max_size else 0
    if ratio >= H1_RATIO:
        return 1
    if ratio >= H2_RATIO:
        return 2
    if ratio >= H3_RATIO:
        return 3
    return 0


def max_font_size(doc: "fitz.Document") -> float:
    """Recorre todas las páginas y devuelve el tamaño de fuente máximo."""
    max_sz = 0.0
    for page in doc:
        blocks = page.get_text("dict")["blocks"]
        for b in blocks:
            if b["type"] != 0:
                continue
            for line in b["lines"]:
                for span in line["spans"]:
                    if span["size"] > max_sz:
                        max_sz = span["size"]
    return max_sz


def extraer(pdf_path: pathlib.Path, md_out: pathlib.Path, img_dir: pathlib.Path) -> None:
    if not pdf_path.exists():
        print(f"ERROR: No se encontró el PDF en {pdf_path}")
        sys.exit(1)

    doc = fitz.open(str(pdf_path))
    total_paginas = len(doc)
    print(f"Abriendo '{pdf_path.name}' — {total_paginas} páginas.")

    max_sz = max_font_size(doc)
    if max_sz == 0:
        max_sz = 12.0  # fallback

    lineas_md: list[str] = []
    img_counter = 0

    for idx, page in enumerate(doc, start=1):
        # ── Diccionario con bloques, líneas y spans ──────────────────────────
        bloques = page.get_text("dict")["blocks"]

        # Ordenar bloques por posición vertical (y0)
        bloques_texto = sorted(
            [b for b in bloques if b["type"] == 0],
            key=lambda b: b["bbox"][1]
        )

        # Posiciones verticales de imágenes para intercalar en orden
        imagenes_pagina: list[tuple[float, str]] = []

        for img_info in page.get_images(full=True):
            xref = img_info[0]
            bbox_list = page.get_image_rects(xref)
            y_pos = bbox_list[0].y0 if bbox_list else 9999.0

            try:
                pix = fitz.Pixmap(doc, xref)
                if pix.n > 4:  # CMYK → RGB
                    pix = fitz.Pixmap(fitz.csRGB, pix)
                img_counter += 1
                img_name = f"img_p{idx:04d}_{img_counter:04d}.png"
                img_path = img_dir / img_name
                pix.save(str(img_path))
                pix = None
                link_md = f"![img](/99_ASSETS/curso/{img_name})"
                imagenes_pagina.append((y_pos, link_md))
            except Exception as e:
                print(f"  [WARN] No se pudo guardar imagen xref={xref} en pág {idx}: {e}")

        # ── Mezclar texto e imágenes por posición vertical ───────────────────
        # Construimos lista de (y0, contenido_md) para texto y para imágenes
        elementos: list[tuple[float, str]] = []

        for b in bloques_texto:
            by0 = b["bbox"][1]
            lineas_bloque: list[str] = []
            for line in b["lines"]:
                # Tamaño dominante de la línea (el mayor span)
                size = max((sp["size"] for sp in line["spans"]), default=0)
                texto_linea = " ".join(sp["text"] for sp in line["spans"]).strip()
                if not texto_linea:
                    continue
                nivel = detectar_nivel(size, max_sz)
                if nivel == 1:
                    lineas_bloque.append(f"# {texto_linea}")
                elif nivel == 2:
                    lineas_bloque.append(f"## {texto_linea}")
                elif nivel == 3:
                    lineas_bloque.append(f"### {texto_linea}")
                else:
                    lineas_bloque.append(texto_linea)
            if lineas_bloque:
                elementos.append((by0, "\n".join(lineas_bloque)))

        for y_pos, link_md in imagenes_pagina:
            elementos.append((y_pos, link_md))

        elementos.sort(key=lambda x: x[0])

        for _, contenido in elementos:
            lineas_md.append(contenido)

        lineas_md.append("")  # línea en blanco entre páginas

        if idx % 10 == 0 or idx == total_paginas:
            print(f"  Procesadas {idx}/{total_paginas} páginas...")

    doc.close()

    md_out.write_text("\n".join(lineas_md), encoding="utf-8")
    print(f"\n✅ Extracción completada:")
    print(f"   Markdown → {md_out}")
    print(f"   Imágenes → {img_dir} ({img_counter} imágenes guardadas)")


if __name__ == "__main__":
    extraer(PDF_PATH, MD_OUT, IMG_DIR)
