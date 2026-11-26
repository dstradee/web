#!/usr/bin/env python3
"""
DSTRADE -> PhoneBox Sync
Lee los diarios REAL y BACKTEST cada 15s, genera HTML/CSS autocontenido
y actualiza options.html del widget "journal-widget" en PhoneBox config.json
solo cuando cambian los datos.
"""

import html
import json
import re
import socket
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(r"X:\DSTRADE")
PHONEBOX_CONFIG = Path(r"C:\Users\Samsung\AppData\Roaming\PhoneBox\config.json")
IGNORE_DIRS = {'.git', '_scripts', '_raw_json', '.env', 'node_modules', '__pycache__'}
POLL_INTERVAL = 15
LOCK_PORT = 47292

_lock_socket = None


def acquire_lock():
    global _lock_socket
    _lock_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    _lock_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 0)
    try:
        _lock_socket.bind(("127.0.0.1", LOCK_PORT))
        _lock_socket.listen(1)
    except OSError:
        print(f"[INFO] sync_phonebox ya está corriendo (puerto {LOCK_PORT} ocupado).")
        sys.exit(0)


def parse_yaml(text):
    result = {}
    for raw_line in text.split('\n'):
        line = raw_line.strip()
        if not line or line.startswith('#') or line.startswith('- '):
            continue
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()
            if (value.startswith('"') and value.endswith('"')) or \
               (value.startswith("'") and value.endswith("'")):
                value = value[1:-1]
            if value != '':
                result[key] = value
    return result


def extract_frontmatter(content):
    norm = content.replace('\r\n', '\n')
    if not norm.startswith('---'):
        return {}
    fm_lines = []
    for line in norm.split('\n')[1:]:
        if line.strip() == '---':
            return parse_yaml('\n'.join(fm_lines))
        fm_lines.append(line)
    return {}


def parse_num(val, fallback=0.0):
    if val is None or val == '':
        return fallback
    cleaned = re.sub(r'[^0-9.\-]', '', str(val))
    try:
        return float(cleaned) if cleaned else fallback
    except ValueError:
        return fallback


def load_section_trades(section_name):
    section_dir = ROOT / section_name
    trades = []
    if not section_dir.exists():
        return trades

    for md_file in sorted(section_dir.rglob('*.md')):
        if any(p in IGNORE_DIRS for p in md_file.parts):
            continue
        name = md_file.name
        if name.startswith('00_RESUMEN') or name.startswith('Template_'):
            continue
        try:
            text = md_file.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            continue
        fm = extract_frontmatter(text)
        trades.append({
            'fecha': str(fm.get('fecha', ''))[:10],
            'hora': str(fm.get('hora', '00:00')),
            'sesion': str(fm.get('sesion') or fm.get('sesión') or 'NY'),
            'activo': str(fm.get('activo', 'NQ')),
            'setup': str(fm.get('setup', 'Setup')),
            'res_tipo': str(fm.get('resultado_tipo', 'BE')).upper(),
            'r_num': parse_num(fm.get('resultado_r_num'), 0.0),
            'pnl': parse_num(fm.get('pnl_usd'), 0.0),
        })

    trades.sort(key=lambda t: f"{t['fecha']} {t['hora']}")
    return trades


def compute_stats(trades):
    wins = losses = bes = 0
    pnl = 0.0
    sum_r = 0.0
    for t in trades:
        pnl += t['pnl']
        sum_r += t['r_num']
        if t['res_tipo'] == 'WIN' or t['pnl'] > 0:
            wins += 1
        elif t['res_tipo'] == 'LOSS' or t['pnl'] < 0:
            losses += 1
        else:
            bes += 1
    decisive = wins + losses
    wr = round((wins / decisive) * 100) if decisive > 0 else 0
    return {
        'total': len(trades),
        'wins': wins,
        'losses': losses,
        'bes': bes,
        'winrate': wr,
        'pnl': pnl,
        'sum_r': sum_r,
        'recent': list(reversed(trades[-5:])),
    }


def fmt_pnl(val):
    sign = '+' if val > 0 else ('-' if val < 0 else '')
    return f"{sign}${abs(val):.0f}"


