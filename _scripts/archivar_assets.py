import re
import os
import sys
from pathlib import Path
from datetime import datetime

def get_latest_week(assets_dir):
    """Encuentra la fecha semanal más reciente en assets_dir."""
    weekly_files = [f for f in assets_dir.iterdir() if f.is_file() and re.search(r'\d{4}-\d{2}-\d{2}_', f.name)]
    if not weekly_files:
        return None
    # Extraer fechas y encontrar la más reciente
    dates = [re.search(r'^(\d{4}-\d{2}-\d{2})_', f.name).group(1) for f in weekly_files if re.match(r'\d{4}-\d{2}-\d{2}_', f.name)]
    if not dates:
        return None
    latest_date = max(dates)
    return latest_date

def move_to_historico(file_path, date_str):
    """Mueve un archivo a historico/YYYY-MM/Semana_YYYY-MM-DD/."""
    year_month = date_str[:7]
    historico_dir = Path("99_ASSETS/historico") / year_month / f"Semana_{date_str}"
    historico_dir.mkdir(parents=True, exist_ok=True)
    new_path = historico_dir / file_path.name
    file_path.rename(new_path)
    return new_path

def update_links_in_md(md_file, old_path, new_relative_path):
    """Actualiza enlaces relativos en un archivo MD."""
    content = md_file.read_text(encoding='utf-8')
    # Patrón para enlaces como ../99_ASSETS/old_path o 99_ASSETS/old_path
    pattern = re.compile(r'(\[\[|\]|\(|\)|\[)(\.\./)?99_ASSETS/' + re.escape(old_path.name) + r'(\[\[|\]|\(|\)|\])')
    new_content = re.sub(pattern, lambda m: m.group(0).replace(old_path.name, new_relative_path.name, 1), content)
    # Si no se reemplazó (enlaces sin ../), intentar de nuevo sin ../
    if new_content == content:
        pattern = re.compile(r'(\[\[|\]|\(|\)|\[)(99_ASSETS/' + re.escape(old_path.name) + r'(\[\[|\]|\(|\)|\])')
        new_content = re.sub(pattern, lambda m: '..' + m.group(0).replace('99_ASSETS/', '/99_ASSETS/historico/' + new_relative_path.parent.parent.name + '/' + new_relative_path.parent.name + '/', 1), content)
    md_file.write_text(new_content, encoding='utf-8')

def main():
    assets_dir = Path("99_ASSETS")
    latest_date = get_latest_week(assets_dir)
    if not latest_date:
        print("No se encontraron archivos semanales en 99_ASSETS/")
        return

    # Archivar semanas anteriores y mes anterior
    for file in assets_dir.iterdir():
        if not file.is_file() or file.name.startswith('historico') or file.name == '.gitignore':
            continue
        # Saltar la semana más reciente
        if re.match(rf'^{latest_date}_', file.name):
            continue
        # Archivar semanas y meses
        if re.match(r'\d{4}-\d{2}-\d{2}_', file.name):
            date_str = re.search(r'^(\d{4}-\d{2}-\d{2})_', file.name).group(1)
            new_path = move_to_historico(file, date_str)
            # Actualizar enlaces en todos los .md de 06_ANALISIS_MACRO
            for md_file in Path("06_ANALISIS_MACRO").rglob("*.md"):
                update_links_in_md(md_file, file, new_path.relative_to(Path("99_ASSETS").parent))
        elif re.match(r'\d{4}-\d{2}_', file.name):
            # Mes anterior (ej: 2026-12_calendario-mensual.png)
            year_month = re.search(r'^(\d{4}-\d{2})_', file.name).group(1)
            # Comparar con el mes de la semana más reciente
            latest_year_month = latest_date[:7]
            if year_month != latest_year_month:
                new_path = move_to_historico(file, year_month)
                for md_file in Path("06_ANALISIS_MACRO").rglob("*.md"):
                    update_links_in_md(md_file, file, new_path.relative_to(Path("99_ASSETS").parent))

    print(f"Archivados assets anteriores a {latest_date} en 99_ASSETS/historico/")

if __name__ == "__main__":
    main()
