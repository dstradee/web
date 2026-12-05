#!/usr/bin/env python3
"""
Generador oficial de Calendario Semanal de Trading DSTRADE (1920x1080, 16:9).
Usa HTML/CSS fijo con fuente Montserrat + Google Chrome headless.
Uso:
  python _scripts/render_calendario_semanal.py [ruta_datos.json] [ruta_salida.png]
"""

import html
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent.parent.resolve()
CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

DEFAULT_DATA = {
    "subtitulo": "SEMANA DEL 7 AL 11 DE DICIEMBRE DE 2026 · HORA ESPAÑOLA",
    "salida": "99_ASSETS/2026-12-07_calendario-semanal.png",
    "foco_linea_1": "Lunes y martes limpios antes de que entre toda la volatilidad",
    "foco_linea_2": "entre el miércoles tarde (Warsh + cierre con Broadcom) y el jueves a las 14:30 con el CPI.",
    "dias": [
        {
            "nombre": "LUNES",
            "fecha": "7/12",
            "es_dia_rey": False,
            "items": [
                {"tipo": "sin_noticias", "titulo": "Sin noticias de alto impacto."},
                {"tipo": "nota", "texto": "Digestión del NFP."}
            ]
        },
        {
            "nombre": "MARTES",
            "fecha": "8/12",
            "es_dia_rey": False,
            "items": [
                {"tipo": "aviso", "titulo": "Día Pre-FOMC."},
                {"tipo": "sin_noticias", "titulo": "Sin datos relevantes."},
                {"tipo": "nota", "texto": "Máxima prudencia."}
            ]
        },
        {
            "nombre": "MIÉRCOLES",
            "fecha": "9/12",
            "es_dia_rey": True,
            "etiqueta": "DÍA REY",
            "items": [
                {"tipo": "evento", "hora": "16:30", "titulo": "Inventarios de petróleo crudo (EIA)", "importante": False},
                {"tipo": "evento", "hora": "20:00", "titulo": "Decisión de tipos de la Fed (FOMC) + Dot Plot", "importante": True},
                {"tipo": "evento", "hora": "20:30", "titulo": "Rueda de prensa de Kevin Warsh", "importante": True},
                {"tipo": "nota", "texto": "Contexto: la subida de 25 pb ya está descontada; el foco está en el tono para 2027."},
                {"tipo": "empresa", "titulo": "Resultados de Broadcom tras el cierre del mercado."}
            ]
        },
        {
            "nombre": "JUEVES",
            "fecha": "10/12",
            "es_dia_rey": False,
            "items": [
                {"tipo": "evento", "hora": "14:30", "titulo": "CPI (dato clave de inflación tras la Fed)", "importante": True},
                {"tipo": "evento", "hora": "16:30", "titulo": "Inventarios de gas natural (EIA)", "importante": False},
                {"tipo": "empresa", "titulo": "Comparecencia del Secretario de Comercio en el Senado por las restricciones a Nvidia en China."},
                {"tipo": "nota", "texto": "Foco en chips: atentos a titulares en el NQ."}
            ]
        },
        {
            "nombre": "VIERNES",
            "fecha": "11/12",
            "es_dia_rey": False,
            "items": [
                {"tipo": "evento", "hora": "14:30", "titulo": "Ventas Minoristas (Retail Sales)", "importante": True}
            ]
        }
    ]
}


def find_browser():
    for path in CHROME_CANDIDATES:
        if os.path.exists(path):
            return path
    raise FileNotFoundError("No se encontró Google Chrome ni Microsoft Edge para renderizar.")


