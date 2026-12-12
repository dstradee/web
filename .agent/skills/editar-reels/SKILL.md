**Trigger:** Cuando el usuario pida "edita los vídeos", "edita los reels", "procesa _raw_reels" o similar.

**Regla de Oro (0 tokens):** PROHIBIDO analizar vídeos, leer transcripciones, redactar copies en el chat o ejecutar comandos `ffmpeg` manuales.

**Acción única:** Ejecutar `python _scripts/editar_reel.py` en PowerShell y devolver únicamente la lista de archivos generados en `_final_reels/` junto con el texto de sus `_COPY.txt`.