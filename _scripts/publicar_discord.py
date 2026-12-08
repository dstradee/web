import re
import os
import sys
from pathlib import Path
import argparse
import requests
from datetime import datetime

def normalize_date(date_str):
    """Convierte fechas en formato 'YYYY-MM-DD' o 'D de Mes de YYYY' a 'YYYY-MM-DD'."""
    if re.match(r'\d{4}-\d{2}-\d{2}', date_str):
        return date_str
    # Ejemplo: '7 al 11 de Diciembre de 2026' → '2026-12-07'
    try:
        date_obj = datetime.strptime(date_str, '%d al %d de %B de %Y')
        return date_obj.strftime('%Y-%m-%d')
    except:
        try:
            date_obj = datetime.strptime(date_str, '%d de %B de %Y')
            return date_obj.strftime('%Y-%m-%d')
        except:
            return date_str

def load_env():
    env_vars = {}
    env_file = Path(__file__).parent.parent / ".env"
    if not env_file.exists():
        print("Error: No se encontró el archivo .env")
        return env_vars
    with open(env_file, "r", encoding="utf-8") as f:
        for line in f:
            if "=" in line and not line.startswith("#"):
                key, value = line.strip().split("=", 1)
                env_vars[key] = value
    return env_vars

def get_latest_date():
    contexto_file = (Path(__file__).parent.parent / "06_ANALISIS_MACRO" / "03_CONTEXTO_SEMANAL.md")
    if not contexto_file.exists():
        return None
    content = contexto_file.read_text(encoding='utf-8')
    # Buscar fechas en formato 'YYYY-MM-DD' o 'D de Mes de YYYY'
    dates = re.findall(r'## Semana del (?:(\d{4}-\d{2}-\d{2})|(\d+ (?:de )?[A-Za-z]+ de \d{4}))', content)
    valid_dates = []
    for match in dates:
        date_str = match[0] or match[1]
        if date_str:
            normalized = normalize_date(date_str)
            if normalized:
                valid_dates.append(normalized)
    if not valid_dates:
        return None
    return sorted(valid_dates, reverse=True)[0]

def extract_section(file_path, target_date, canal):
    if not file_path.exists():
        return ""
    content = file_path.read_text(encoding='utf-8')
    # Normalizar la fecha objetivo para matching
    target_date_normalized = normalize_date(target_date)
    # Buscar la sección correspondiente a la fecha normalizada o literal
    header_pattern = re.compile(rf"## Semana del ({re.escape(target_date_normalized)}|{re.escape(target_date)})")
    match = header_pattern.search(content)
    if not match:
        return ""
    # Extraer todo desde el header hasta el siguiente header o final del archivo
    start_idx = match.end()
    next_header = re.search(r'^## ', content[start_idx:], re.MULTILINE)
    end_idx = start_idx + (next_header.start() if next_header else len(content[start_idx:]))
    section_content = content[start_idx:end_idx].strip()
    # Limpiar imágenes markdown y 'institucional/es'
    section_content = re.sub(r'!\[.*?\]\(.*?\)', '', section_content)
    section_content = re.sub(r'\binstitucionales?\b', '', section_content, flags=re.IGNORECASE)
    # Filtrar por canal si se especifica
    if canal == "analisis":
        # Extraer CONTEXTO y CALENDARIO
        contexto = re.search(r"^## CONTEXTO.*?(?=^## |\Z)", section_content, re.DOTALL | re.MULTILINE)
        calendario = re.search(r"^## CALENDARIO.*?(?=^## |\Z)", section_content, re.DOTALL | re.MULTILINE)
        return (contexto.group(0) if contexto else "") + (calendario.group(0) if calendario else "")
    elif canal == "cot":
        cot = re.search(r"^## COT.*?(?=^## |\Z)", section_content, re.DOTALL | re.MULTILINE)
        return cot.group(0) if cot else ""
    elif canal == "earnings":
        earnings = re.search(r"^## EARNINGS.*?(?=^## |\Z)", section_content, re.DOTALL | re.MULTILINE)
        return earnings.group(0) if earnings else ""
    else:
        return section_content

