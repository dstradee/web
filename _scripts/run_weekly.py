#!/usr/bin/env python3
"""
DSTRADE - Generador Semanal Integrado de Episodios YouTube
==========================================================

Script principal que coordina todo el flujo automatizado:
1. Detecta la semana actual
2. Busca vídeos reales de YouTube sobre Order Flow
3. Selecciona los 2 mejores temas educativos (evita duplicados/historial)
4. Investiga cada vídeo (metadatos + subtítulos)
5. Genera episodios completos usando la plantilla existente
6. Guarda cada episodio en su carpeta con presentacion_yt.html y teleprompter_yt.html
7. Actualiza el historial semanal

Uso:
    python _scripts/run_weekly.py
    python _scripts/run_weekly.py --semana 2026-W52
    python _scripts/run_weekly.py --verbose --force
"""

import argparse
import sys
import os
import json
import logging
import traceback
from datetime import datetime
from pathlib import Path

# Añadir directorio de scripts al path
SCRIPTS_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPTS_DIR))

from buscar_episodios_yt import YouTubeEpisodeFinder

# Configuración de logging
def setup_logging(verbose: bool, log_file: Path = None):
    """Configura logging a consola y archivo."""
    log_level = logging.DEBUG if verbose else logging.INFO
    
    handlers = [logging.StreamHandler(sys.stdout)]
    if log_file:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        handlers.append(logging.FileHandler(log_file, encoding='utf-8'))
    
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s | %(levelname)-8s | %(message)s',
        datefmt='%H:%M:%S',
        handlers=handlers
    )
    return logging.getLogger(__name__)


