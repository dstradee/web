with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the line with "errors, warnings, word_count = validate_episode(parsed_json)"
for i, line in enumerate(lines):
    if 'errors, warnings, word_count = validate_episode(parsed_json)' in line:
        print(f'Found at line {i+1}')
        # Insert debug print BEFORE this line
        lines.insert(i, '            print("DEBUG: CALLING validate_episode", file=sys.stderr)\n')
        break

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('Debug print added before validation call')