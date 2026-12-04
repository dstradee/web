#!/usr/bin/env python3
"""
Parse Discord export JSON and create individual trade markdown files for Adrianus mentor trades.
"""

import json
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# Load the JSON
json_path = Path(r"X:\DSTRADE\_raw_json\[DiscordKit] ✍️journal-adrianus_La Mina_20261204_165129.json")
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

messages = data.get('messages', [])
output_dir = Path(r"X:\DSTRADE\03_TRADES_MENTOR")
output_dir.mkdir(exist_ok=True)

# Trade regex patterns
trade_header_pattern = re.compile(r'(\d{1,2}/\d{1,2}/\d{2,4})\s*[-·]\s*(\d+)?\s*TRADES?\s*[-·]\s*(\w+)', re.IGNORECASE)
spanish_date_pattern = re.compile(r'(Lunes|Martes|Mi[eé]rcoles|Jueves|Viernes|S[áa]bado|Domingo)\s+(\d{1,2}/\d{1,2}/\d{2,4})\s*[·\-]\s*(\w+)')

trade_keywords = ['CONTEXTO', 'ZONA', 'CONFIRMACIÓN', 'OPINIÓN', 'SETUP', 'TRADE']

def is_trade_message(content):
    if not content or len(content.strip()) < 50:
        return False
    content_upper = content.upper()
    matches = sum(1 for kw in trade_keywords if kw in content_upper)
    return matches >= 2

def parse_trade_date(content):
    m = spanish_date_pattern.search(content)
    if m:
        date_str = m.group(2)
        asset = m.group(3)
        return date_str, asset
    
    m = trade_header_pattern.search(content)
    if m:
        date_str = m.group(1)
        asset = m.group(3)
        return date_str, asset
    
    m = re.search(r'(\d{1,2}/\d{1,2}/\d{2,4})', content)
    if m:
        date_str = m.group(1)
        m2 = re.search(r'[-·]\s*(\w{2,3})\s*$', content.split('\n')[0]) or re.search(r'[-·]\s*(\w{2,3})\s*\n', content)
        asset = m2.group(1) if m2 else 'N/A'
        return date_str, asset
    
    return None, 'N/A'

def parse_trade_sections(content):
    sections = {
        'CONTEXTO': '',
        'ZONA': '',
        'CONFIRMACIÓN': '',
        'OPINIÓN': ''
    }
    
    lines = content.split('\n')
    current_section = None
    section_content = []
    
    for line in lines:
        line_stripped = line.strip()
        found_section = False
        for sec in sections.keys():
            if line_stripped.upper().startswith(sec + ':'):
                if current_section:
                    sections[current_section] = '\n'.join(section_content).strip()
                current_section = sec
                section_content = [line_stripped[len(sec)+1:].strip()] if len(line_stripped) > len(sec)+1 else []
                found_section = True
                break
        
        if not found_section and current_section:
            section_content.append(line)
    
    if current_section:
        sections[current_section] = '\n'.join(section_content).strip()
    
    return sections

def slugify(text):
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[-\s]+', '-', text)
    return text.strip('-').lower()[:50]

# Process all messages
trades = []
for msg in messages:
    content = msg.get('content', '')
    if is_trade_message(content):
        date_str, asset = parse_trade_date(content)
        if not date_str:
            ts = msg.get('timestamp', '')
            if ts:
                try:
                    dt = datetime.fromisoformat(ts.replace('Z', '+00:00'))
                    date_str = dt.strftime('%d/%m/%y')
                except:
                    date_str = 'unknown'
            else:
                date_str = 'unknown'
        
        sections = parse_trade_sections(content)
        
        trades.append({
            'date': date_str,
            'asset': asset,
            'content': content,
            'sections': sections,
            'timestamp': msg.get('timestamp', ''),
            'message_id': msg.get('id', ''),
            'attachments': msg.get('attachments', [])
        })

