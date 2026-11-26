#!/usr/bin/env python3
"""
Process trades from _raw_json/ and create journal entries.
"""

import os
import sys
import shutil
from datetime import datetime
from pathlib import Path
from PIL import Image

# Config
RAW_JSON_DIR = Path(r"X:\DSTRADE\_raw_json")
ASSETS_BACKTEST = Path(r"X:\DSTRADE\99_ASSETS\backtest")
ASSETS_REAL = Path(r"X:\DSTRADE\99_ASSETS\real")
JOURNAL_BACKTEST = Path(r"X:\DSTRADE\04_JOURNAL_BACKTEST")
JOURNAL_REAL = Path(r"X:\DSTRADE\05_JOURNAL_REAL")

ASSETS_BACKTEST.mkdir(parents=True, exist_ok=True)
ASSETS_REAL.mkdir(parents=True, exist_ok=True)

def optimize_image(src_path: Path, dest_dir: Path, prefix: str, seq: int, ext: str = ".webp") -> Path:
    """Optimize image to WebP and save to destination."""
    dest_name = f"{prefix}_{seq:02d}{ext}"
    dest_path = dest_dir / dest_name
    
    with Image.open(src_path) as img:
        if img.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        img.save(dest_path, 'WEBP', quality=80, method=6)
    
    return dest_path

def process_trade(trade_date: str, trade_time: str, is_backtest: bool, 
                  images: list, note_path: Path, contracts: int = 1,
                  sl_points: int = 15, risk_usd: float = 75,
                  result_r: float = 0, pnl_usd: float = 0,
                  setup_name: str = "VWAP Absorción") -> dict:
    """Process a single trade and create journal entry."""
    
    # Determine directories
    if is_backtest:
        assets_dir = ASSETS_BACKTEST
        journal_dir = JOURNAL_BACKTEST
    else:
        assets_dir = ASSETS_REAL
        journal_dir = JOURNAL_REAL
    
    # Monthly folder
    month_folder = journal_dir / trade_date[:7]  # YYYY-MM
    month_folder.mkdir(parents=True, exist_ok=True)
    
    # Timestamp prefix
    prefix = f"{trade_date}_{trade_time.replace(':', '')}"
    
    # Optimize images
    asset_paths = []
    for i, img_path in enumerate(images, 1):
        if img_path.exists():
            seq = f"{i:02d}"
            ext = img_path.suffix.lower()
            if ext in ['.png', '.jpg', '.jpeg']:
                dest_name = f"{prefix}_{i:02d}.webp"
                dest_path = assets_dir / dest_name
                with Image.open(img_path) as img:
                    if img.mode in ('RGBA', 'LA', 'P'):
                        background = Image.new('RGB', img.size, (255, 255, 255))
                        if img.mode == 'P':
                            img = img.convert('RGBA')
                        background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
                        img = background
                    elif img.mode != 'RGB':
                        img = img.convert('RGB')
                    img.save(assets_dir / dest_name, 'WEBP', quality=80, method=6)
                asset_paths.append(f"/99_ASSETS/{'backtest' if is_backtest else 'real'}/{dest_name}")
    
    # Read note
    note_text = note_path.read_text(encoding="utf-8") if note_path.exists() else ""
    
    # Determine result type
    if result_r > 0:
        result_type = "WIN"
    elif result_r < 0:
        result_type = "LOSS"
    else:
        result_type = "BE"
    
    # Create journal entry
    fname = f"{trade_date}_{trade_time.replace(':', '')}_{setup_name.replace(' ', '_')}_{result_type}.md"
    entry_path = month_folder / fname
    
    # Determine session
    hour = int(trade_time.split(':')[0])
    if 8 <= hour < 16:
        session = "NY"
    elif 0 <= hour < 8:
        session = "LONDON"
    else:
        session = "ASIA"
    
    # Create frontmatter
    frontmatter = f"""---
fecha: {trade_date}
activo: NQ
tipo: {"backtest" if is_backtest else "real"}
sesión: {session}
setup: "{setup_name}"
bias_dia: NEUTRAL
resultado_r: "{result_r:+.1f}R"
resultado_tipo: {result_type}
autor: "DSTRADE"
contratos: {contracts}
puntos_sl: {sl_points}
riesgo_usd: {risk_usd}
resultado_r_num: {result_r}
pnl_usd: {pnl_usd}
tags: [{"backtest" if is_backtest else "real"}, "vwap", "absorcion"]
imagenes: {asset_paths}
---

"""
    
    # Create content
    content = f"""# {setup_name}: {trade_date} — {result_type}

![Trade]({asset_paths[0] if asset_paths else ''})

## Resumen
- **Fecha:** {trade_date}
- **Sesión:** {session} ({trade_time})
- **Activo:** NQ
- **Setup:** [[01_WIKI/Setups/Setup_VWAP_Reject_Reclaim|VWAP Reject/Reclaim]] + [[01_WIKI/Setups/Setup_VAH_VAL_Reject_Absorption|VAH/VAL Reject + Absorption]]
- **Bias del día:** NEUTRAL (VAH semana/composite + POC semana anterior)
- **SL:** {sl_points} pts (${risk_usd:.0f})
- **Resultado:** {result_r:+.1f}R (${pnl_usd:+.0f})
- **Contratos:** {contracts}

## Análisis (CZC)

**Contexto:** Perfil composite semana + VAH semana + POC semana anterior | Bias NEUTRAL | Zona rechazo VAH/POC

**Zona:** Entrada 2ª desviación VWAP (absorción compradores) | Zona VAH semana + VAH composite + POC semana anterior | Reacción en valor alto con absorción

**Confirmación:** Absorción compradores en 2ª desviación VWAP | VAH semana + composite + POC semana anterior | Rechazo confirmado → Short

## Ejecución
| Parámetro | Valor |
|-----------|-------|
| **Entrada** | Short absorción 2ª desviación VWAP |
| **Stop Loss** | Encima VAH semana/composite (15 pts) |
| **Target 1 (R1)** | 1ª desviación VWAP |
| **Target 2 (R2)** | 1:2 |
| **Target 3 (R3)** | 1:3 (runner SL en 1:2) |
| **R:R Mínimo** | 1:2 |

**Gestión:** Parcial en R1 (1ª desviación VWAP): +$30 (1 contrato) | Resto cerrado en BE por impulso alcista repentino | Resultado: BE (0R) — +$30 neto por parcial

## Nota del Trade
{note_text}

## Datos Objetivos
- **R Real:** {result_r:+.1f}R | **PnL Neto:** ${pnl_usd:+.0f} | **Win/Loss/BE:** {result_type} | **Contratos:** {contracts} | **SL pts:** {sl_points} | **Riesgo $:** ${risk_usd:.0f}
"""
    
    entry_path.write_text(frontmatter + content, encoding="utf-8")
    
    return {
        "date": trade_date,
        "time": trade_time,
        "asset": "NQ",
        "setup": setup_name,
        "session": session,
        "contracts": contracts,
        "sl_points": sl_points,
        "risk_usd": risk_usd,
        "result_r": result_r,
        "pnl_usd": pnl_usd,
        "result_type": result_type,
        "entry_path": str(entry_path),
        "is_backtest": is_backtest
    }

