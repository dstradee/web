import os, sys, json, re, shutil, subprocess, glob, json, time
from pathlib import Path
from dotenv import load_dotenv
from whisper import WhisperModel
import requests
import numpy as np

# Configuración
def load_config():
    load_dotenv(r'X:\DSTRADE\.env')
    return {
        'free_llm_base': os.getenv('FREELLM_BASE_URL', 'http://127.0.0.1:31415/v1'),
        'free_llm_key': os.getenv('FREELLM_API_KEY', ''),
        'groq_key': os.getenv('GROQ_API_KEY', ''),
        'model': os.getenv('FREELLM_MODEL', 'auto')
    }

# Rutas
def setup_paths():
    raw = Path('_raw_reels')
    processed = raw / '_procesados'
    final = Path('_final_reels')
    tmp = raw / '_tmp'
    scripts = Path('_scripts')
    
    raw.mkdir(exist_ok=True)
    processed.mkdir(exist_ok=True)
    final.mkdir(exist_ok=True)
    tmp.mkdir(exist_ok=True)
    
    return raw, processed, final, tmp

# Escanear vídeos
def scan_videos(raw, processed):
    video_extensions = ['.mp4', '.mov', '.mkv']
    videos = []
    for ext in video_extensions:
        # Use proper glob pattern without escape sequences
        pattern = f'*{ext[1]}'
        for p in (raw / pattern).glob():
            if p.name.startswith('_') or (processed / p.name).exists():
                continue
            videos.append(p)
    return videos

# Limpar tmp
def clean_tmp(tmp):
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(exist_ok=True)

