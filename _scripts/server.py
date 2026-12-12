#!/usr/bin/env python3
"""
DSTRADE Local Wiki Server
Lightweight HTTP server to serve the wiki web app and provide file tree / file content APIs.
"""

import os
import json
import mimetypes
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import threading
import webbrowser
import sys

ROOT = Path(__file__).parent.parent.resolve()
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

# Directorios de assets estáticos servidos directamente
STATIC_DIRS = ['99_ASSETS', '_scripts']

class WikiHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        # Normalizar separadores: convertir backslash a slash
        path = parsed.path.replace('\\', '/')

        # API endpoints
        if path == '/api/tree':
            self.send_json(build_file_tree())
            return
        elif path == '/api/file':
            query = parse_qs(parsed.query)
            file_path = query.get('path', [''])[0].replace('\\', '/')
            self.send_json(get_file_content(file_path))
            return

        # Serve index.html for root
        if path == '/' or path == '/index.html':
            self.path = '/index.html'
            return super().do_GET()

        # Serve static files (including /99_ASSETS/...)
        self.path = path
        return super().do_GET()

    def send_json(self, data, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))

    def log_message(self, format, *args):
        # Suppress default log messages
        pass


def build_file_tree():
    """Build a nested tree structure of the scanned directories."""
    root_node = {'name': 'DSTRADE', 'type': 'folder', 'path': '', 'children': []}

    for item in SCAN_DIRS:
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


def build_folder_node(rel_path, abs_path):
    """Recursively build folder node with children."""
    node = {'name': rel_path.split('/')[-1] or rel_path, 'type': 'folder', 'path': rel_path, 'children': []}

    try:
        entries = sorted(abs_path.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
        for entry in entries:
            # Siempre usar slash como separador en las rutas
            child_rel = rel_path.rstrip('/') + '/' + entry.name
            if entry.is_file() and entry.suffix in ('.md', '.txt', '.yaml', '.yml', '.json', '.py', '.bat'):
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


def get_file_content(rel_path):
    """Read file content and extract frontmatter if markdown."""
    if not rel_path:
        return {'error': 'No path provided', 'content': '', 'frontmatter': None}

    # Normalizar separadores a slash y limpiar ".." para seguridad
    rel_path = rel_path.replace('\\', '/').lstrip('/')
    full_path = ROOT / Path(rel_path)

    # Security: ensure path is within ROOT
    try:
        full_path.resolve().relative_to(ROOT.resolve())
    except ValueError:
        return {'error': 'Invalid path', 'content': '', 'frontmatter': None}

    if not full_path.exists() or not full_path.is_file():
        return {'error': f'Archivo no encontrado: {rel_path}', 'content': '', 'frontmatter': None}

    try:
        content = full_path.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        return {'error': 'Archivo binario o error de codificación', 'content': '', 'frontmatter': None}

    frontmatter = None
    if full_path.suffix == '.md':
        frontmatter = extract_frontmatter(content)

    return {
        'path': rel_path,
        'name': full_path.name,
        'content': content,
        'frontmatter': frontmatter
    }


def extract_frontmatter(content):
    """Extract YAML frontmatter from markdown content."""
    if not content.startswith('---'):
        return None

    lines = content.split('\n')
    if len(lines) < 3:
        return None

    fm_lines = []
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == '---':
            fm_text = '\n'.join(fm_lines)
            return parse_yaml(fm_text)
        fm_lines.append(line)

    return None


def parse_yaml(text):
    """Simple YAML parser for frontmatter (key: value pairs)."""
    result = {}
    for line in text.split('\n'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()
            # Remove quotes
            if (value.startswith('"') and value.endswith('"')) or \
               (value.startswith("'") and value.endswith("'")):
                value = value[1:-1]
            result[key] = value
    return result


def run_server(port=8766, bind='0.0.0.0', open_browser=True):
    """Start the HTTP server."""
    os.chdir(ROOT)

    server = HTTPServer((bind, port), WikiHandler)
    print(f"DSTRADE Wiki Server running at http://127.0.0.1:{port}")
    print(f"Serving from: {ROOT}")
    print("Press Ctrl+C to stop")

    if open_browser:
        threading.Timer(0.5, lambda: webbrowser.open(f'http://127.0.0.1:{port}')).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
        server.shutdown()


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    open_browser = '--no-browser' not in sys.argv
    port = 8766
    bind = '0.0.0.0'
    if len(args) > 0:
        try:
            port = int(args[0])
        except ValueError:
            pass
    if len(args) > 1:
        bind = args[1]
    run_server(port, bind, open_browser=open_browser)