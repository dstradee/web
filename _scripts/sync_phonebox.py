#!/usr/bin/env python3
r"""
DSTRADE -> PhoneBox Sync
Lee X:\DSTRADE\manifest.json cada 15s, evalúa las cuentas 50k Flex (C1-C5)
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
MANIFEST_PATH = ROOT / "manifest.json"
PHONEBOX_CONFIG = Path(r"C:\Users\Samsung\AppData\Roaming\PhoneBox\config.json")
POLL_INTERVAL = 15
LOCK_PORT = 47292
ACCOUNTS = ["Cuenta 1", "Cuenta 2", "Cuenta 3", "Cuenta 4", "Cuenta 5"]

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


def parse_num(val, fallback=0.0):
    if val is None or val == "":
        return fallback
    cleaned = re.sub(r"[^0-9.\-]", "", str(val))
    try:
        return float(cleaned) if cleaned else fallback
    except ValueError:
        return fallback


def normalize_accounts(fm):
    raw = fm.get("cuentas") or fm.get("cuenta")
    out = []
    items = raw if isinstance(raw, list) else (
        re.sub(r"[\[\]\"']", "", str(raw)).split(",") if raw else []
    )
    for item in items:
        m = re.search(r"([1-5])", str(item).strip())
        if m:
            acc = f"Cuenta {m.group(1)}"
            if acc not in out:
                out.append(acc)
    # Default to Cuenta 1 if no account specified (matching index.html logic)
    return out if out else ["Cuenta 1"]


def load_trades_from_manifest():
    if not MANIFEST_PATH.exists():
        return [], []

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    real_trades = []
    bt_trades = []

    for entry in manifest.get("trades", []):
        section = entry.get("section", "")
        path = entry.get("path", "")
        fm = entry.get("frontmatter") or {}
        pnl = parse_num(fm.get("pnl_usd"), 0.0)
        res_tipo = str(fm.get("resultado_tipo") or "").upper()
        if res_tipo not in ("WIN", "LOSS", "BE"):
            res_tipo = "WIN" if pnl > 0 else ("LOSS" if pnl < 0 else "BE")

        trade = {
            "fecha": str(fm.get("fecha", ""))[:10],
            "hora": str(fm.get("hora", "00:00")),
            "sesion": str(fm.get("sesion") or fm.get("sesión") or "NY"),
            "activo": str(fm.get("activo", "NQ")),
            "setup": str(fm.get("setup", "Setup")),
            "res_tipo": res_tipo,
            "r_num": parse_num(fm.get("resultado_r_num"), 0.0),
            "pnl": pnl,
            "cuentas": normalize_accounts(fm),
        }

        if section == "05_JOURNAL_REAL" or path.startswith("05_JOURNAL_REAL/"):
            real_trades.append(trade)
        elif section == "04_JOURNAL_BACKTEST" or path.startswith("04_JOURNAL_BACKTEST/"):
            bt_trades.append(trade)

    real_trades.sort(key=lambda t: f"{t['fecha']} {t['hora']}")
    bt_trades.sort(key=lambda t: f"{t['fecha']} {t['hora']}")
    return real_trades, bt_trades


def compute_stats(trades):
    wins = losses = bes = 0
    pnl = 0.0
    sum_r = 0.0
    for t in trades:
        pnl += t["pnl"]
        sum_r += t["r_num"]
        if t["res_tipo"] == "WIN" or t["pnl"] > 0:
            wins += 1
        elif t["res_tipo"] == "LOSS" or t["pnl"] < 0:
            losses += 1
        else:
            bes += 1
    decisive = wins + losses
    wr = round((wins / decisive) * 100) if decisive > 0 else 0
    return {
        "total": len(trades),
        "wins": wins,
        "losses": losses,
        "bes": bes,
        "winrate": wr,
        "pnl": pnl,
        "sum_r": sum_r,
        "recent": list(reversed(trades[-5:])),
    }


def evaluate_50k_flex(trades):
    ordered = sorted(trades, key=lambda t: f"{t['fecha']} {t['hora']}")
    day_groups = {}
    for t in ordered:
        d_key = t["fecha"] or "0000-00-00"
        day_groups.setdefault(d_key, []).append(t)
    day_order = sorted(day_groups.keys())

    balance = 50000.0
    hwm_eod = 50000.0
    suelo_eod = 48000.0
    suspensa_dll = False
    suspensa_mll = False
    beneficios_por_dia = []
    pnl_por_dia = {}

    for d_key in day_order:
        pnl_dia = 0.0
        suelo_del_dia = suelo_eod
        for t in day_groups[d_key]:
            pnl_dia += t["pnl"]
            balance += t["pnl"]
            if balance < suelo_del_dia:
                suspensa_mll = True
        if pnl_dia <= -1200.0:
            suspensa_dll = True
        beneficios_por_dia.append(pnl_dia)
        pnl_por_dia[d_key] = pnl_dia
        hwm_eod = max(hwm_eod, balance)
        suelo_eod = min(50000.0, hwm_eod - 2000.0)

    beneficio_total = balance - 50000.0
    mejor_dia = max(beneficios_por_dia) if beneficios_por_dia else 0.0
    consistencia_pct = (mejor_dia / beneficio_total) * 100.0 if beneficio_total > 0 else 0.0
    distancia_target = 53000.0 - balance
    distancia_suelo = balance - suelo_eod

    today_key = datetime.now().strftime("%Y-%m-%d")
    pnl_hoy = pnl_por_dia.get(today_key, 0.0)
    colchon_dll = 0.0 if suspensa_dll else max(0.0, 1200.0 + pnl_hoy)

    if suspensa_dll or suspensa_mll:
        estado = "SUSPENSA"
        tone = "red"
    elif balance >= 53000.0 and consistencia_pct <= 50.0:
        estado = "APROBADA"
        tone = "green"
    elif balance >= 53000.0 and consistencia_pct > 50.0:
        estado = "ACTIVA (Diluyendo consistencia)"
        tone = "amber"
    else:
        estado = "ACTIVA"
        tone = "blue"

    return {
        "balance": balance,
        "beneficio_total": beneficio_total,
        "suelo_eod": suelo_eod,
        "distancia_suelo": distancia_suelo,
        "distancia_target": distancia_target,
        "colchon_dll": colchon_dll,
        "consistencia_pct": consistencia_pct,
        "estado": estado,
        "tone": tone,
        "trade_count": len(ordered),
        "trades": list(reversed(ordered)),
    }


def fmt_pnl(val):
    sign = "+" if val > 0 else ("-" if val < 0 else "")
    return f"{sign}${abs(val):,.0f}"


def fmt_money(val):
    sign = "-" if val < 0 else ""
    return f"{sign}${abs(val):,.0f}"


def render_trade_rows(trades, empty_msg="Sin operaciones registradas"):
    if not trades:
        return f'<div class="pb-empty">{html.escape(empty_msg)}</div>'
    rows = []
    for tr in trades:
        res = tr["res_tipo"]
        b_cls = "win" if res == "WIN" else ("loss" if res == "LOSS" else "be")
        p_cls = "pos" if tr["pnl"] > 0 else ("neg" if tr["pnl"] < 0 else "zero")
        r_str = f"{'+' if tr['r_num'] > 0 else ''}{tr['r_num']:.1f}R"
        rows.append(
            f'<div class="pb-row">'
            f'<div class="pb-row-l">'
            f'<div class="pb-setup">{html.escape(tr["setup"])}</div>'
            f'<div class="pb-meta">{html.escape(tr["fecha"])} · {html.escape(tr["sesion"])} · {html.escape(tr["activo"])}</div>'
            f'</div>'
            f'<div class="pb-row-r">'
            f'<span class="pb-rpnl {p_cls}">{fmt_pnl(tr["pnl"])} <small>({r_str})</small></span>'
            f'<span class="pb-badge {b_cls}">{html.escape(res)}</span>'
            f'</div></div>'
        )
    return "".join(rows)


def render_column(title, stats):
    pnl_cls = "pos" if stats["pnl"] > 0 else ("neg" if stats["pnl"] < 0 else "zero")
    r_sign = "+" if stats["sum_r"] > 0 else ""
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
        f'<div class="pb-list">{render_trade_rows(stats["recent"])}</div>'
        f'</div>'
    )


def render_account_panel(idx, acc_name, ev):
    bal_cls = "pos" if ev["balance"] >= 50000 else "neg"
    target_txt = fmt_money(ev["distancia_target"]) if ev["distancia_target"] > 0 else "Alcanzado"
    cons_cls = "neg" if ev["consistencia_pct"] > 50 else "pos"
    return (
        f'<div class="pb-panel" id="pb-p-c{idx}" style="display:none;">'
        f'<div class="pb-col">'
        f'<div class="pb-col-head">'
        f'<span class="pb-col-title">{html.escape(acc_name)} · 50K FLEX</span>'
        f'<span class="pb-st {ev["tone"]}">{html.escape(ev["estado"])}</span>'
        f'</div>'
        f'<div class="pb-acc-grid">'
        f'<div class="pb-kpi-card"><div class="pb-lbl">BALANCE ACTUAL</div><div class="pb-val {bal_cls}">{fmt_money(ev["balance"])}</div><div class="pb-r">{fmt_pnl(ev["beneficio_total"])} neto</div></div>'
        f'<div class="pb-kpi-card"><div class="pb-lbl">DIST. TARGET ($3K)</div><div class="pb-val">{target_txt}</div><div class="pb-r">Meta: $53,000</div></div>'
        f'<div class="pb-kpi-card"><div class="pb-lbl">COLCHÓN DLL ($1.2K)</div><div class="pb-val">{fmt_money(ev["colchon_dll"])}</div><div class="pb-r">Límite día: -$1,200</div></div>'
        f'<div class="pb-kpi-card"><div class="pb-lbl">COLCHÓN MLL EOD ($2K)</div><div class="pb-val">{fmt_money(ev["distancia_suelo"])}</div><div class="pb-r">Suelo: {fmt_money(ev["suelo_eod"])}</div></div>'
        f'<div class="pb-kpi-card"><div class="pb-lbl">CONSISTENCIA (≤50%)</div><div class="pb-val {cons_cls}">{ev["consistencia_pct"]:.1f}%</div><div class="pb-r">{ev["trade_count"]} ops</div></div>'
        f'</div>'
        f'<div class="pb-lbl" style="margin-top:2px;">OPERACIONES DE {html.escape(acc_name.upper())}</div>'
        f'<div class="pb-list">{render_trade_rows(ev["trades"], f"Sin operaciones en {acc_name}")}</div>'
        f'</div></div>'
    )


def build_widget_html(real_stats, bt_stats, acc_evals):
    css = (
        '<style>'
        '.pb-j{box-sizing:border-box;width:100%;height:100%;background:#151B26;color:#FFFFFF;'
        'font-family:Inter,system-ui,-apple-system,sans-serif;padding:10px;display:flex;flex-direction:column;gap:8px;overflow:auto;}'
        '.pb-j *{box-sizing:border-box;margin:0;padding:0;}'
        '.pb-top{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;}'
        '.pb-brand{font-weight:800;font-size:12px;letter-spacing:0.06em;text-transform:uppercase;}'
        '.pb-brand span{color:#E06E47;}'
        '.pb-tabs{display:flex;gap:4px;flex-wrap:wrap;}'
        '.pb-tab{background:#1E2636;color:#94A3B8;border:1px solid rgba(255,255,255,0.08);border-radius:6px;'
        'padding:4px 8px;font-size:10px;font-weight:700;cursor:pointer;}'
        '.pb-tab.active{background:#E06E47;color:#FFFFFF;border-color:#E06E47;}'
        '.pb-panel{flex:1;min-height:0;}'
        '.pb-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;}'
        '.pb-col{background:#1E2636;border:1px solid rgba(255,255,255,0.08);border-radius:10px;padding:10px;display:flex;flex-direction:column;gap:8px;min-width:0;}'
        '.pb-col-head{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(255,255,255,0.08);padding-bottom:6px;gap:6px;}'
        '.pb-col-title{font-weight:800;font-size:11px;color:#E06E47;letter-spacing:0.06em;text-transform:uppercase;}'
        '.pb-count{font-family:"JetBrains Mono",monospace;font-size:9px;color:#94A3B8;}'
        '.pb-kpis{display:flex;justify-content:space-between;align-items:flex-end;}'
        '.pb-lbl{font-size:8.5px;color:#94A3B8;letter-spacing:0.05em;text-transform:uppercase;}'
        '.pb-wr{font-family:"JetBrains Mono",monospace;font-size:26px;font-weight:700;line-height:1;color:#FFFFFF;}'
        '.pb-wr span{font-size:14px;color:#E06E47;}'
        '.pb-pnl{font-family:"JetBrains Mono",monospace;font-size:18px;font-weight:700;line-height:1.1;}'
        '.pb-r{font-family:"JetBrains Mono",monospace;font-size:9px;color:#94A3B8;}'
        '.pos{color:#10B981;}.neg{color:#E06E47;}.zero{color:#FFFFFF;}'
        '.pb-list{display:flex;flex-direction:column;gap:4px;}'
        '.pb-row{display:flex;justify-content:space-between;align-items:center;gap:6px;background:#151B26;'
        'border:1px solid rgba(255,255,255,0.06);border-radius:6px;padding:5px 7px;}'
        '.pb-row-l{min-width:0;flex:1;}'
        '.pb-setup{font-size:10.5px;font-weight:600;color:#FFFFFF;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}'
        '.pb-meta{font-family:"JetBrains Mono",monospace;font-size:8.5px;color:#94A3B8;}'
        '.pb-row-r{display:flex;align-items:center;gap:5px;flex-shrink:0;}'
        '.pb-rpnl{font-family:"JetBrains Mono",monospace;font-size:10.5px;font-weight:700;}'
        '.pb-rpnl small{color:#94A3B8;font-weight:500;}'
        '.pb-badge{font-family:"JetBrains Mono",monospace;font-size:8.5px;font-weight:700;padding:2px 5px;border-radius:4px;min-width:30px;text-align:center;}'
        '.pb-badge.win{background:rgba(16,185,129,0.16);color:#10B981;}'
        '.pb-badge.loss{background:rgba(224,110,71,0.18);color:#E06E47;}'
        '.pb-badge.be{background:rgba(148,163,184,0.16);color:#94A3B8;}'
        '.pb-c-row{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:8px;}'
        '.pb-c-card{background:#1E2636;border:1px solid rgba(255,255,255,0.08);border-radius:8px;padding:7px;cursor:pointer;display:flex;flex-direction:column;gap:3px;}'
        '.pb-c-top{display:flex;justify-content:space-between;align-items:center;}'
        '.pb-c-name{font-size:10px;font-weight:800;color:#FFFFFF;}'
        '.pb-c-bal{font-family:"JetBrains Mono",monospace;font-size:12px;font-weight:700;}'
        '.pb-st{font-family:"JetBrains Mono",monospace;font-size:8.5px;font-weight:700;padding:2px 5px;border-radius:4px;}'
        '.pb-st.green{background:rgba(16,185,129,0.18);color:#10B981;}'
        '.pb-st.red{background:rgba(224,110,71,0.2);color:#E06E47;}'
        '.pb-st.amber{background:rgba(245,158,11,0.18);color:#F59E0B;}'
        '.pb-st.blue{background:rgba(59,130,246,0.18);color:#60A5FA;}'
        '.pb-acc-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;}'
        '.pb-kpi-card{background:#151B26;border:1px solid rgba(255,255,255,0.06);border-radius:8px;padding:7px;}'
        '.pb-val{font-family:"JetBrains Mono",monospace;font-size:14px;font-weight:700;margin:2px 0;}'
        '.pb-empty{font-size:10.5px;color:#94A3B8;text-align:center;padding:10px;}'
        '@media (max-width:560px){.pb-grid{grid-template-columns:1fr;}.pb-c-row,.pb-acc-grid{grid-template-columns:repeat(2,1fr);}}'
        '</style>'
    )

    tabs_html = '<button class="pb-tab active" onclick="pbTab(\'resumen\',this)">Resumen</button>'
    c_cards = []
    acc_panels = []
    for i, acc_name in enumerate(ACCOUNTS, start=1):
        ev = acc_evals[acc_name]
        short_st = "DILUYENDO" if "Diluyendo" in ev["estado"] else ev["estado"]
        bal_cls = "pos" if ev["balance"] >= 50000 else "neg"
        tabs_html += f'<button class="pb-tab" onclick="pbTab(\'c{i}\',this)">C{i}</button>'
        c_cards.append(
            f'<div class="pb-c-card" onclick="pbTab(\'c{i}\')">'
            f'<div class="pb-c-top"><span class="pb-c-name">C{i}</span>'
            f'<span class="pb-st {ev["tone"]}">{html.escape(short_st)}</span></div>'
            f'<div class="pb-c-bal {bal_cls}">{fmt_money(ev["balance"])}</div>'
            f'</div>'
        )
        acc_panels.append(render_account_panel(i, acc_name, ev))

    resumen_panel = (
        f'<div class="pb-panel" id="pb-p-resumen" style="display:block;">'
        f'<div class="pb-grid">'
        f'{render_column("REAL", real_stats)}'
        f'{render_column("BACKTEST", bt_stats)}'
        f'</div>'
        f'<div class="pb-c-row">{"".join(c_cards)}</div>'
        f'</div>'
    )

    script = (
        '<script>'
        'function pbTab(id,btn){'
        'var ps=document.querySelectorAll(".pb-panel");'
        'for(var i=0;i<ps.length;i++)ps[i].style.display="none";'
        'var p=document.getElementById("pb-p-"+id);if(p)p.style.display="block";'
        'var ts=document.querySelectorAll(".pb-tab");'
        'for(var j=0;j<ts.length;j++)ts[j].classList.remove("active");'
        'if(btn){btn.classList.add("active");}'
        'else{var m={"resumen":0,"c1":1,"c2":2,"c3":3,"c4":4,"c5":5};if(ts[m[id]])ts[m[id]].classList.add("active");}'
        '}'
        '</script>'
    )

    body = (
        f'<div class="pb-j">'
        f'<div class="pb-top">'
        f'<div class="pb-brand">DS<span>TRADE</span> · 50K FLEX</div>'
        f'<div class="pb-tabs">{tabs_html}</div>'
        f'</div>'
        f'{resumen_panel}'
        f'{"".join(acc_panels)}'
        f'</div>'
    )
    return css + body + script


def sync_once():
    if not PHONEBOX_CONFIG.exists():
        print(f"[WARN] No existe {PHONEBOX_CONFIG}")
        return False

    real_trades, bt_trades = load_trades_from_manifest()
    real_stats = compute_stats(real_trades)
    bt_stats = compute_stats(bt_trades)
    acc_evals = {
        acc: evaluate_50k_flex([t for t in bt_trades if acc in t["cuentas"]])
        for acc in ACCOUNTS
    }
    new_html = build_widget_html(real_stats, bt_stats, acc_evals)

    config = json.loads(PHONEBOX_CONFIG.read_text(encoding="utf-8"))
    updated = False
    for page in config.get("pages", []):
        for widget in page.get("widgets", []):
            if widget.get("id") == "journal-widget":
                opts = widget.setdefault("options", {})
                if opts.get("html") != new_html or opts.get("transparent") is not False:
                    opts["html"] = new_html
                    opts["transparent"] = False
                    updated = True

    if updated:
        PHONEBOX_CONFIG.write_text(
            json.dumps(config, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(
            f"[{datetime.now().strftime('%H:%M:%S')}] PhoneBox config.json actualizado "
            f"(REAL: {real_stats['total']}t {real_stats['winrate']}% {fmt_pnl(real_stats['pnl'])} | "
            f"BT: {bt_stats['total']}t {bt_stats['winrate']}% {fmt_pnl(bt_stats['pnl'])})"
        )
    return updated


def main():
    if "--once" in sys.argv:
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


if __name__ == "__main__":
    main()