def render_column(title, stats):
    pnl_cls = 'pos' if stats['pnl'] > 0 else ('neg' if stats['pnl'] < 0 else 'zero')
    r_sign = '+' if stats['sum_r'] > 0 else ''
    rows_html = []
    for tr in stats['recent']:
        res = tr['res_tipo']
        b_cls = 'win' if res == 'WIN' else ('loss' if res == 'LOSS' else 'be')
        p_cls = 'pos' if tr['pnl'] > 0 else ('neg' if tr['pnl'] < 0 else 'zero')
        r_str = f"{'+' if tr['r_num'] > 0 else ''}{tr['r_num']:.1f}R"
        rows_html.append(
            f'<div class="pb-row">'
            f'<div class="pb-row-l">'
            f'<div class="pb-setup">{html.escape(tr["setup"])}</div>'
            f'<div class="pb-meta">{html.escape(tr["fecha"])} · {html.escape(tr["sesion"])} · {html.escape(tr["activo"])}</div>'
            f'</div>'
            f'<div class="pb-row-r">'
            f'<span class="pb-rpnl {p_cls}">{fmt_pnl(tr["pnl"])} <small>({r_str})</small></span>'
            f'<span class="pb-badge {b_cls}">{html.escape(res)}</span>'
            f'</div>'
            f'</div>'
        )
    if not rows_html:
        rows_html.append('<div class="pb-empty">Sin operaciones registradas</div>')

    return (
        f'<div class="pb-col">'
        f'<div class="pb-col-head">'
        f'<span class="pb-col-title">{html.escape(title)}</span>'
        f'<span class="pb-count">{stats["total"]} trades · {stats["wins"]}W/{stats["losses"]}L/{stats["bes"]}BE</span>'
        f'</div>'
        f'<div class="pb-kpis">'
        f'<div><div class="pb-lbl">WIN RATE</div><div class="pb-wr">{stats["winrate"]}<span>%</span></div></div>'
        f'<div style="text-align:right"><div class="pb-lbl">PNL ACUMULADO</div>'
        f'<div class="pb-pnl {pnl_cls}">{fmt_pnl(stats["pnl"])}</div>'
        f'<div class="pb-r">{r_sign}{stats["sum_r"]:.1f}R</div></div>'
        f'</div>'
        f'<div class="pb-list">{"".join(rows_html)}</div>'
        f'</div>'
    )


