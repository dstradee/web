#!/usr/bin/env python3
import re
import os
import sys
import argparse
import requests
from pathlib import Path

# Configuración de rutas
BASE_DIR = Path(__file__).parent.parent
MACRO_DIR = BASE_DIR / "06_ANALISIS_MACRO"
ASSETS_DIR = BASE_DIR / "99_ASSETS"
ENV_FILE = BASE_DIR / ".env"

def load_env():
    """Carga variables de entorno desde .env manualmente."""
    env_vars = {}
    if not ENV_FILE.exists():
        print("Error: No se encontró el archivo .env")
        return env_vars
    with open(ENV_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if "=" in line and not line.startswith("#"):
                key, value = line.strip().split("=", 1)
                env_vars[key] = value
    return env_vars

def get_latest_date():
    """Detecta la fecha más reciente en 03_CONTEXTO_SEMANAL.md."""
    contexto_file = MACRO_DIR / "03_CONTEXTO_SEMANAL.md"
    if not contexto_file.exists():
        return None
    content = contexto_file.read_text(encoding="utf-8")
    dates = re.findall(r"## Semana del (\d{4}-\d{2}-\d{2})", content)
    if not dates:
        return None
    return sorted(dates, reverse=True)[0]

def clean_content(text):
    """Limpia el texto según reglas v7.19 (sin institucionales ni imágenes md)."""
    text = re.sub(r"\binstitucionales?\b", "", text, flags=re.IGNORECASE)
    text = re.sub(r"!\[.*?\]\(.*?\)", "", text)
    return text.strip()

def extract_section(file_path, date_str, canal):
    """Extrae el contenido de una semana específica para un canal concreto."""
    if not file_path.exists():
        return ""
    content = file_path.read_text(encoding='utf-8')
    header = f"## Semana del {date_str}"
    
    # Patrón: desde el header hasta el siguiente header de semana o final de archivo
    pattern = rf"(?:^|\n){re.escape(header)}\s*\n(.*?)(?=\n## Semana del |\Z)"
    match = re.search(pattern, content, re.DOTALL | re.MULTILINE)
    
    if match:
        texto = match.group(1).strip()
        # Filtrar por canal si se especifica
        if canal == "analisis":
            # Incluye CONTEXTO y CALENDARIO
            contexto = re.search(r"^## CONTEXTO.*?(?=^## |\Z)", texto, re.DOTALL | re.MULTILINE)
            calendario = re.search(r"^## CALENDARIO.*?(?=^## |\Z)", texto, re.DOTALL | re.MULTILINE)
            return (contexto.group(0) if contexto else "") + (calendario.group(0) if calendario else "")
        elif canal == "cot":
            cot = re.search(r"^## COT.*?(?=^## |\Z)", texto, re.DOTALL | re.MULTILINE)
            return cot.group(0) if cot else ""
        elif canal == "earnings":
            earnings = re.search(r"^## EARNINGS.*?(?=^## |\Z)", texto, re.DOTALL | re.MULTILINE)
            return earnings.group(0) if earnings else ""
        else:
            return texto
    return ""

def send_to_discord(webhook_url, content, files=None, title=None):
    """Envía mensajes a Discord respetando el límite de caracteres."""
    if not webhook_url:
        print(f"Advertencia: Webhook para {title} no configurado.")
        return

    # Dividir contenido si es muy largo
    limit = 1950
    parts = [content[i:i+limit] for i in range(0, len(content), limit)] if content else [""]

    for i, part in enumerate(parts):
        payload = {"content": part}
        
        # Solo enviar archivos en la última parte (o si es el único mensaje)
        current_files = None
        if i == len(parts) - 1 and files:
            current_files = {}
            for f_path in files:
                if f_path.exists():
                    current_files[f_path.name] = open(f_path, "rb")
        
        try:
            res = requests.post(webhook_url, data=payload, files=current_files)
            if res.status_code not in [200, 204]:
                print(f"Error enviando a Discord ({title}): {res.status_code} - {res.text}")
        finally:
            if current_files:
                for f in current_files.values():
                    f.close()

def main():
    parser = argparse.ArgumentParser(description="Publicar macro en Discord — v7.19")
    parser.add_argument("--con-pdf", action="store_true", help="Adjuntar PDF semanal")
    parser.add_argument("--mensual", action="store_true", help="Publicar calendario mensual")
    parser.add_argument("--canal", choices=["analisis", "cot", "earnings", "mensual", "todos"], default="todos", help="Canal específico a publicar")
    args = parser.parse_args()

    env = load_env()
    date_str = get_latest_date()
    if not date_str:
        print("Error: No se pudo detectar la fecha más reciente.")
        sys.exit(1)

    print(f"--- Iniciando publicación para la semana {date_str} (canal: {args.canal}) ---")

    if args.canal in ["analisis", "todos"]:
        # ANALISIS (Contexto + Calendario)
        contexto = extract_section(MACRO_DIR / "03_CONTEXTO_SEMANAL.md", date_str, "analisis")
        calendario = extract_section(MACRO_DIR / "01_CALENDARIO_ECONOMICO.md", date_str, "analisis")
        analisis_text = f"**📊 ANÁLISIS MACRO - SEMANA {date_str}**\n\n**CONTEXTO:**\n{contexto}\n\n**CALENDARIO ECONÓMICO:**\n{calendario}"
        
        analisis_files = []
        cal_img = ASSETS_DIR / f"{date_str}_calendario-semanal.png"
        if cal_img.exists(): analisis_files.append(cal_img)
        if args.con_pdf:
            pdf_file = ASSETS_DIR / f"{date_str}_Analisis-Semanal-DSTRADE.pdf"
            if pdf_file.exists(): analisis_files.append(pdf_file)
        
        send_to_discord(env.get("DISCORD_WEBHOOK_ANALISIS"), analisis_text, analisis_files, "ANÁLISIS")

    if args.canal in ["cot", "todos"]:
        # COT
        cot_text = f"**🏦 POSICIONAMIENTO COT - {date_str}**\n\n" + extract_section(MACRO_DIR / "04_COT.md", date_str, "cot")
        send_to_discord(env.get("DISCORD_WEBHOOK_COT"), cot_text, title="COT")

    if args.canal in ["earnings", "todos"]:
        # EARNINGS
        earnings_text = f"**📈 EARNINGS - {date_str}**\n\n" + extract_section(MACRO_DIR / "02_EARNINGS.md", date_str, "earnings")
        earnings_files = []
        earn_img = ASSETS_DIR / f"{date_str}_earnings-semanales.png"
        if earn_img.exists(): earnings_files.append(earn_img)
        
        send_to_discord(env.get("DISCORD_WEBHOOK_EARNINGS"), earnings_text, earnings_files, "EARNINGS")

    if args.canal == "mensual" or (args.canal == "todos" and args.mensual):
        # CALENDARIO MENSUAL (Opcional)
        mensual_files = list(ASSETS_DIR.glob("*_calendario-mensual.png"))
        if mensual_files:
            latest_mensual = sorted(mensual_files, reverse=True)[0]
            send_to_discord(env.get("DISCORD_WEBHOOK_CALENDARIO_MENSUAL"), "**📅 CALENDARIO MENSUAL ACTUALIZADO**", [latest_mensual], "CALENDARIO MENSUAL")

    print("--- Publicación completada ---")

if __name__ == "__main__":
    main()