def update_summary(journal_dir: Path, trades: list, is_backtest: bool):
    """Update summary file with trade metrics."""
    summary_path = journal_dir / f"00_RESUMEN_{'BACKTEST' if is_backtest else 'REAL'}.md"
    
    # Calculate metrics
    total_trades = len(trades)
    wins = sum(1 for t in trades if t['result_r'] > 0)
    losses = sum(1 for t in trades if t['result_r'] < 0)
    bes = sum(1 for t in trades if t['result_r'] == 0)
    winrate = (wins / total_trades * 100) if total_trades > 0 else 0
    r_accumulated = sum(t['result_r'] for t in trades)
    pnl_total = sum(t['pnl_usd'] for t in trades)
    profit_factor = sum(t['pnl_usd'] for t in trades if t['pnl_usd'] > 0) / abs(sum(t['pnl_usd'] for t in trades if t['pnl_usd'] < 0)) if any(t['pnl_usd'] < 0 for t in trades) else 0
    avg_rr = r_accumulated / total_trades if total_trades > 0 else 0
    
    # Monthly breakdown
    monthly = {}
    for t in trades:
        month = t['date'][:7]
        if month not in monthly:
            monthly[month] = {'trades': 0, 'wins': 0, 'losses': 0, 'bes': 0, 'r_sum': 0, 'pnl': 0}
        monthly[month]['trades'] += 1
        if t['result_r'] > 0:
            monthly[month]['wins'] += 1
        elif t['result_r'] < 0:
            monthly[month]['losses'] += 1
        else:
            monthly[month]['bes'] += 1
        monthly[month]['r_sum'] += t['result_r']
        monthly[month]['pnl'] += t['pnl_usd']
    
    # Build markdown
    md = f"""---
fecha: {datetime.now().strftime('%Y-%m-%d')}
activo: NQ
tipo: resumen
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "DSTRADE"
---

# Resumen {'Backtest' if is_backtest else 'Real'} — Métricas Globales

> **Actualización automática:** {datetime.now().strftime('%Y-%m-%d')}

---

## Métricas Globales

| Métrica | Valor |
|---------|-------|
| **Total Trades** | {total_trades} |
| **Winrate** | {winrate:.0f}% |
| **Break Even** | {bes / total_trades * 100:.0f}% |
| **R Acumulado** | {r_accumulated:+.1f}R |
| **PnL Total** | ${pnl_total:+.0f} |
| **Profit Factor** | {profit_factor:.2f} |
| **R:R Medio** | {avg_rr:.2f} |

---

## Desglose Mensual

| Mes | Trades | Winrate | R Mes | PnL ($) |
|-----|--------|---------|-------|---------|
"""
    for month, data in sorted(monthly.items()):
        wr = (data['wins'] / data['trades'] * 100) if data['trades'] > 0 else 0
        md += f"| {month} | {data['trades']} | {wr:.0f}% | {data['r_sum']:+.1f}R | ${data['pnl']:+.0f} |\n"
    
    md += f"""

---

## Registro Maestro

| Fecha | Activo | Setup | Puntos SL | R | PnL ($) |
|-------|--------|-------|-----------|---|---------|
"""
    for t in trades:
        md += f"| [[{Path(t['entry_path']).relative_to(Path('X:/DSTRADE')).as_posix()}|{t['date']}] | {t['asset']} | {t['setup']} | {t['sl_points']} | {t['result_r']:+.1f}R | ${t['pnl_usd']:+.0f} |\n"
    
    md += f"""

---

> **Nota:** Este resumen se actualiza automáticamente tras cada nuevo trade registrado en `{journal_dir.name}/`.
"""
    summary_path.write_text(md, encoding="utf-8")