def send_to_discord(webhook_url, content, files=None, title=None, dry_run=False):
    if not webhook_url:
        print(f"Advertencia: Webhook para {title} no configurado.")
        return
    if not content.strip():
        raise ValueError(f"Contenido vacío para {title}. Verificar los archivos .md.")
    if dry_run:
        print(f"[Dry Run] Canal: {title}")
        print(f"[Dry Run] Contenido ({len(content)} caracteres):\n{content}")
        if files:
            print(f"[Dry Run] Archivos adjuntos: {', '.join(f.name for f in files)}")
        return
    # Dividir contenido si es muy largo
    limit = 1950
    parts = [content[i:i+limit] for i in range(0, len(content), limit)] if content else [""]
    for i, part in enumerate(parts):
        payload = {"content": part}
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
    parser.add_argument("--dry-run", action="store_true", help="Simular envío sin llamar a Discord")
    args = parser.parse_args()

    env = load_env()
    date_str = get_latest_date()
    if not date_str:
        print("Error: No se pudo detectar la fecha más reciente.")
        sys.exit(1)

    print(f"--- Iniciando publicación para la semana {date_str} (canal: {args.canal}) ---")

    if args.canal in ["analisis", "todos"]:
        # ANÁLISIS (Contexto + Calendario)
        contexto_file = (Path(__file__).parent.parent / "06_ANALISIS_MACRO" / "03_CONTEXTO_SEMANAL.md")
        calendario_file = (Path(__file__).parent.parent / "06_ANALISIS_MACRO" / "01_CALENDARIO_ECONOMICO.md")
        analisis_text = extract_section(contexto_file, date_str, "analisis") + "\n\n" + extract_section(calendario_file, date_str, "analisis")
        if not analisis_text.strip():
            # Intentar extracción genérica si falla la específica por canal
            analisis_text = extract_section(contexto_file, date_str, "todos") + "\n\n" + extract_section(calendario_file, date_str, "todos")
        
        if not analisis_text.strip():
            raise ValueError(f"Contenido vacío en Análisis para {date_str}")
        
        analisis_files = []
        cal_img = (Path(__file__).parent.parent / "99_ASSETS" / f"{date_str}_calendario-semanal.png")
        if not cal_img.exists():
            print(f"Aviso: {cal_img.name} no encontrado para Análisis")
        else:
            analisis_files.append(cal_img)
        if args.con_pdf:
            pdf_file = (Path(__file__).parent.parent / "99_ASSETS" / f"{date_str}_Analisis-Semanal-DSTRADE.pdf")
            if pdf_file.exists(): analisis_files.append(pdf_file)
        send_to_discord(env.get("DISCORD_WEBHOOK_ANALISIS"), analisis_text, analisis_files, "ANÁLISIS", args.dry_run)

    if args.canal in ["cot", "todos"]:
        # COT
        cot_file = (Path(__file__).parent.parent / "06_ANALISIS_MACRO" / "04_COT.md")
        cot_text = extract_section(cot_file, date_str, "cot")
        if not cot_text.strip():
            cot_text = extract_section(cot_file, date_str, "todos")
        if not cot_text.strip():
            raise ValueError(f"Contenido vacío en COT para {date_str}")
        send_to_discord(env.get("DISCORD_WEBHOOK_COT"), cot_text, title="COT", dry_run=args.dry_run)

    if args.canal in ["earnings", "todos"]:
        # EARNINGS
        earnings_file = (Path(__file__).parent.parent / "06_ANALISIS_MACRO" / "02_EARNINGS.md")
        earnings_text = extract_section(earnings_file, date_str, "earnings")
        if not earnings_text.strip():
            earnings_text = extract_section(earnings_file, date_str, "todos")
        if not earnings_text.strip():
            raise ValueError(f"Contenido vacío en Earnings para {date_str}")
        earnings_files = []
        earn_img = (Path(__file__).parent.parent / "99_ASSETS" / f"{date_str}_earnings-semanales.png")
        if not earn_img.exists():
            print(f"Aviso: {earn_img.name} no encontrado para Earnings")
        else:
            earnings_files.append(earn_img)
        send_to_discord(env.get("DISCORD_WEBHOOK_EARNINGS"), earnings_text, earnings_files, "EARNINGS", args.dry_run)

    if args.canal == "mensual" or (args.canal == "todos" and args.mensual):
        # CALENDARIO MENSUAL (Opcional)
        mensual_files = list((Path(__file__).parent.parent / "99_ASSETS").glob("*_calendario-mensual.png"))
        if mensual_files:
            latest_mensual = sorted(mensual_files, reverse=True)[0]
            send_to_discord(env.get("DISCORD_WEBHOOK_CALENDARIO_MENSUAL"), "**📅 CALENDARIO MENSUAL ACTUALIZADO**", [latest_mensual], "CALENDARIO MENSUAL", args.dry_run)

    if not args.dry_run:
        print("--- Publicación completada ---")

if __name__ == "__main__":
    main()
