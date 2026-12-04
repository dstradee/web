#!/usr/bin/env python3
"""
Update the Template_Trade_Mentor.md index with all mentor trades.
"""

from pathlib import Path
import glob

# Get all trade files
trade_dir = Path(r"X:\DSTRADE\03_TRADES_MENTOR")
trade_files = sorted(glob.glob(str(trade_dir / "2026-*.md")))

# Parse trade info from files
trades = []
for f in trade_files:
    path = Path(f)
    name = path.stem
    # Parse: 2026-10-07_NQ or 2026-10-16_ES_T1
    parts = name.split('_')
    if len(parts) >= 2:
        date = parts[0]
        asset = parts[1]
        trade_num = parts[2] if len(parts) > 2 else ''
    else:
        date = name
        asset = 'N/A'
        trade_num = ''
    
    # Read file to get setup and bias
    try:
        with open(f, 'r', encoding='utf-8') as fp:
            content = fp.read()
        # Extract setup from frontmatter or sections
        setup = ''
        if 'setup:' in content:
            for line in content.split('\n'):
                if line.strip().startswith('setup:'):
                    setup = line.split(':', 1)[1].strip().strip('"')
                    break
        if not setup:
            # Try to get from ZONA section
            for line in content.split('\n'):
                if '### ZONA' in line:
                    idx = content.find('### ZONA')
                    if idx >= 0:
                        section = content[idx+9:content.find('\n###', idx+9)]
                        setup = section.strip()[:100]
                        break
    except:
        setup = ''
        asset = 'ES'
    
    trades.append({
        'date': date,
        'asset': asset,
        'trade_num': trade_num,
        'setup': setup or 'Ver trade',
        'bias': 'N/A',
        'file': f"03_TRADES_MENTOR/{Path(f).name}"
    })

# Sort by date
trades.sort(key=lambda x: x['date'])

# Build markdown table
table_lines = []
table_lines.append('| Fecha | Activo | Setup | Bias | R Planificado | R Real | Resultado | Sesión | Enlace |')
table_lines.append('|---|---|---|---|---|---|---|---|---|')

for t in trades:
    date_display = t['date']
    if t['trade_num']:
        date_display += f" ({t['trade_num']})"
    
    setup_display = t['setup'][:50] if t['setup'] else 'Ver trade'
    enlace = f"[{t['file']}]({t['file']})"
    
    table_lines.append(f"| {date_display} | {t['asset']} | {setup_display} | {t['bias']} | - | - | - | NY | {enlace} |")

# Read template
template_path = Path(r"X:\DSTRADE\03_TRADES_MENTOR\Template_Trade_Mentor.md")
with open(template_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the index section
import re
# Find the index section and replace it
new_index = '\n'.join(table_lines)
# Replace from "## Índice de Trades Mentor" to the end of the code block
pattern = r'(## Índice de Trades Mentor\s*```yaml\s*---\s*[\s\S]*?```)'
replacement = f'''## Índice de Trades Mentor
```yaml
---
fecha: 2026-12-04
activo: NQ
tipo: indice
---

# Índice de Trades Mentor — Adrianus

{new_index}
```'''

new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

# Write back
with open(template_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f"Updated index with {len(trades)} trades")