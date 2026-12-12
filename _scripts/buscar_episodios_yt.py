import argparse
import os
import sys
import json
import re
import subprocess
import time
from datetime import datetime
from pathlib import Path

# Rutas fijas
BASE_DIR = Path(r"X:\DSTRADE")
SCRIPTS_DIR = BASE_DIR / "_scripts"
PLANTILLA_DIR = BASE_DIR / "_plantilla_yt"
EPISODIOS_DIR = PLANTILLA_DIR / "episodios"
HISTORIAL_DIR = PLANTILLA_DIR / "historial"
GENERADOR_PATH = SCRIPTS_DIR / "generar_episodio_yt.py"

# Palabras clave priorizadas para Order Flow
PALABRAS_CLAVE = [
    "order flow trading",
    "footprint chart",
    "volume profile",
    "market depth",
    "delta trading",
    "liquidity trading",
    "absorption trading",
    "order book",
    "price discovery",
]

CANALES_PREFERIDOS = [
    "DSTRADE", "TradingWithPython", "Steven Machin", "ForexGump",
    "E-mini trader", "Jake Morrison", "David Joney", "Figment Capital",
    "Warrior Trading", "SMB Capital", "Real Life Trading", "The Trading Channel"
]

# Configuración
MAX_VIDEOS_POR_BUSQUEDA = 15
TIMEOUT_YT_DLP = 180
MAX_VIDEOS_ANALIZAR = 30
MAX_TRANSCRIPT_CHARS = 15000  # Límite para contexto FreeLLMAPI

