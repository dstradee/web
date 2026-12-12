with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the line with "Episodio de respaldo generado localmente"
for i, line in enumerate(lines):
    if 'Episodio de respaldo generado localmente' in line:
        print(f'Found at line {i+1}')
        # Insert debug print right after this line
        lines.insert(i+1, '            print("DEBUG: After fallback generation", file=sys.stderr)\n')
        break

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('Debug print added after fallback generation')