print(f"Found {len(trades)} trades")

# Count trades per date+asset for numbering
date_asset_counts = defaultdict(int)
for trade in trades:
    try:
        if '/' in trade['date']:
            parts = trade['date'].split('/')
            if len(parts[2]) == 2:
                year = '20' + parts[2]
            else:
                year = parts[2]
            month = parts[1].zfill(2)
            day = parts[0].zfill(2)
            date_iso = f"{year}-{month}-{day}"
        else:
            date_iso = trade['date'].replace('/', '-')
    except:
        date_iso = trade['date'].replace('/', '-')
    key = f"{date_iso}_{trade['asset']}"
    date_asset_counts[key] += 1

# Track current count for each key
current_counts = defaultdict(int)

# Create individual trade files
for i, trade in enumerate(trades):
    # Parse date for filename
    try:
        if '/' in trade['date']:
            parts = trade['date'].split('/')
            if len(parts[2]) == 2:
                year = '20' + parts[2]
            else:
                year = parts[2]
            month = parts[1].zfill(2)
            day = parts[0].zfill(2)
            date_iso = f"{year}-{month}-{day}"
        else:
            date_iso = trade['date'].replace('/', '-')
    except:
        date_iso = trade['date'].replace('/', '-')
    
    # Number the trade for this date+asset
    key = f"{date_iso}_{trade['asset']}"
    current_counts[key] += 1
    trade_num = current_counts[key]
    
    # Create slug for filename
    zone = trade['sections'].get('ZONA', '').strip()[:30]
    slug_base = f"{date_iso}_{trade['asset']}"
    if date_asset_counts[key] > 1:
        slug = f"{slug_base}_T{trade_num}"
    else:
        slug = slug_base
    
    # Frontmatter
    fm = {
        'fecha': date_iso,
        'activo': trade['asset'],
        'tipo': 'trade_mentor',
        'setup': trade['sections'].get('ZONA', '').strip()[:100],
        'bias_dia': 'N/A',
        'resultado_r': 'N/A',
        'autor': 'Mentor',
        'tags': ['mentor', 'adrianus', trade['asset'].lower()],
        'mensaje_original': trade['message_id']
    }
    
    # Build markdown
    md_lines = ['---']
    for k, v in fm.items():
        if isinstance(v, list):
            md_lines.append(f'{k}: {v}')
        else:
            md_lines.append(f'{k}: "{v}"')
    md_lines.append('---')
    md_lines.append('')
    md_lines.append(f"# Trade Mentor: {trade['asset']} - {trade['date']}")
    md_lines.append('')
    md_lines.append(f"> **{trade['sections'].get('CONTEXTO', '').strip()[:200]}...**")
    md_lines.append('')
    
    # Descripción literal
    md_lines.append('## Descripción del trade')
    md_lines.append(trade['content'].strip())
    md_lines.append('')
    
    # Datos y Estructura Técnica
    md_lines.append('## Datos y Estructura Técnica')
    for sec_name in ['CONTEXTO', 'ZONA', 'CONFIRMACIÓN', 'OPINIÓN']:
        sec_content = trade['sections'].get(sec_name, '').strip()
        if sec_content:
            md_lines.append(f'### {sec_name}')
            md_lines.append(sec_content)
            md_lines.append('')
    
    # Capturas
    if trade['attachments']:
        md_lines.append('## Capturas')
        for att in trade['attachments']:
            if 'image' in att.get('fileName', '').lower() or 'png' in att.get('fileName', '').lower():
                md_lines.append(f'![{att["fileName"]}]({att["url"]})')
        md_lines.append('')
    
    # Save file
    filename = output_dir / f"{slug_base}_T{trade_num}.md" if date_asset_counts[key] > 1 else output_dir / f"{slug_base}.md"
    filename.write_text('\n'.join(md_lines), encoding='utf-8')
    print(f"Created: {filename.name}")

print("Done!")