class YouTubeEpisodeFinder:
    def __init__(self, semana: str = None, output_dir: Path = None, force: bool = False, verbose: bool = False):
        self.verbose = verbose
        self.force = force
        self.semana = semana or self.get_current_week()
        self.output_dir = output_dir or EPISODIOS_DIR
        self.videos_data = []
        self.selected_topics = []
        self.generated_episodes = []
        
        # Crear directorios necesarios
        self.output_dir.mkdir(parents=True, exist_ok=True)
        HISTORIAL_DIR.mkdir(parents=True, exist_ok=True)
        
    def get_current_week(self) -> str:
        """Devuelve la semana actual en formato YYYY-WNN"""
        hoy = datetime.now()
        year, week, _ = hoy.isocalendar()
        return f"{year}-W{week:02d}"
    
    def check_yt_dlp(self) -> str:
        """Verifica si yt-dlp está disponible, descarga si no"""
        # Intentar yt-dlp en PATH
        try:
            result = subprocess.run(["yt-dlp", "--version"], capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                if self.verbose:
                    print(f"[OK] yt-dlp encontrado en PATH: {result.stdout.strip()}")
                return "yt-dlp"
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        
        # Intentar en directorio de scripts
        local_yt_dlp = SCRIPTS_DIR / "yt-dlp.exe"
        if local_yt_dlp.exists():
            if self.verbose:
                print(f"[OK] yt-dlp encontrado localmente: {local_yt_dlp}")
            return str(local_yt_dlp)
        
        # Descargar yt-dlp usando pip (método ligero)
        print("[WARN] yt-dlp no encontrado. Instalando localmente...")
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", "--target", str(SCRIPTS_DIR / "yt_dlp_lib"), "yt-dlp"],
                capture_output=True, text=True, timeout=120
            )
            if result.returncode == 0:
                # Buscar el ejecutable instalado
                for exe in (SCRIPTS_DIR / "yt_dlp_lib").rglob("yt-dlp*"):
                    if exe.suffix in [".exe", ""] and exe.is_file():
                        if self.verbose:
                            print(f"[OK] yt-dlp instalado en: {exe}")
                        return str(exe)
        except Exception as e:
            print(f"[ERROR] Error instalando yt-dlp: {e}")
        
        print("[ERROR] No se pudo obtener yt-dlp. Instale manualmente: pip install yt-dlp")
        sys.exit(1)
    
    def search_youtube(self, yt_dlp_cmd: str, query: str, max_results: int) -> list:
        """Busca en YouTube usando yt-dlp con salida JSON"""
        videos = []
        
        # Usar yt-dlp para buscar y obtener JSON
        cmd = [
            yt_dlp_cmd,
            "--no-warnings",
            "--flat-playlist",
            "--print-json",
            f"ytsearch{max_results}:{query}",
        ]
        
        if self.verbose:
            print(f"  Ejecutando: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT_YT_DLP)
            
            if result.returncode != 0:
                if self.verbose:
                    print(f"  Error yt-dlp: {result.stderr[:200]}")
                return []
            
            for line in result.stdout.strip().split('\n'):
                if not line.strip():
                    continue
                try:
                    data = json.loads(line)
                    # Filtrar solo entradas de video
                    if data.get('_type') == 'url' or data.get('ie_key') == 'Youtube':
                        videos.append({
                            'id': data.get('id', ''),
                            'titulo': data.get('title', ''),
                            'canal': data.get('uploader', data.get('channel', '')),
                            'url': data.get('webpage_url', f"https://youtube.com/watch?v={data.get('id', '')}"),
                            'views': data.get('view_count', 0) or 0,
                            'fecha': data.get('upload_date', ''),
                            'duracion': data.get('duration_string', data.get('duration', '')),
                            'descripcion': data.get('description', '')[:500] if data.get('description') else '',
                            'score_educativo': 0,
                            'relevancia_orderflow': 0,
                        })
                except json.JSONDecodeError:
                    continue
                    
        except subprocess.TimeoutExpired:
            if self.verbose:
                print(f"  Timeout en búsqueda: {query}")
        except Exception as e:
            if self.verbose:
                print(f"  Error en búsqueda: {e}")
        
        return videos
    
    def get_video_details(self, yt_dlp_cmd: str, video_url: str) -> dict:
        """Obtiene metadatos completos de un video específico"""
        cmd = [
            yt_dlp_cmd,
            "--no-warnings",
            "--print-json",
            "--skip-download",
            video_url
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT_YT_DLP)
            if result.returncode == 0:
                data = json.loads(result.stdout.strip().split('\n')[-1])
                return data
        except Exception:
            pass
        return {}
    
    def download_subtitles(self, yt_dlp_cmd: str, video_url: str, video_id: str) -> dict:
        """
        Descarga subtítulos (manuales y automáticos) en español e inglés.
        Retorna dict con: {'manual_es': text, 'manual_en': text, 'auto_es': text, 'auto_en': text, 'available_langs': []}
        """
        temp_dir = SCRIPTS_DIR / "temp_subs"
        temp_dir.mkdir(exist_ok=True)
        
        subtitle_data = {
            'manual_es': '',
            'manual_en': '',
            'auto_es': '',
            'auto_en': '',
            'available_langs': [],
            'has_manual': False,
            'has_auto': False,
            'download_error': None,
            'download_attempted': False
        }
        
        # Opciones correctas de yt-dlp: --write-subs, --write-auto-subs, --sub-langs, --sub-format
        # --sub-langs es.*,en.* para incluir variantes regionales
        cmd = [
            yt_dlp_cmd,
            "--no-warnings",
            "--write-subs",
            "--write-auto-subs",
            "--sub-langs", "es.*,en.*",
            "--sub-format", "vtt",
            "--skip-download",
            "-o", str(temp_dir / "%(id)s.%(ext)s"),
            video_url
        ]
        
        try:
            if self.verbose:
                print(f"    Descargando subtítulos para {video_id}...")
            subtitle_data['download_attempted'] = True
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT_YT_DLP)
            
            if result.returncode == 0:
                # Leer archivos VTT generados
                vtt_files = list(temp_dir.glob(f"{video_id}*.vtt"))
                if not vtt_files:
                    subtitle_data['download_error'] = "No VTT files generated (no subtitles available)"
                    if self.verbose:
                        print(f"    No se generaron archivos VTT - video sin subtítulos")
                else:
                    for vtt_file in vtt_files:
                        # Extraer idioma del nombre: video_id.es.vtt, video_id.en-US.vtt, video_id.es.auto.vtt
                        stem = vtt_file.stem  # e.g., "video_id.es" or "video_id.es.auto"
                        parts = stem.split('.')
                        if len(parts) >= 2:
                            lang = parts[-1]  # último componente: es, en-US, es.auto, etc.
                            # Determinar si es auto por sufijo .auto
                            is_auto = parts[-1].endswith('.auto') or (len(parts) >= 3 and parts[-1] == 'auto')
                            lang_code = parts[-2] if is_auto else parts[-1]
                        else:
                            lang = 'unknown'
                            lang_code = 'unknown'
                            is_auto = False
                        
                        subtitle_data['available_langs'].append(lang)
                        
                        text = self.parse_vtt(vtt_file)
                        if not text:
                            continue
                        
                        # Clasificar por tipo (manual/auto) y idioma base
                        base_lang = lang_code.split('-')[0].lower()  # es, en
                        if is_auto:
                            if base_lang == 'es':
                                subtitle_data['auto_es'] = text
                                subtitle_data['has_auto'] = True
                            elif base_lang == 'en':
                                subtitle_data['auto_en'] = text
                                subtitle_data['has_auto'] = True
                        else:
                            if base_lang == 'es':
                                subtitle_data['manual_es'] = text
                                subtitle_data['has_manual'] = True
                            elif base_lang == 'en':
                                subtitle_data['manual_en'] = text
                                subtitle_data['has_manual'] = True
            
            elif result.returncode != 0:
                # Error real en la descarga
                error_msg = result.stderr.strip()[:500] if result.stderr else "Error desconocido"
                subtitle_data['download_error'] = error_msg
                if self.verbose:
                    print(f"    Error yt-dlp (subs): {error_msg}")
                # Detectar HTTP 429 específicamente
                if "429" in error_msg or "Too Many Requests" in error_msg:
                    subtitle_data['download_error'] = f"HTTP 429 (Rate Limited): {error_msg}"
                    if self.verbose:
                        print(f"    [RATE LIMIT] YouTube bloqueó la descarga - reintentar más tarde")
        
        except subprocess.TimeoutExpired:
            subtitle_data['download_error'] = "Timeout"
            if self.verbose:
                print(f"    Timeout descargando subtítulos")
        except Exception as e:
            subtitle_data['download_error'] = str(e)[:200]
            if self.verbose:
                print(f"    Excepción descargando subtítulos: {e}")
        finally:
            # Limpiar archivos temporales
            for f in temp_dir.glob(f"{video_id}*"):
                try:
                    f.unlink()
                except:
                    pass
        
        return subtitle_data
    
    def parse_vtt(self, vtt_path: Path) -> str:
        """Parsea archivo VTT y extrae solo el texto limpio"""
        try:
            content = vtt_path.read_text(encoding='utf-8')
            lines = content.split('\n')
            text_lines = []
            
            for line in lines:
                line = line.strip()
                # Saltar cabeceras, timestamps y líneas vacías
                if not line or line.startswith('WEBVTT') or line.startswith('NOTE') or '-->' in line:
                    continue
                # Saltar numeración de cues
                if re.match(r'^\d+$', line):
                    continue
                # Limpiar tags VTT como <c>, <00:00:00.000>, etc.
                clean = re.sub(r'<[^>]+>', '', line)
                clean = re.sub(r'\{[^}]+\}', '', clean)
                if clean:
                    text_lines.append(clean)
            
            return ' '.join(text_lines)
        except Exception:
            return ''
    
    def get_best_transcript(self, subtitle_data: dict) -> tuple:
        """
        Retorna (texto_transcripcion, fuente) priorizando:
        1. Manual español
        2. Manual inglés
        3. Auto español
        4. Auto inglés
        """
        for key, source in [
            ('manual_es', 'manual_es'),
            ('manual_en', 'manual_en'),
            ('auto_es', 'auto_es'),
            ('auto_en', 'auto_en'),
        ]:
            text = subtitle_data.get(key, '')
            if text and len(text.strip()) > 100:  # Mínimo 100 chars para ser útil
                # Truncar si es muy largo
                if len(text) > MAX_TRANSCRIPT_CHARS:
                    text = text[:MAX_TRANSCRIPT_CHARS] + "... [truncado]"
                return text, source
        # No hay transcripción usable - proporcionar información de diagnóstico
        error_info = subtitle_data.get('download_error')
        attempted = subtitle_data.get('download_attempted', False)
        if error_info:
            return '', f'error:{error_info}'
        elif not attempted:
            return '', 'not_attempted'
        else:
            return '', 'no_subtitles_available'
    
    def research_video(self, yt_dlp_cmd: str, video: dict) -> dict:
        """Investiga a fondo un video seleccionado: metadatos + subtítulos"""
        video_id = video.get('id', '')
        video_url = video.get('url', '')
        
        if self.verbose:
            safe_titulo = self._sanitize(video.get('titulo', '')[:60])
            print(f"  Investigando: {safe_titulo}")
        
        # 1. Metadatos completos
        details = self.get_video_details(yt_dlp_cmd, video_url)
        
        # 2. Subtítulos
        subtitle_data = self.download_subtitles(yt_dlp_cmd, video_url, video_id)
        transcript_text, transcript_source = self.get_best_transcript(subtitle_data)
        
        safe_titulo = self._sanitize(video.get('titulo', ''))
        
        # 3. Combinar investigación
        research = {
            'video_id': video_id,
            'titulo': video.get('titulo', ''),
            'canal': video.get('canal', ''),
            'url': video_url,
            'fecha': video.get('fecha', ''),
            'duracion': video.get('duracion', ''),
            'views': video.get('views', 0),
            'descripcion': details.get('description', video.get('descripcion', '')),
            'like_count': details.get('like_count', 0),
            'channel_followers': details.get('channel_follower_count', 0),
            'tags': details.get('tags', []),
            'categories': details.get('categories', []),
            # Subtítulos
            'has_manual_subs': subtitle_data.get('has_manual', False),
            'has_auto_subs': subtitle_data.get('has_auto', False),
            'available_langs': subtitle_data.get('available_langs', []),
            'transcript_source': transcript_source,
            'transcript_text': transcript_text,
            'transcript_chars': len(transcript_text),
        }
        
        if self.verbose:
            if transcript_text:
                print(f"    [OK] Transcripción ({transcript_source}): {len(transcript_text)} chars")
            else:
                print(f"    [WARN] Sin transcripción usable (manual: {subtitle_data['has_manual']}, auto: {subtitle_data['has_auto']})")
        
        return research
    
    def create_research_context(self, research: dict) -> str:
        """Crea contexto de investigación limitado para FreeLLMAPI"""
        parts = [
            f"FUENTE DE INVESTIGACIÓN:",
            f"Título: {research['titulo']}",
            f"Canal: {research['canal']}",
            f"URL: {research['url']}",
            f"Fecha: {research['fecha']}",
            f"Duración: {research['duracion']}",
            f"Visualizaciones: {research['views']:,}",
            f"Likes: {research['like_count']:,}",
        ]
        
        if research['descripcion']:
            desc = research['descripcion'][:500]
            parts.append(f"\nDESCRIPCIÓN: {desc}")
        
        if research['tags']:
            tags = [t for t in research['tags'] if len(t) > 2][:20]
            parts.append(f"\nTAGS: {', '.join(tags)}")
        
        if research['transcript_text']:
            parts.append(f"\nTRANSCRIPCIÓN ({research['transcript_source']}, {research['transcript_chars']} chars) - FUENTE PRINCIPAL:")
            parts.append(research['transcript_text'])
            parts.append(f"\n--- INSTRUCCIÓN: Usa esta transcripción como BASE PRINCIPAL. Extrae ideas, razonamientos, ejemplos y conclusiones del creador. Reorganiza para clase educativa coherente. Conserva ~60% del contenido relevante. Redacta con palabras propias. ---")
        else:
            source = research.get('transcript_source', 'none')
            parts.append(f"\nSIN TRANSCRIPCIÓN DISPONIBLE (fuente: {source})")
            parts.append(f"Subtítulos manuales: {'Sí' if research['has_manual_subs'] else 'No'}")
            parts.append(f"Subtítulos automáticos: {'Sí' if research['has_auto_subs'] else 'No'}")
            parts.append(f"Idiomas disponibles: {', '.join(research['available_langs']) if research['available_langs'] else 'Ninguno'}")
            if 'download_error' in research and research.get('download_error'):
                parts.append(f"Error de descarga: {research.get('download_error')}")
            parts.append(f"\n--- INSTRUCCIÓN: NO hay transcripción del video original. NO inventes contenido ni se lo atribuyas al autor. Genera una clase independiente SOLO si la investigación disponible (descripción, tags, metadatos) proporciona información suficiente y fiable. Indica claramente cuando el contenido es desarrollo propio. ---")
        
        return '\n'.join(parts)
    
    def calculate_scores(self, video: dict, video_details: dict = None) -> dict:
        """Calcula score educativo y relevancia Order Flow basado en datos reales"""
        video = video.copy()
        
        views = video.get('views', 0) or 0
        likes = video_details.get('like_count', 0) if video_details else 0
        title = video.get('titulo', '').lower()
        desc = video.get('descripcion', '').lower() if video.get('descripcion') else ''
        canal = video.get('canal', '').lower()
        
        score = 50
        
        if views > 0:
            import math
            score += min(20, int(math.log10(max(views, 1)) * 5))
        
        if views > 100 and likes > 0:
            ratio = likes / views
            score += min(15, int(ratio * 1000))
        
        if any(c.lower() in canal for c in CANALES_PREFERIDOS):
            score += 15
        
        relevancia = 0
        keywords_of = [
            'order flow', 'footprint', 'volume profile', 'market depth',
            'delta', 'liquidity', 'absorption', 'order book',
            'price action', 'candle', 'imbalance', 'stacked imbalance',
            'poc', 'vah', 'val', 'lvn', 'hvn',
            'trading strategy', 'market profile', 'auction theory'
        ]
        
        text = f"{title} {desc}"
        for kw in keywords_of:
            if kw in text:
                relevancia += 10
        
        duracion = video.get('duracion', '')
        if duracion:
            try:
                parts = duracion.split(':')
                if len(parts) >= 2:
                    mins = int(parts[-2]) if len(parts) > 2 else int(parts[0])
                    if 10 <= mins <= 60:
                        relevancia += 5
                        score += 5
            except:
                pass
        
        video['score_educativo'] = min(100, max(0, score))
        video['relevancia_orderflow'] = min(100, max(0, relevancia))
        
        return video
    
    def load_existing_episodes(self) -> list:
        """Carga episodios ya generados para evitar duplicados (solo últimas 4 semanas)"""
        existentes = []
        if not EPISODIOS_DIR.exists():
            return existentes
        
        # Filtrar solo carpetas con formato de semana válido (YYYY-WNN_EpN_*)
        import re
        week_pattern = re.compile(r'^\d{4}-W\d{2}_Ep\d+_')
        
        for folder in EPISODIOS_DIR.iterdir():
            if not folder.is_dir():
                continue
            # Solo considerar episodios con formato de semana válido
            if not week_pattern.match(folder.name):
                if self.verbose:
                    print(f"  Ignorando carpeta sin formato semana: {folder.name}")
                continue
                
            episodio_js = folder / "episodio_actual.js"
            if episodio_js.exists():
                try:
                    with open(episodio_js, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if 'window.EPISODIO_EXTERNO' in content:
                            json_start = content.find('{')
                            json_end = content.rfind('}') + 1
                            if json_start >= 0 and json_end > json_start:
                                data = json.loads(content[json_start:json_end])
                                existentes.append({
                                    'nombre': folder.name,
                                    'titulo': data.get('titulo', '').lower(),
                                    'semana': data.get('semana', folder.name),
                                })
                except Exception:
                    pass
        return existentes
    
    def is_duplicate_topic(self, titulo: str, existentes: list) -> bool:
        """Verifica si un tema es duplicado reciente (incluye detección cross-language ES/EN)"""
        titulo_lower = titulo.lower()
        new_keywords = set(re.findall(r'\b\w{4,}\b', titulo_lower))
        
        # Mapeo de términos clave Order Flow EN -> ES para detección cross-language
        of_terms_es = {
            'order flow': 'order flow',
            'footprint': 'footprint',
            'volume profile': 'perfil volumen',
            'market depth': 'profundidad mercado',
            'delta': 'delta',
            'liquidity': 'liquidez',
            'absorption': 'absorcion',
            'order book': 'order book',
            'price discovery': 'price discovery',
            'stacked imbalance': 'desequilibrios apilados',
            'imbalance': 'desequilibrio',
            'poc': 'poc',
            'vah': 'vah',
            'val': 'val',
            'lvn': 'lvn',
            'hvn': 'hvn',
            'cvd': 'cvd',
            'vwap': 'vwap',
            'tpo': 'tpo',
            'single prints': 'single prints',
            'failed auction': 'failed auction',
            'exhaustion': 'agotamiento',
            'liquidity sweep': 'liquidity sweep',
            'smart money': 'smart money',
            'market maker': 'market maker',
        }
        
        # Normalizar título nuevo: traducir términos EN a ES para comparación
        titulo_normalized = titulo_lower
        for en_term, es_term in of_terms_es.items():
            if en_term in titulo_normalized:
                titulo_normalized = titulo_normalized.replace(en_term, es_term)
        
        new_keywords_norm = set(re.findall(r'\b\w{4,}\b', titulo_normalized))
        
        for ep in existentes:
            old_titulo = ep['titulo'].lower()
            # Normalizar título existente también
            old_normalized = old_titulo
            for en_term, es_term in of_terms_es.items():
                if en_term in old_normalized:
                    old_normalized = old_normalized.replace(en_term, es_term)
            
            old_keywords = set(re.findall(r'\b\w{4,}\b', old_normalized))
            
            if new_keywords_norm and old_keywords:
                overlap = len(new_keywords_norm & old_keywords) / len(new_keywords_norm | old_keywords)
                # Umbral más estricto para evitar falsos positivos, pero captura términos OF clave
                if overlap > 0.5:
                    return True
                
                # Verificación adicional: si comparten 2+ términos OF específicos, es duplicado
                of_keywords_new = {k for k in new_keywords_norm if k in of_terms_es.values() or k in of_terms_es.keys()}
                of_keywords_old = {k for k in old_keywords if k in of_terms_es.values() or k in of_terms_es.keys()}
                if len(of_keywords_new & of_keywords_old) >= 2:
                    return True
                    
        return False
    
    def _sanitize(self, text: str) -> str:
        """Elimina caracteres no compatibles con cp1252 (emojis, etc.)"""
        return text.encode('cp1252', errors='ignore').decode('cp1252')
    
    def select_topics(self, videos: list, existentes: list) -> list:
        """Selecciona los 2 mejores temas distintos"""
        # Umbral OF reducido a 20 para permitir más candidatos cuando los top están en historial
        videos = [v for v in videos if v.get('score_educativo', 0) >= 40 and v.get('relevancia_orderflow', 0) >= 20]
        videos.sort(key=lambda v: (v.get('score_educativo', 0) + v.get('relevancia_orderflow', 0)), reverse=True)
        
        selected = []
        for video in videos:
            if len(selected) >= 2:
                break
            
            titulo = video.get('titulo', '')
            if not titulo:
                continue
            
            if self.is_duplicate_topic(titulo, existentes):
                if self.verbose:
                    print(f"  Saltando duplicado: {self._sanitize(titulo)}")
                continue
            
            is_distinct = True
            for sel in selected:
                if self.is_duplicate_topic(titulo, [{'titulo': sel['titulo']}]):
                    is_distinct = False
                    break
            
            if is_distinct:
                selected.append(video)
                if self.verbose:
                    print(f"  Seleccionado: {self._sanitize(titulo)} (Score: {video['score_educativo']}, OF: {video['relevancia_orderflow']})")
        
        return selected
    
    def generate_episode(self, video: dict, research: dict, index: int) -> dict:
        """Genera un episodio usando el generador existente con contexto de investigación"""
        safe_title = re.sub(r'[^\w\s-]', '', video['titulo'])
        safe_title = re.sub(r'[\s]+', '_', safe_title)[:50]
        folder_name = f"{self.semana}_Ep{index}_{safe_title}"
        episode_dir = self.output_dir / folder_name
        
        if episode_dir.exists() and not self.force:
            if self.verbose:
                print(f"  Carpeta ya existe: {folder_name}")
            return None
        
        episode_dir.mkdir(parents=True, exist_ok=True)
        
        # Crear archivo de contexto de investigación
        research_file = episode_dir / "investigacion.md"
        context = self.create_research_context(research)
        research_file.write_text(context, encoding='utf-8')
        
        # Llamar al generador existente con --archivo
        tema = video['titulo']
        cmd = [
            sys.executable,
            str(GENERADOR_PATH),
            "--tema", tema,
            "--archivo", str(research_file),
            "--nombre", folder_name
        ]
        if self.force:
            cmd.append("--force")
        
        if self.verbose:
            print(f"  Generando: {' '.join(cmd[:4])} --archivo {research_file.name} --nombre {folder_name}")
        
        try:
            # Pasar variables de entorno (incluyendo FREELLM_API_KEY)
            env = os.environ.copy()
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=180, env=env)
            if self.verbose:
                print(f"  Generator stdout: {result.stdout[:200]}")
                print(f"  Generator stderr: {result.stderr[:200]}")
            if result.returncode == 0:
                episodio_js = episode_dir / "episodio_actual.js"
                guion = ""
                if episodio_js.exists():
                    with open(episodio_js, 'r', encoding='utf-8') as f:
                        content = f.read()
                        match = re.search(r'window\.EPISODIO_EXTERNO\s*=\s*(\{.*?\});', content, re.DOTALL)
                        if match:
                            ep_data = json.loads(match.group(1))
                            slides = ep_data.get('diapositivas', [])
                            if slides:
                                guion = slides[0].get('guion_teleprompter', '')
                
                return {
                    'nombre': folder_name,
                    'titulo': video['titulo'],
                    'canal': video.get('canal', ''),
                    'url': video.get('url', ''),
                    'fecha': video.get('fecha', ''),
                    'duracion': video.get('duracion', ''),
                    'views': video.get('views', 0),
                    'score_educativo': video.get('score_educativo', 0),
                    'relevancia_orderflow': video.get('relevancia_orderflow', 0),
                    'has_transcript': bool(research.get('transcript_text')),
                    'transcript_source': research.get('transcript_source', 'none'),
                    'transcript_chars': research.get('transcript_chars', 0),
                    'ruta': str(episode_dir),
                    'guion': guion
                }
            else:
                if self.verbose:
                    print(f"  Error generador: {result.stderr[:200]}")
        except subprocess.TimeoutExpired:
            if self.verbose:
                print(f"  Timeout generando episodio")
        except Exception as e:
            if self.verbose:
                print(f"  Error: {e}")
        
        return None
    
    def save_weekly_record(self):
        """Guarda registro semanal de episodios generados con info completa"""
        if not self.generated_episodes:
            return
        
        record_file = HISTORIAL_DIR / f"semana_{self.semana}.json"
        record = {
            'semana': self.semana,
            'fecha_generacion': datetime.now().isoformat(),
            'episodios': self.generated_episodes
        }
        
        with open(record_file, 'w', encoding='utf-8') as f:
            json.dump(record, f, indent=2, ensure_ascii=False)
        
        if self.verbose:
            print(f"[OK] Registro semanal guardado: {record_file}")
    
    def run(self):
        """Ejecuta el flujo completo"""
        print("=" * 60)
        print(f"DSTRADE - Buscador Automático de Episodios YouTube")
        print(f"Semana: {self.semana}")
        print("=" * 60)
        
        # Verificar yt-dlp
        yt_dlp_cmd = self.check_yt_dlp()
        
        # Cargar episodios existentes
        existentes = self.load_existing_episodes()
        if self.verbose:
            print(f"Episodios existentes cargados: {len(existentes)}")
        
        # Buscar videos
        all_videos = []
        seen_ids = set()
        
        print(f"\nBuscando vídeos en YouTube...")
        for i, kw in enumerate(PALABRAS_CLAVE, 1):
            if self.verbose:
                print(f"  [{i}/{len(PALABRAS_CLAVE)}] {kw}")
            
            videos = self.search_youtube(yt_dlp_cmd, kw, MAX_VIDEOS_POR_BUSQUEDA)
            
            for v in videos:
                vid = v.get('id')
                if vid and vid not in seen_ids:
                    seen_ids.add(vid)
                    all_videos.append(v)
            
            time.sleep(1)
        
        if not all_videos:
            print("[ERROR] No se encontraron vídeos. Verifique conexión y yt-dlp.")
            return
        
        print(f"[OK] Total vídeos únicos encontrados: {len(all_videos)}")
        
        # Obtener detalles y calcular scores para top candidatos
        print(f"\nAnalizando candidatos...")
        candidates = all_videos[:MAX_VIDEOS_ANALIZAR]
        scored_videos = []
        
        for i, video in enumerate(candidates):
            if self.verbose:
                safe_titulo = self._sanitize(video['titulo'][:60])
                print(f"  Analizando {i+1}/{len(candidates)}: {safe_titulo}")
            
            details = self.get_video_details(yt_dlp_cmd, video['url'])
            video = self.calculate_scores(video, details)
            scored_videos.append(video)
            
            time.sleep(0.5)
        
        # Seleccionar temas
        print(f"\nSeleccionando temas para la semana...")
        self.selected_topics = self.select_topics(scored_videos, existentes)
        
        if len(self.selected_topics) < 2:
            print(f"[WARN] Solo se encontraron {len(self.selected_topics)} temas válidos. Se necesitan 2.")
            if not self.force:
                return
        
        print(f"\nTemas seleccionados:")
        for i, t in enumerate(self.selected_topics, 1):
            safe_titulo = self._sanitize(t['titulo'])
            print(f"  {i}. {safe_titulo}")
            print(f"     Canal: {t['canal']} | Score: {t['score_educativo']} | OF: {t['relevancia_orderflow']}")
            print(f"     URL: {t['url']}")
        
        # Investigar a fondo cada tema seleccionado
        print(f"\nInvestigando temas seleccionados (metadatos + subtítulos)...")
        research_data = []
        for i, topic in enumerate(self.selected_topics, 1):
            research = self.research_video(yt_dlp_cmd, topic)
            research_data.append(research)
            
            # Mostrar disponibilidad de transcripción
            if research['transcript_text']:
                print(f"  [OK] Tema {i}: Transcripción ({research['transcript_source']}, {research['transcript_chars']} chars)")
            else:
                print(f"  [WARN] Tema {i}: Sin transcripción (manual: {research['has_manual_subs']}, auto: {research['has_auto_subs']})")
                print(f"      Idiomas: {', '.join(research['available_langs']) if research['available_langs'] else 'Ninguno'}")
        
        # Generar episodios con contexto de investigación
        print(f"\nGenerando episodios con contexto de investigación...")
        for i, (topic, research) in enumerate(zip(self.selected_topics, research_data), 1):
            episode = self.generate_episode(topic, research, i)
            if episode:
                self.generated_episodes.append(episode)
                safe_nombre = self._sanitize(episode['nombre'])
                print(f"  [OK] Episodio {i} generado: {safe_nombre}")
                if episode.get('has_transcript'):
                    print(f"      Fuente: {episode['transcript_source']} ({episode['transcript_chars']} chars)")
            else:
                print(f"  [ERROR] Fallo generando episodio {i}")
        
        # Guardar registro
        if self.generated_episodes:
            self.save_weekly_record()
            
            print(f"\n{'='*60}")
            print(f"[OK] PROCESO COMPLETADO - Semana {self.semana}")
            print(f"  Episodios generados: {len(self.generated_episodes)}")
            print(f"  Directorio: {self.output_dir}")
            print(f"  Registro: {HISTORIAL_DIR / f'semana_{self.semana}.json'}")
            print(f"{'='*60}")
        else:
            print("\n[ERROR] No se generaron episodios.")