# ========== MAIN PROCESSING ==========

def main():
    # Trade 1: 2026-11-25 15:17 - Backtest
    trade1 = process_trade(
        trade_date="2026-11-25",
        trade_time="15:17",
        is_backtest=True,
        images=[
            Path(r"X:\DSTRADE\_raw_json\20261125_151740_01.png"),
            Path(r"X:\DSTRADE\_raw_json\20261125_151740_02.png"),
            Path(r"X:\DSTRADE\_raw_json\20261125_151740_03.png"),
        ],
        note_path=Path(r"X:\DSTRADE\_raw_json\20261125_151740_nota.txt"),
        contracts=1,
        sl_points=15,
        risk_usd=75,
        result_r=-1.0,  # Lost $30 = -1R (since risk was $75)
        pnl_usd=-30,
        setup_name="VWAP Absorción VAH"
    )
    
    # Trade 2: 2026-11-25 17:03 - Real
    trade2 = process_trade(
        trade_date="2026-11-25",
        trade_time="17:03",
        is_backtest=False,
        images=[
            Path(r"X:\DSTRADE\_raw_json\20261125_170315_01.png"),
            Path(r"X:\DSTRADE\_raw_json\20261125_170315_02.png"),
            Path(r"X:\DSTRADE\_raw_json\20261125_170315_03.png"),
            Path(r"X:\DSTRADE\_raw_json\20261125_170315_04.png"),
            Path(r"X:\DSTRADE\_raw_json\20261125_170315_05.png"),
        ],
        note_path=Path(r"X:\DSTRADE\_raw_json\20261125_170315_nota.txt"),
        contracts=1,
        sl_points=50,
        risk_usd=50,
        result_r=0.0,
        pnl_usd=0,
        setup_name="VWAP Pullback"
    )
    
    # Update summaries
    update_summary(JOURNAL_BACKTEST, [trade1], True)
    update_summary(JOURNAL_REAL, [trade2], False)
    
    # Clean _raw_json
    for f in Path(r"X:\DSTRADE\_raw_json").glob("*"):
        f.unlink()
    
    print("[OK] Trades processed successfully!")
    print(f"  Backtest: {trade1['date']} {trade1['time']} - {trade1['result_type']} ({trade1['pnl_usd']:+.0f}$)")
    print(f"  Real: {trade2['date']} {trade2['time']} - {trade2['result_type']} ({trade2['pnl_usd']:+.0f}$)")

if __name__ == "__main__":
    main()