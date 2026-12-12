with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the line with "if not parsed_json:"
for i, line in enumerate(lines):
    if 'if not parsed_json:' in line and 'API no disponible' in lines[i+1] if i+1 < len(lines) else False:
        print(f'Found if not parsed_json at line {i+1}')
        # Insert debug print right after the if statement
        lines.insert(i+1, '            print("DEBUG: ENTERED if not parsed_json block", file=sys.stderr, flush=True)\n')
        break

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('Added debug print at start of fallback block')