class WeeklyEpisodeIntegrator:
    """Orquesta la generación semanal completa de 2 episodios."""
    
    def __init__(self, semana: str = None, output_dir: Path = None, 
                 force: bool = False, verbose: bool = False):
        self.semana = semana or self.get_current_week()
        self.output_dir = output_dir or Path(r"X:\DSTRADE\_plantilla_yt\episodios")
        self.force = force
        self.verbose = verbose
        
        self.logger = setup_logging(verbose, SCRIPTS_DIR / f"run_weekly_{self.semana}.log")
        
        # Resultados
        self.episodios_generados = []
        self.episodios_fallidos = []
        self.errores = []
        
    def get_current_week(self) -> str:
        """Devuelve la semana actual en formato YYYY-WNN"""
        hoy = datetime.now()
        year, week, _ = hoy.isocalendar()
        return f"{year}-W{week:02d}"
    
    def run(self) -> dict:
        """Ejecuta el flujo completo integrado."""
        self.logger.info("=" * 70)
        self.logger.info(f"DSTRADE - GENERADOR SEMANAL INTEGRADO")
        self.logger.info(f"Semana: {self.semana}")
        self.logger.info(f"Directorio salida: {self.output_dir}")
        self.logger.info("=" * 70)
        
        try:
            # Paso 1: Crear finder y ejecutar búsqueda + selección
            self.logger.info("[1/5] Iniciando búsqueda de vídeos en YouTube...")
            finder = YouTubeEpisodeFinder(
                semana=self.semana,
                output_dir=self.output_dir,
                force=self.force,
                verbose=self.verbose
            )
            
            # Ejecutar búsqueda y scoring (sin generar aún)
            yt_dlp_cmd = finder.check_yt_dlp()
            existentes = finder.load_existing_episodes()
            self.logger.info(f"  Episodios existentes en historial: {len(existentes)}")
            
            # Buscar vídeos
            all_videos = []
            seen_ids = set()
            
            from buscar_episodios_yt import PALABRAS_CLAVE, MAX_VIDEOS_POR_BUSQUEDA, MAX_VIDEOS_ANALIZAR
            import time
            
            for i, kw in enumerate(PALABRAS_CLAVE, 1):
                self.logger.info(f"  [{i}/{len(PALABRAS_CLAVE)}] Buscando: {kw}")
                videos = finder.search_youtube(yt_dlp_cmd, kw, MAX_VIDEOS_POR_BUSQUEDA)
                
                for v in videos:
                    vid = v.get('id')
                    if vid and vid not in seen_ids:
                        seen_ids.add(vid)
                        all_videos.append(v)
                
                time.sleep(1)
            
            if not all_videos:
                self.logger.error("No se encontraron vídeos. Verifique conexión y yt-dlp.")
                return self._build_result(success=False)
            
            self.logger.info(f"  Total vídeos únicos: {len(all_videos)}")
            
            # Analizar y scoring
            self.logger.info("[2/5] Analizando candidatos y calculando scores...")
            candidates = all_videos[:MAX_VIDEOS_ANALIZAR]
            scored_videos = []
            
            def _sanitize(text: str) -> str:
                """Elimina caracteres no compatibles con cp1252 (emojis, etc.)"""
                return text.encode('cp1252', errors='ignore').decode('cp1252')
            
            for i, video in enumerate(candidates):
                if self.verbose:
                    safe_title = _sanitize(video['titulo'][:60])
                    self.logger.debug(f"  Analizando {i+1}/{len(candidates)}: {safe_title}")
                details = finder.get_video_details(yt_dlp_cmd, video['url'])
                video = finder.calculate_scores(video, details)
                scored_videos.append(video)
                time.sleep(0.5)
            
            # Seleccionar 2 mejores temas
            self.logger.info("[3/5] Seleccionando los 2 mejores temas...")
            selected_topics = finder.select_topics(scored_videos, existentes)
            
            if len(selected_topics) < 2:
                self.logger.warning(f"Solo {len(selected_topics)} temas válidos encontrados (se necesitan 2)")
                if not self.force:
                    self.logger.error("Use --force para continuar con menos de 2 temas")
                    return self._build_result(success=False)
            
            self.logger.info(f"  Temas seleccionados: {len(selected_topics)}")
            for i, t in enumerate(selected_topics, 1):
                self.logger.info(f"  {i}. {t['titulo']}")
                self.logger.info(f"     Canal: {t['canal']} | Score: {t['score_educativo']} | OF: {t['relevancia_orderflow']}")
                self.logger.info(f"     URL: {t['url']}")
            
            # Paso 4: Investigar a fondo cada tema (metadatos + subtítulos)
            self.logger.info("[4/5] Investigando temas seleccionados (metadatos + subtítulos)...")
            research_data = []
            for i, topic in enumerate(selected_topics, 1):
                self.logger.info(f"  Investigando tema {i}/{len(selected_topics)}...")
                research = finder.research_video(yt_dlp_cmd, topic)
                research_data.append(research)
                
                if research['transcript_text']:
                    self.logger.info(f"    [OK] Transcripción ({research['transcript_source']}, {research['transcript_chars']} chars)")
                else:
                    self.logger.warning(f"    [WARN] Sin transcripción (manual: {research['has_manual_subs']}, auto: {research['has_auto_subs']})")
                    self.logger.warning(f"      Idiomas: {', '.join(research['available_langs']) if research['available_langs'] else 'Ninguno'}")
                    if research.get('download_error'):
                        self.logger.warning(f"      Error descarga: {research['download_error']}")
            
            # Paso 5: Generar episodios (uno por uno, aislando fallos)
            self.logger.info("[5/5] Generando episodios completos...")
            for i, (topic, research) in enumerate(zip(selected_topics, research_data), 1):
                self.logger.info(f"  Generando episodio {i}/{len(selected_topics)}: {topic['titulo'][:60]}")
                
                try:
                    episode = self._generate_episode_safe(finder, topic, research, i)
                    if episode:
                        self.episodios_generados.append(episode)
                        self.logger.info(f"    [OK] Episodio generado: {episode['nombre']}")
                        self.logger.info(f"      Carpeta: {episode['ruta']}")
                        if episode.get('has_transcript'):
                            self.logger.info(f"      Fuente: {episode['transcript_source']} ({episode['transcript_chars']} chars)")
                    else:
                        self.logger.error(f"    [ERROR] Episodio {i} no generado (falló silenciosamente)")
                        self.episodios_fallidos.append({
                            'index': i,
                            'titulo': topic['titulo'],
                            'error': 'Generación falló sin excepción'
                        })
                except Exception as e:
                    error_msg = f"{type(e).__name__}: {e}"
                    self.logger.error(f"    [ERROR] Excepción generando episodio {i}: {error_msg}")
                    if self.verbose:
                        self.logger.debug(traceback.format_exc())
                    self.episodios_fallidos.append({
                        'index': i,
                        'titulo': topic['titulo'],
                        'error': error_msg
                    })
                    # Continuar con el siguiente episodio (no romper el flujo)
            
            # Guardar registro semanal
            if self.episodios_generados:
                finder.generated_episodes = self.episodios_generados
                finder.save_weekly_record()
                self.logger.info(f"  Registro semanal actualizado")
            
            # Resumen final
            self._log_summary()
            
            return self._build_result(success=len(self.episodios_generados) > 0)
            
        except KeyboardInterrupt:
            self.logger.warning("\nInterrumpido por el usuario.")
            return self._build_result(success=False, interrupted=True)
        except Exception as e:
            self.logger.error(f"Error fatal en el proceso integrado: {e}")
            if self.verbose:
                self.logger.debug(traceback.format_exc())
            return self._build_result(success=False, fatal_error=str(e))
    
    def _generate_episode_safe(self, finder: YouTubeEpisodeFinder, video: dict, research: dict, index: int) -> dict:
        """
        Genera un episodio de forma segura, copiando plantillas y manejando errores.
        Reutiliza la lógica de generate_episode pero añade copia de plantillas.
        """
        import re
        import subprocess
        import shutil
        
        safe_title = re.sub(r'[^\w\s-]', '', video['titulo'])
        safe_title = re.sub(r'[\s]+', '_', safe_title)[:50]
        folder_name = f"{self.semana}_Ep{index}_{safe_title}"
        episode_dir = self.output_dir / folder_name
        
        if episode_dir.exists() and not self.force:
            self.logger.warning(f"    Carpeta ya existe: {folder_name}")
            return None
        
        episode_dir.mkdir(parents=True, exist_ok=True)
        
        # Crear archivo de contexto de investigación
        research_file = episode_dir / "investigacion.md"
        context = finder.create_research_context(research)
        research_file.write_text(context, encoding='utf-8')
        
        # Llamar al generador existente
        from buscar_episodios_yt import GENERADOR_PATH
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
            self.logger.debug(f"    Comando: {' '.join(cmd[:4])} --archivo {research_file.name} --nombre {folder_name}")
        
        try:
            env = os.environ.copy()
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=600, env=env)
            
            if self.verbose:
                if result.stdout:
                    self.logger.debug(f"    Stdout: {result.stdout[:500]}")
                if result.stderr:
                    self.logger.debug(f"    Stderr: {result.stderr[:500]}")
            
            if result.returncode == 0:
                # Verificar que se generó el archivo JS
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
                
                # Copiar plantillas HTML a la carpeta del episodio
                plantilla_dir = Path(r"X:\DSTRADE\_plantilla_yt")
                try:
                    shutil.copy2(plantilla_dir / "presentacion_yt.html", episode_dir / "presentacion_yt.html")
                    shutil.copy2(plantilla_dir / "teleprompter_yt.html", episode_dir / "teleprompter_yt.html")
                    self.logger.debug(f"    Plantillas copiadas a {episode_dir}")
                except Exception as e:
                    self.logger.warning(f"    No se pudieron copiar plantillas: {e}")
                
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
                self.logger.error(f"    Generador falló (exit code {result.returncode}): {result.stderr[:300]}")
                return None
                
        except subprocess.TimeoutExpired:
            self.logger.error(f"    Timeout generando episodio (300s)")
            return None
        except Exception as e:
            self.logger.error(f"    Error ejecutando generador: {e}")
            if self.verbose:
                self.logger.debug(traceback.format_exc())
            return None
    
    def _log_summary(self):
        """Log del resumen final."""
        self.logger.info("")
        self.logger.info("=" * 70)
        self.logger.info(f"RESUMEN SEMANA {self.semana}")
        self.logger.info("=" * 70)
        self.logger.info(f"  Episodios generados: {len(self.episodios_generados)}")
        self.logger.info(f"  Episodios fallidos: {len(self.episodios_fallidos)}")
        
        for ep in self.episodios_generados:
            self.logger.info(f"  [OK] {ep['nombre']}")
            self.logger.info(f"       {ep['ruta']}")
        
        for ep in self.episodios_fallidos:
            self.logger.info(f"  [FAIL] Ep{ep['index']}: {ep['titulo'][:50]}")
            self.logger.info(f"         Error: {ep['error']}")
        
        if self.errores:
            self.logger.info(f"  Errores generales: {len(self.errores)}")
            for err in self.errores:
                self.logger.info(f"    - {err}")
        
        self.logger.info(f"  Directorio: {self.output_dir}")
        self.logger.info("=" * 70)
    
    def _build_result(self, success: bool, interrupted: bool = False, fatal_error: str = None) -> dict:
        """Construye diccionario de resultado."""
        return {
            'success': success,
            'semana': self.semana,
            'episodios_generados': len(self.episodios_generados),
            'episodios_fallidos': len(self.episodios_fallidos),
            'detalles_generados': self.episodios_generados,
            'detalles_fallidos': self.episodios_fallidos,
            'interrupted': interrupted,
            'fatal_error': fatal_error
        }


