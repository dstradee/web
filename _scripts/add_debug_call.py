with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the line with "errors, warnings, word_count = validate_episode(parsed_json)"
for i, line in enumerate(lines):
    if 'errors, warnings, word_count = validate_episode(parsed_json)' in line:
        print('Found at line', i+1)
        # Insert a print BEFORE this line
        lines.insert(i, '            print("DEBUG: CALLING validate_episode NOW", file=sys.stderr, flush=True)\n')
        break

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('Added print before validation call')