with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the validate_episode function definition
for i, line in enumerate(lines):
    if 'def validate_episode(' in line:
        print(f'Found validate_episode at line {i+1}')
        # Insert debug print at the start of the function
        lines.insert(i+1, '    print(">>> VALIDATE_EPISODE ENTRY <<<", file=sys.stderr, flush=True)\n')
        break

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('Added debug print at validate_episode entry')