def main():
    parser = argparse.ArgumentParser(
        description="DSTRADE - Generador Semanal Integrado de Episodios YouTube",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python _scripts/run_weekly.py                    # Semana actual
  python _scripts/run_weekly.py --semana 2026-W52  # Semana específica
  python _scripts/run_weekly.py --verbose --force  # Detallado + forzar
        """
    )
    parser.add_argument("--semana", type=str, help="Semana en formato YYYY-WNN (ej: 2026-W51). Por defecto: semana actual")
    parser.add_argument("--output", type=Path, help="Directorio de salida para episodios")
    parser.add_argument("--force", action="store_true", help="Forzar generación aunque existan duplicados o <2 temas")
    parser.add_argument("--verbose", "-v", action="store_true", help="Salida detallada (DEBUG)")
    
    args = parser.parse_args()
    
    if args.semana and not re.match(r'^\d{4}-W\d{2}$', args.semana):
        print("[ERROR] Formato de semana inválido. Use YYYY-WNN (ej: 2026-W51)")
        sys.exit(1)
    
    integrator = WeeklyEpisodeIntegrator(
        semana=args.semana,
        output_dir=args.output,
        force=args.force,
        verbose=args.verbose
    )
    
    try:
        result = integrator.run()
        if not result['success']:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nInterrumpido por el usuario.")
        sys.exit(130)
    except Exception as e:
        print(f"\n[ERROR] Error fatal: {e}")
        if args.verbose:
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    import re
    main()