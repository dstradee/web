with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove the debug print line that broke the try/except
content = content.replace('            print("DEBUG: CALLING validate_episode NOW", file=sys.stderr, flush=True)\n', '')

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Reverted debug print')