def build_widget_html(real_stats, bt_stats):
    css = (
        '<style>'
        '.pb-j{box-sizing:border-box;width:100%;height:100%;background:#151B26;color:#FFFFFF;'
        'font-family:Inter,system-ui,-apple-system,sans-serif;padding:12px;display:flex;flex-direction:column;gap:10px;overflow:auto;}'
        '.pb-j *{box-sizing:border-box;margin:0;padding:0;}'
        '.pb-top{display:flex;justify-content:space-between;align-items:center;}'
        '.pb-brand{font-weight:800;font-size:13px;letter-spacing:0.06em;text-transform:uppercase;}'
        '.pb-brand span{color:#E06E47;}'
        '.pb-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;flex:1;min-height:0;}'
        '.pb-col{background:#1C2333;border:1px solid rgba(255,255,255,0.08);border-radius:10px;padding:11px;display:flex;flex-direction:column;gap:9px;min-width:0;}'
        '.pb-col-head{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(255,255,255,0.08);padding-bottom:6px;}'
        '.pb-col-title{font-weight:800;font-size:12px;color:#E06E47;letter-spacing:0.06em;text-transform:uppercase;}'
        '.pb-count{font-family:"JetBrains Mono",monospace;font-size:10px;color:#94A3B8;}'
        '.pb-kpis{display:flex;justify-content:space-between;align-items:flex-end;}'
        '.pb-lbl{font-size:9px;color:#94A3B8;letter-spacing:0.06em;text-transform:uppercase;}'
        '.pb-wr{font-family:"JetBrains Mono",monospace;font-size:30px;font-weight:700;line-height:1;color:#FFFFFF;}'
        '.pb-wr span{font-size:16px;color:#E06E47;}'
        '.pb-pnl{font-family:"JetBrains Mono",monospace;font-size:20px;font-weight:700;line-height:1.1;}'
        '.pb-r{font-family:"JetBrains Mono",monospace;font-size:10px;color:#94A3B8;}'
        '.pos{color:#2ECC71;}.neg{color:#E06E47;}.zero{color:#FFFFFF;}'
        '.pb-list{display:flex;flex-direction:column;gap:5px;}'
        '.pb-row{display:flex;justify-content:space-between;align-items:center;gap:6px;background:#121722;'
        'border:1px solid rgba(255,255,255,0.06);border-radius:6px;padding:6px 8px;}'
        '.pb-row-l{min-width:0;flex:1;}'
        '.pb-setup{font-size:11px;font-weight:600;color:#FFFFFF;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}'
        '.pb-meta{font-family:"JetBrains Mono",monospace;font-size:9px;color:#94A3B8;}'
        '.pb-row-r{display:flex;align-items:center;gap:6px;flex-shrink:0;}'
        '.pb-rpnl{font-family:"JetBrains Mono",monospace;font-size:11px;font-weight:700;}'
        '.pb-rpnl small{color:#94A3B8;font-weight:500;}'
        '.pb-badge{font-family:"JetBrains Mono",monospace;font-size:9px;font-weight:700;padding:2px 6px;border-radius:4px;min-width:34px;text-align:center;}'
        '.pb-badge.win{background:rgba(46,204,113,0.16);color:#2ECC71;}'
        '.pb-badge.loss{background:rgba(224,110,71,0.18);color:#E06E47;}'
        '.pb-badge.be{background:rgba(148,163,184,0.16);color:#94A3B8;}'
        '.pb-empty{font-size:11px;color:#94A3B8;text-align:center;padding:12px;}'
        '@media (max-width:520px){.pb-grid{grid-template-columns:1fr;}}'
        '</style>'
    )
    body = (
        f'<div class="pb-j">'
        f'<div class="pb-top"><div class="pb-brand">DS<span>TRADE</span> · JOURNALS</div></div>'
        f'<div class="pb-grid">'
        f'{render_column("REAL", real_stats)}'
        f'{render_column("BACKTEST", bt_stats)}'
        f'</div></div>'
    )
    return css + body


def sync_once():
    if not PHONEBOX_CONFIG.exists():
        print(f"[WARN] No existe {PHONEBOX_CONFIG}")
        return False

    real_stats = compute_stats(load_section_trades('05_JOURNAL_REAL'))
    bt_stats = compute_stats(load_section_trades('04_JOURNAL_BACKTEST'))
    new_html = build_widget_html(real_stats, bt_stats)

    config_text = PHONEBOX_CONFIG.read_text(encoding='utf-8')
    config = json.loads(config_text)

    updated = False
    for page in config.get('pages', []):
        for widget in page.get('widgets', []):
            if widget.get('id') == 'journal-widget':
                opts = widget.setdefault('options', {})
                if opts.get('html') != new_html or opts.get('transparent') is not False:
                    opts['html'] = new_html
                    opts['transparent'] = False
                    updated = True

    if updated:
        PHONEBOX_CONFIG.write_text(
            json.dumps(config, ensure_ascii=False, indent=2),
            encoding='utf-8'
        )
        print(f"[{datetime.now().strftime('%H:%M:%S')}] PhoneBox config.json actualizado "
              f"(REAL: {real_stats['total']}t {real_stats['winrate']}% {fmt_pnl(real_stats['pnl'])} | "
              f"BT: {bt_stats['total']}t {bt_stats['winrate']}% {fmt_pnl(bt_stats['pnl'])})")
    return updated


def main():
    if '--once' in sys.argv:
        sync_once()
        return

    acquire_lock()
    print(f"[START] sync_phonebox activo cada {POLL_INTERVAL}s...")
    while True:
        try:
            sync_once()
        except Exception as e:
            print(f"[ERROR] {e}")
        time.sleep(POLL_INTERVAL)


if __name__ == '__main__':
    main()