def render_item_html(item):
    tipo = item.get("tipo", "nota")
    if tipo == "evento":
        hora = html.escape(item.get("hora", ""))
        titulo = html.escape(item.get("titulo", ""))
        imp = bool(item.get("importante", False))
        cls = "event-card important" if imp else "event-card"
        bang = '<span class="bang">!</span>' if imp else ''
        return (
            f'<div class="{cls}">'
            f'  <div class="event-top"><span class="event-time">{hora}</span>{bang}</div>'
            f'  <div class="event-title">{titulo}</div>'
            f'</div>'
        )
    if tipo == "empresa":
        titulo = html.escape(item.get("titulo", ""))
        return f'<div class="corp-card">{titulo}</div>'
    if tipo == "aviso":
        titulo = html.escape(item.get("titulo", ""))
        return f'<div class="status-tag">{titulo}</div>'
    if tipo == "sin_noticias":
        titulo = html.escape(item.get("titulo", ""))
        return f'<div class="quiet-msg">{titulo}</div>'
    texto = html.escape(item.get("texto", ""))
    return f'<div class="context-note">{texto}</div>'


def build_html(data):
    cols_html = []
    for dia in data["dias"]:
        is_king = bool(dia.get("es_dia_rey", False))
        col_cls = "day-col king" if is_king else "day-col"
        badge = f'<span class="king-pill">{html.escape(dia.get("etiqueta", "DÍA REY"))}</span>' if is_king else ''
        items_html = "\n".join(render_item_html(it) for it in dia.get("items", []))
        cols_html.append(
            f'<section class="{col_cls}">'
            f'  <header class="day-head">'
            f'    <div class="day-head-top">'
            f'      <span class="day-name">{html.escape(dia["nombre"])}</span>'
            f'      {badge}'
            f'    </div>'
            f'    <div class="day-date">{html.escape(dia["fecha"])}</div>'
            f'  </header>'
            f'  <div class="day-body">{items_html}</div>'
            f'</section>'
        )

    subtitulo = html.escape(data["subtitulo"])
    foco1 = html.escape(data["foco_linea_1"])
    foco2 = html.escape(data["foco_linea_2"])

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  html, body {{
    width: 1920px;
    height: 1080px;
    overflow: hidden;
    background: #151B26;
    color: #FFFFFF;
    font-family: 'Montserrat', sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .canvas {{
    width: 1920px;
    height: 1080px;
    padding: 56px 68px 50px 68px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background: #151B26;
  }}

  /* Cabecera */
  .top-header {{
    display: flex;
    flex-direction: column;
    gap: 10px;
    padding-bottom: 24px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }}
  .main-title {{
    font-size: 46px;
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.05;
    color: #FFFFFF;
    text-transform: uppercase;
  }}
  .sub-title {{
    font-size: 18px;
    font-weight: 500;
    letter-spacing: 0.14em;
    color: #94A3B8;
    text-transform: uppercase;
  }}
  .sub-title::before {{
    content: "";
    display: inline-block;
    width: 24px;
    height: 3px;
    background: #E06E47;
    vertical-align: middle;
    margin-right: 14px;
    margin-bottom: 3px;
  }}

  /* Cuerpo 5 columnas */
  .week-grid {{
    flex: 1;
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 18px;
    margin: 26px 0;
    min-height: 0;
  }}
  .day-col {{
    background: #18202D;
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 10px;
    padding: 24px 22px;
    display: flex;
    flex-direction: column;
    gap: 20px;
  }}
  .day-col.king {{
    background: #1B2434;
    border: 1px solid rgba(224, 110, 71, 0.55);
    border-top: 4px solid #E06E47;
  }}

  .day-head {{
    padding-bottom: 16px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    display: flex;
    flex-direction: column;
    gap: 6px;
  }}
  .day-head-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }}
  .day-name {{
    font-size: 20px;
    font-weight: 800;
    letter-spacing: 0.06em;
    color: #FFFFFF;
  }}
  .day-col.king .day-name {{
    color: #E06E47;
  }}
  .king-pill {{
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.08em;
    color: #151B26;
    background: #E06E47;
    padding: 4px 10px;
    border-radius: 4px;
  }}
  .day-date {{
    font-size: 16px;
    font-weight: 600;
    color: #94A3B8;
  }}

  .day-body {{
    display: flex;
    flex-direction: column;
    gap: 14px;
  }}

  .event-card {{
    background: #151B26;
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-left: 3px solid #64748B;
    border-radius: 6px;
    padding: 13px 15px;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }}
  .event-card.important {{
    border-color: rgba(224, 110, 71, 0.35);
    border-left: 4px solid #E06E47;
  }}
  .event-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .event-time {{
    font-size: 16px;
    font-weight: 700;
    color: #CBD5E1;
    letter-spacing: 0.04em;
  }}
  .event-card.important .event-time {{
    color: #E06E47;
    font-weight: 800;
    font-size: 17px;
  }}
  .bang {{
    font-size: 16px;
    font-weight: 800;
    color: #E06E47;
    border: 1.5px solid #E06E47;
    width: 24px;
    height: 24px;
    border-radius: 4px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    line-height: 1;
  }}
  .event-title {{
    font-size: 16px;
    font-weight: 600;
    line-height: 1.4;
    color: #FFFFFF;
  }}
  .event-card.important .event-title {{
    font-weight: 700;
  }}

  .corp-card {{
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 6px;
    padding: 12px 14px;
    font-size: 15px;
    font-weight: 500;
    line-height: 1.45;
    color: #E2E8F0;
  }}

  .status-tag {{
    font-size: 15px;
    font-weight: 700;
    color: #E06E47;
    letter-spacing: 0.02em;
    padding: 4px 0;
  }}

  .quiet-msg {{
    font-size: 15px;
    font-weight: 500;
    color: #CBD5E1;
    line-height: 1.45;
  }}

  .context-note {{
    font-size: 14px;
    font-weight: 400;
    color: #94A3B8;
    line-height: 1.5;
    padding-left: 10px;
    border-left: 2px solid rgba(255, 255, 255, 0.14);
  }}

  /* Bloque inferior: FOCO DE LA SEMANA */
  .focus-footer {{
    background: #18202D;
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-left: 5px solid #E06E47;
    border-radius: 8px;
    padding: 20px 28px;
    display: flex;
    align-items: center;
    gap: 32px;
  }}
  .focus-label {{
    font-size: 15px;
    font-weight: 800;
    letter-spacing: 0.12em;
    color: #E06E47;
    text-transform: uppercase;
    white-space: nowrap;
    padding-right: 28px;
    border-right: 1px solid rgba(255, 255, 255, 0.1);
  }}
  .focus-text {{
    font-size: 18px;
    font-weight: 500;
    line-height: 1.5;
    color: #FFFFFF;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <header class="top-header">
      <h1 class="main-title">CALENDARIO SEMANAL</h1>
      <div class="sub-title">{subtitulo}</div>
    </header>

    <main class="week-grid">
      {"".join(cols_html)}
    </main>

    <footer class="focus-footer">
      <div class="focus-label">FOCO DE LA SEMANA</div>
      <div class="focus-text">
        {foco1}<br>{foco2}
      </div>
    </footer>
  </div>
</body>
</html>
"""


def main():
    data = DEFAULT_DATA
    if len(sys.argv) > 1 and sys.argv[1].endswith(".json"):
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))

    out_rel = sys.argv[2] if len(sys.argv) > 2 else data.get("salida", "99_ASSETS/calendario-semanal.png")
    out_path = Path(out_rel)
    if not out_path.is_absolute():
        out_path = ROOT / out_path
    out_path.parent.mkdir(parents=True, exist_ok=True)

    browser = find_browser()
    html_str = build_html(data)

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(html_str)
        tmp_html = Path(tmp.name)

    try:
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--window-size=1920,1080",
            "--force-device-scale-factor=1",
            "--virtual-time-budget=3000",
            f"--screenshot={out_path}",
            tmp_html.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if res.returncode != 0 or not out_path.exists():
            print("ERROR renderizando:", res.stderr)
            sys.exit(1)
        print(f"OK: {out_path} generado ({out_path.stat().st_size} bytes)")
    finally:
        if tmp_html.exists():
            tmp_html.unlink()


if __name__ == "__main__":
    main()