# Auto-editor trim
def trim_silence(input_path, output_path):
    try:
        subprocess.run(['auto-editor', str(input_path), '--margin', '0.12s', '-o', str(output_path), '--no-open'], check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Auto-editor failed: {e}")
        return False

# Transcripción
def transcribe_audio(input_path):
    try:
        model = WhisperModel('small', device='auto', compute_type='int8')
        result = model(input_path, language='es', word_timestamps=True, vad_filter=True)
        words = []
        for segment in result:
            for word in segment.word_timestamps:
                entry = {'word': word.word.strip(), 'start': float(word.start), 'end': float(word.end)}
                words.append(entry)
        
        return words
    except Exception as e:
        print(f"Whisper failed: {e}")
        return []

# LLM call
def call_llm(words, config):
    # Build compact prompt
    word_items = [f"{w['start']}-{w['end']}:{w['word']}" for w in words]
    prompt = f"""Tienes estas palabras con marcas de tiempo: {'; '.join(word_items)}

    Devuelve UNICAMENTE un JSON valido con estos campos:
    - segmentos_eliminar: array de [inicio, fin] para tomas falsas reales (hablante se traba, corta y repite)
    - zooms: array de 3-5 objetos con start,end para momentos clave de enfasis (1.5s a 3.0s cada uno)
    - palabras_destacadas: array de terminos tecnicos de Order Flow/trading presentes (minusculas)
    - copy_instagram: texto directo para traders de futuros/Order Flow, sin humo

    Si no hay tomas falsas, segmentos_eliminar = [].
    """
    
    headers = {'Content-Type': 'application/json'}
    if config['free_llm_key']:
        headers['Authorization'] = f"Bearer {config['free_llm_key']}"
    
    # Try Free LLM API
    try:
        response = requests.post(
            f"{config['free_llm_base']}/completions",
            json={'model': config['model'], 'prompt': prompt, 'max_tokens': 500},
            headers=headers,
            timeout=30
        )
        if response.status_code == 200:
            return response.json()
    except Exception:
        pass
    
    # Fallback to Groq
    if not config['groq_key']:
        raise Exception('No API key available')
    try:
        # List models
        models_resp = requests.get('https://api.groq.com/openai/v1/models', headers={'Authorization': f"Bearer {config['groq_key']}"})
        models = models_resp.json().get('data', [])
        model_name = None
        for m in models:
            if 'llama' in m['id'] or 'qwen' in m['id']:
                model_name = m['id']
                break
        if not model_name:
            model_name = models[0]['id'] if models else 'llama-3.3-70b-versatile'
        
        response = requests.post(
            'https://api.groq.com/openai/v1/chat/completions',
            json={'model': model_name, 'messages': [{'role': 'user', 'content': prompt}], 'max_tokens': 500},
            headers={'Authorization': f"Bearer {config['groq_key']}"},
            timeout=30
        )
        if response.status_code == 200:
            return response.json()['choices'][0]['message']['content']
    except Exception as e:
        raise Exception(f'LLM call failed: {e}')

# Parse LLM response
def parse_llm_response(response):
    if isinstance(response, str):
        try:
            return json.loads(response)
        except:
            return {}
    return response

# Filter institutional words
def filter_copy(text):
    text = re.sub(r'\b(institucional(es?|mente|es)\b', 'profesional\1', text, flags=re.IGNORECASE)
    return re.sub(r'\binstitucional\b', 'profesional', text, flags=re.IGNORECASE)

# Remove segments and recalculate timestamps
def remove_segments(video_path, segments, words, zooms):
    if not segments:
        return str(video_path), words, zooms
    
    # Sort segments by start time
    segments.sort(key=lambda x: x[0])
    
    # Calculate cumulative duration removed
    cum_removed = 0
    new_words = []
    new_zooms = []
    
    # Process words
    for w in words:
        keep = True
        for seg_start, seg_end in segments:
            if seg_start <= w['start'] and w['end'] <= seg_end:
                keep = False
                break
        if keep:
            # Adjust timestamps
            new_start = w['start']
            new_end = w['end']
            for seg_start, seg_end in segments:
                if seg_end < new_start:
                    continue
                if seg_start > new_end:
                    break
                # Overlap adjustment
                if seg_start < new_start:
                    new_start = max(new_start, seg_end)
                if seg_end > new_end:
                    new_end = min(new_end, seg_start)
            if new_end > new_start:
                new_words.append({'word': w['word'], 'start': new_start - cum_removed, 'end': new_end - cum_removed})
    
    # Process zooms
    for z in zooms:
        keep = True
        for seg_start, seg_end in segments:
            if seg_start <= z['start'] and z['end'] <= seg_end:
                keep = False
                break
        if keep:
            new_start = z['start']
            new_end = z['end']
            for seg_start, seg_end in segments:
                if seg_end < new_start:
                    continue
                if seg_start > new_end:
                    break
                new_start = max(new_start, seg_end)
                new_end = min(new_end, seg_start)
            if new_end > new_start:
                new_zooms.append({'start': new_start - cum_removed, 'end': new_end - cum_removed})
    
    # Create trimmed video
    output_path = video_path.parent / f"{video_path.stem}_CLEANED{video_path.suffix}"
    
    # FFmpeg trim
    cmd = ['ffmpeg', '-i', str(video_path)]
    for seg_start, seg_end in segments:
        if seg_end - seg_start > 0.05:
            cmd.extend(['-i', str(video_path), '-map', '0:v:0', '-map', '0:a:0', '-filter_complex', f"[0:v]trim={seg_start}:{seg_end},setpts=PTS-STARTPTS[trimmed];[0:a]atrim={seg_start}:{seg_end},asetpts=PTS-STARTPTS[trimmed_a];[trimmed][trimmed_a]concat=n=2:v=1:a=1[outv][outa]", '-map', '[outv]', '-map', '[outa]', str(output_path)])
            break
    
    if not any('-i' in c for c in cmd):
        # No segments to cut, just copy
        subprocess.run(['ffmpeg', '-i', str(video_path), '-c:v', 'copy', '-c:a', 'copy', str(output_path)], check=True)
    else:
        subprocess.run(cmd, check=True)
    
    return str(output_path), new_words, new_zooms

# Generate ASS subtitles
def generate_ass(words, output_path):
    ass_lines = [
        '[Script Info]',
        '; Format: ASS (Advanced SubStation Alpha)',
        f'; PlayResX: 1080',
        f'; PlayResY: 1920',
        '',
        '[V4+ Styles]',
        'Format: Name,Fontname,Fontsize,Bold,PrimaryColour,OutlineColour,BackColour,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding',
        'Style: Default,Montserrat,68,-1,&H00FFFFFF&, &H00261B15&, &H80261B15&,1,4,2,2,60,60,360,1',
        '',
        '[Events]',
        'Format: Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text'
    ]
    
    # Group words into blocks
    blocks = []
    current_block = []
    current_start = None
    
    for w in words:
        if not current_block:
            current_block.append(w)
            current_start = w['start']
        else:
            # Check gap
            if w['start'] - current_block[-1]['end'] > 0.35:
                blocks.append((current_start, current_block))
                current_block = [w]
                current_start = w['start']
            else:
                current_block.append(w)
    if current_block:
        blocks.append((current_start, current_block))
    
    # Create events
    for i, (start, block) in enumerate(blocks):
        # Limit to 2-3 words
        if len(block) > 3:
            block = block[:3]
        
        text = ' '.join(w['word'] for w in block)
        
        # Highlight if in DSTRADE keywords
        dst_keywords = {'order flow', 'delta', 'vwap'}
        highlight_words = [w['word'] for w in block if w['word'].lower() in dst_keywords]
        if highlight_words:
            parts = text.split()
            new_parts = []
            for p in parts:
                if p.lower() in dst_keywords:
                    new_parts.append(fr"{{\\c&H00476EE0&}}{p}{{\\\c&H00FFFFFF&}}")
                else:
                    new_parts.append(p)
            text = ' '.join(new_parts)
        
        start_time = f"{int(start)}:{int((start % 1) * 60):02d}:{int((start % 1 * 60) % 1 * 60):02d}.{int((start % 1 * 60 * 60) % 1 * 1000):03d}"
        end_time = f"{int(block[-1]['end'])}:{int((block[-1]['end'] % 1) * 60):02d}:{int((block[-1]['end'] % 1 * 60) % 1 * 60):02d}.{int((block[-1]['end'] % 1 * 60 * 60) % 1 * 1000):03d}"
        
        ass_lines.append(f'Dialogue: 0,{start_time},{end_time},Default,,60,60,0,{text}')
    
    ass_path = output_path.parent / f"{output_path.stem}_subs.ass"
    with open(ass_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(ass_lines))
    return ass_path

# Apply zoom effects
def apply_zoom(input_path, zooms, output_path):
    if not zooms:
        # Just copy
        subprocess.run(['ffmpeg', '-i', str(input_path), '-c:v', 'copy', '-c:a', 'copy', str(output_path)], check=True)
        return
    
    # Sort zooms by start time
    zooms.sort(key=lambda x: x['start'])
    
    # Build filter complex
    zoom_filters = []
    for i, z in enumerate(zooms):
        start, end = z['start'], z['end']
        duration = end - start
        # Smooth zoom in/out
        zoom_filter = f"[0:v]trim={start}:{end},setpts=PTS-STARTPTS,scale=w='1080*(1+0.08*((t-{start})/{duration}))':h='1920*(1+0.08*((t-{start})/{duration}))':eval=frame[zoom{i}],crop=1080:1920"
        zoom_filters.append(zoom_filter)
    
    # Build complex filter
    filter_complex = ' '.join(zoom_filters) + f"[zoom{i}]" if zoom_filters else "[0:v]"
    
    cmd = [
        'ffmpeg', '-i', str(input_path),
        '-vf', f"{filter_complex}scale=1080:1920:eval=frame,format=yuv420p",
        '-c:v', 'libx264', '-preset', 'fast', '-crf', '20',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
        '-vf', f"scale=1080:1920:eval=frame[final],format=yuv420p",
        str(output_path)
    ]
    
    subprocess.run(cmd, check=True)

# Main processing function
def process_video(video_path):
    raw, processed, final, tmp = setup_paths()
    clean_tmp(tmp)
    
    print(f"Processing: {video_path.name}")
    
    # Step 1: Trim silence
    trimmed_path = tmp / '01_trimmed.mp4'
    if not trim_silence(video_path, trimmed_path):
        return
    
    # Step 2: Transcribe
    words = transcribe_audio(trimmed_path)
    if not words:
        print("No transcription, skipping")
        shutil.rmtree(tmp)
        return
    
    # Step 3: LLM call
    config = load_config()
    try:
        llm_result = call_llm(words, config)
        parsed = parse_llm_response(llm_result)
    except Exception as e:
        print(f"LLM error: {e}")
        shutil.rmtree(tmp)
        return
    
    segments = parsed.get('segmentos_eliminar', [])
    zooms = parsed.get('zooms', [])
    dst_words = parsed.get('palabras_destacadas', [])
    copy_text = parsed.get('copy_instagram', '')
    
    # Filter institutional words
    copy_text = filter_copy(copy_text)
    
    # Step 4: Remove segments
    clean_video_path, new_words, new_zooms = remove_segments(trimmed_path, segments, words, zooms)
    
    # Step 5: Generate subtitles
    subs_path = generate_ass(new_words, clean_video_path)
    
    # Step 6: Apply zoom and render final
    final_video_path = final / f"{video_path.stem}_EDITADO.mp4"
    copy_path = final / f"{video_path.stem}_COPY.txt"
    
    apply_zoom(clean_video_path, new_zooms, final_video_path)
    
    # Add subtitles
    cmd = [
        'ffmpeg', '-i', str(final_video_path),
        '-vf', f"ass={str(subs_path)}",
        '-c:v', 'libx264', '-preset', 'fast', '-crf', '20',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
        final_video_path
    ]
    subprocess.run(cmd, check=True)
    
    # Save copy text
    with open(copy_path, 'w', encoding='utf-8') as f:
        f.write(copy_text)
    
    # Move original to processed
    processed_path = processed / video_path.name
    shutil.move(str(video_path), str(processed_path))
    
    print(f"Generated: {final_video_path.name}, {copy_path.name}")
    
    shutil.rmtree(tmp)

# Main entry
def main():
    raw, processed, final, tmp = setup_paths()
    videos = scan_videos(raw, processed)
    
    if not videos:
        print("No videos found")
        sys.exit(0)
    
    for video in videos:
        process_video(video)

if __name__ == '__main__':
    main()