def main():
    parser = argparse.ArgumentParser(
        description="Busca vídeos de YouTube sobre Order Flow y genera episodios DSTRADE",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python buscar_episodios_yt.py
  python buscar_episodios_yt.py --semana 2026-W51
  python buscar_episodios_yt.py --semana 2026-W51 --verbose --force
        """
    )
    parser.add_argument("--semana", type=str, help="Semana en formato YYYY-WNN (ej: 2026-W51). Por defecto: semana actual")
    parser.add_argument("--output", type=Path, help="Directorio de salida para episodios")
    parser.add_argument("--force", action="store_true", help="Forzar generación aunque existan duplicados")
    parser.add_argument("--verbose", "-v", action="store_true", help="Salida detallada")
    
    args = parser.parse_args()
    
    if args.semana and not re.match(r'^\d{4}-W\d{2}$', args.semana):
        print("[ERROR] Formato de semana inválido. Use YYYY-WNN (ej: 2026-W51)")
        sys.exit(1)
    
    finder = YouTubeEpisodeFinder(
        semana=args.semana,
        output_dir=args.output,
        force=args.force,
        verbose=args.verbose
    )
    
    try:
        finder.run()
    except KeyboardInterrupt:
        print("\n\nInterrumpido por el usuario.")
    except Exception as e:
        print(f"\n[ERROR] Error fatal: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()