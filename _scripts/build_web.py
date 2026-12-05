#!/usr/bin/env python3
"""
DSTRADE Static Manifest Builder
Genera manifest.json en la raíz para despliegue estático (Vercel) manteniendo
la misma estructura de /api/tree y pre-parseando los trades de los journals.
"""

import json
from pathlib import Path

ROOT = Path(__file__).parent.parent.resolve()
IGNORE_DIRS = {'.git', '_scripts', '_raw_json', '.env', 'node_modules', '__pycache__'}
ALLOWED_EXTS = {'.md', '.txt', '.yaml', '.yml', '.json', '.py', '.bat'}

SCAN_DIRS = [
    '00_ROADMAP.md',
    '00_HOME.md',
    'ESTADO_PROYECTO.md',
    '.kilocoderules',
    '01_WIKI',
    '02_BIAS_MENTOR',
    '03_TRADES_MENTOR',
    '04_JOURNAL_BACKTEST',
    '05_JOURNAL_REAL',
    '06_ANALISIS_MACRO',
]

JOURNAL_SECTIONS = ('04_JOURNAL_BACKTEST', '05_JOURNAL_REAL')


def parse_yaml(text):
    """Parsea pares clave: valor del frontmatter YAML."""
    result = {}
    current_list_key = None
    for raw_line in text.split('\n'):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith('#'):
            continue
        if stripped.startswith('- ') and current_list_key:
            val = stripped[2:].strip().strip('"').strip("'")
            if isinstance(result.get(current_list_key), list):
                result[current_list_key].append(val)
            continue
        if ':' in stripped:
            key, value = stripped.split(':', 1)
            key = key.strip()
            value = value.strip()
            if value == '':
                result[key] = []
                current_list_key = key
                continue
            current_list_key = None
            if (value.startswith('"') and value.endswith('"')) or \
               (value.startswith("'") and value.endswith("'")):
                value = value[1:-1]
            result[key] = value
    return result


def extract_frontmatter(content):
    """Extrae el frontmatter YAML de un archivo Markdown."""
    normalized = content.replace('\r\n', '\n')
    if not normalized.startswith('---'):
        return {}
    lines = normalized.split('\n')
    fm_lines = []
    for line in lines[1:]:
        if line.strip() == '---':
            return parse_yaml('\n'.join(fm_lines))
        fm_lines.append(line)
    return {}


def build_folder_node(rel_path, abs_path):
    """Construye recursivamente un nodo de carpeta idéntico a /api/tree."""
    node = {
        'name': rel_path.split('/')[-1] or rel_path,
        'type': 'folder',
        'path': rel_path,
        'children': []
    }
    try:
        entries = sorted(abs_path.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
        for entry in entries:
            if entry.name in IGNORE_DIRS:
                continue
            child_rel = rel_path.rstrip('/') + '/' + entry.name
            if entry.is_file() and entry.suffix.lower() in ALLOWED_EXTS:
                node['children'].append({
                    'name': entry.name,
                    'type': 'file',
                    'path': child_rel
                })
            elif entry.is_dir() and not entry.name.startswith('.'):
                node['children'].append(build_folder_node(child_rel, entry))
    except PermissionError:
        pass
    return node


def build_file_tree():
    """Genera el árbol de archivos con la estructura exacta de server.py."""
    root_node = {'name': 'DSTRADE', 'type': 'folder', 'path': '', 'children': []}
    for item in SCAN_DIRS:
        if item in IGNORE_DIRS:
            continue
        full_path = ROOT / item
        if full_path.exists():
            if full_path.is_file():
                root_node['children'].append({
                    'name': item,
                    'type': 'file',
                    'path': item
                })
            else:
                root_node['children'].append(build_folder_node(item, full_path))
    return root_node


def collect_trades():
    """Recopila y pre-parsea los frontmatter YAML de todos los trades del journal."""
    trades = []
    for section in JOURNAL_SECTIONS:
        section_dir = ROOT / section
        if not section_dir.exists():
            continue
        for md_file in sorted(section_dir.rglob('*.md')):
            if any(part in IGNORE_DIRS for part in md_file.parts):
                continue
            name = md_file.name
            if name.startswith('00_RESUMEN') or name.startswith('Template_'):
                continue
            rel_path = md_file.relative_to(ROOT).as_posix()
            try:
                content = md_file.read_text(encoding='utf-8')
            except UnicodeDecodeError:
                continue
            fm = extract_frontmatter(content)
            trades.append({
                'path': rel_path,
                'name': name,
                'section': section,
                'frontmatter': fm
            })
    return trades


def main():
    manifest = {
        'tree': build_file_tree(),
        'trades': collect_trades()
    }
    out_path = ROOT / 'manifest.json'
    out_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f"manifest.json generado en {out_path} ({len(manifest['trades'])} trades)")


if __name__ == '__main__':
    main()
