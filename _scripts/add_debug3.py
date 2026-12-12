with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the line with "Validar también en modo fallback"
for i, line in enumerate(lines):
    if 'Validar también en modo fallback' in line or 'Validar también en modo fallback' in line:
        print('Found at line', i+1)
        # Insert debug print after the comment line
        lines.insert(i+1, '            print("DEBUG: About to call validate_episode", file=sys.stderr)\n')
        break

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('Debug print added before validation call')