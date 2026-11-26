#!/usr/bin/env python3
"""
Telegram Bridge for DSTRADE — v6 (robusto, bidireccional, sin bucles)
- Singleton lock via socket 127.0.0.1:47291
- Offset persistente en _scripts/.tg_offset (guardado inmediato)
- Agrupación bidireccional: active_prefix + ventana 180s
- /nuevo resetea el bloque activo
- Confirmación única con debounce 3s
- Descarga binaria verificada (status 200, size > 0)
- Log de errores en _scripts/bridge.log
- Offset guardado INMEDIATAMENTE
- Singleton lock en 127.0.0.1:47291
- Try/except en TODO el bucle
"""

import os
import sys
import time
import json
import socket
import requests
import threading
import logging
from datetime import datetime, timedelta
from pathlib import Path

# ========== CONFIGURACIÓN ==========
BOT_TOKEN       = "9025832498:AAEtk9h59Xw1Dj_2NAa1GenGA59ODBcl0rA"
ALLOWED_USER_ID = 6519651464
RAW_JSON_DIR    = Path(r"X:\DSTRADE\_raw_json")
SCRIPTS_DIR     = Path(r"X:\DSTRADE\_scripts")
OFFSET_FILE     = SCRIPTS_DIR / ".tg_offset"
LOG_FILE        = SCRIPTS_DIR / "bridge.log"
API_URL         = f"https://api.telegram.org/bot{BOT_TOKEN}"
POLL_INTERVAL   = 3
LOCK_PORT       = 47291
GROUP_WINDOW    = 180         # segundos para vincular audio/texto posterior
DEBOUNCE_SEC    = 30           # segundos para confirmación única

RAW_JSON_DIR.mkdir(parents=True, exist_ok=True)
SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)

# ========== LOGGING ==========
def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(sys.stdout)
        ]
    )
    return logging.getLogger(__name__)

log = logging.getLogger(__name__)

# ========== VARIABLES GLOBALES ==========
BOT_TOKEN       = "9025832498:AAEtk9h59Xw1Dj_2NAa1GenGA59ODBcl0rA"
ALLOWED_USER_ID = 6519651464
API_URL         = f"https://api.telegram.org/bot{BOT_TOKEN}"
POLL_INTERVAL   = 3
LOCK_PORT       = 47291
GROUP_WINDOW    = 180
DEBOUNCE_SEC    = 30

RAW_JSON_DIR.mkdir(parents=True, exist_ok=True)
SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)

# Estado del bloque activo (bidireccional)
active_state = {
    "prefix": None,
    "last_time": None,
    "files": [],
}

# Estado para media groups
_group_states = {}

_lock_socket = None
_debounce_timer = None
_debounce_lock = threading.Lock()
DEBOUNCE_SEC = 30
GROUP_WINDOW = 180

OFFSET_FILE = Path(r"X:\DSTRADE\_scripts\.tg_offset")
LOG_FILE = SCRIPTS_DIR / "bridge.log"
API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

# ========== LOGGING ==========
def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(sys.stdout)
        ]
    )
    return logging.getLogger(__name__)

log = logging.getLogger(__name__)

# ========== SINGLETON LOCK ==========
_lock_socket = None

def acquire_instance_lock():
    global _lock_socket
    _lock_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    _lock_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        _lock_socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
    except (AttributeError, OSError):
        pass
    try:
        _lock_socket.bind(("127.0.0.1", LOCK_PORT))
        _lock_socket.listen(1)
        log.info(f"[LOCK] Instancia única adquirida en puerto {LOCK_PORT}")
    except OSError:
        log.error(f"[ERROR] Ya hay otra instancia corriendo (puerto {LOCK_PORT}). Saliendo.")
        sys.exit(1)

# ========== OFFSET ==========
OFFSET_FILE = SCRIPTS_DIR / ".tg_offset"

def load_offset() -> int:
    if OFFSET_FILE.exists():
        try:
            return int(OFFSET_FILE.read_text(encoding="utf-8").strip())
        except Exception:
            pass
    return -1

def save_offset(offset: int):
    try:
        OFFSET_FILE.write_text(str(offset), encoding="utf-8")
    except Exception as e:
        log.error(f"[ERROR] save_offset: {e}")

# ========== UTILIDADES ==========
def get_timestamp_prefix():
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def _reset_active():
    """Resetea el bloque activo (por /nuevo o expiración)."""
    global active_state
    active_state = {"prefix": None, "last_time": None, "files": []}
    log.info("[RESET] Bloque activo reseteado")

def _touch_active():
    """Actualiza timestamp del bloque activo."""
    global active_state
    active_state["last_time"] = datetime.now()

def _is_within_window() -> bool:
    """Verifica si estamos dentro de la ventana de 180s."""
    if active_state["last_time"] is None:
        return False
    return datetime.now() - active_state["last_time"] <= timedelta(seconds=GROUP_WINDOW)

def _add_file_to_active(fname: str):
    """Añade archivo al bloque activo."""
    global active_state
    if fname not in active_state["files"]:
        active_state["files"].append(fname)

def _new_active_prefix():
    """Crea nuevo prefijo y reinicia estado activo."""
    global active_state
    prefix = get_timestamp_prefix()
    active_state = {
        "prefix": prefix,
        "last_time": datetime.now(),
        "files": [],
    }
    return prefix

def _get_active_prefix():
    """Obtiene el prefijo activo, crea uno nuevo si no hay o expiró."""
    if not _is_within_window():
        return _new_active_prefix()
    if active_state["prefix"] is None:
        return _new_active_prefix()
    _touch_active()
    return active_state["prefix"]

def _finalize_and_confirm(chat_id):
    """Finaliza el bloque actual y envía confirmación única."""
    global active_state
    if active_state["files"]:
        files_str = ", ".join(active_state["files"])
        send_message(chat_id, f"Guardado bloque {active_state['prefix']}: {files_str}")
        log.info(f"[GUARDADO] Bloque {active_state['prefix']}: {files_str}")
    _reset_active()

# ========== TELEGRAM HELPERS ==========
API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

def send_message(chat_id, text):
    try:
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={"chat_id": chat_id, "text": text},
            timeout=10
        )
    except Exception as e:
        log.error(f"[ERROR] send_message: {e}")

def download_file(file_id: str, dest_path: Path) -> bool:
    """Descarga archivo en modo binario, verifica status 200, size > 0."""
    try:
        resp = requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/getFile", params={"file_id": file_id}, timeout=10)
        resp.raise_for_status()
        file_path = resp.json()["result"]["file_path"]
        
        file_url = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_path}"
        resp = requests.get(file_url, timeout=30)
        resp.raise_for_status()
        
        content = resp.content
        if not content:
            log.error(f"[ERROR] Archivo vacío descargado: {file_id}")
            return False
        
        with open(dest_path, "wb") as f:
            f.write(content)
        
        if dest_path.stat().st_size == 0:
            log.error(f"[ERROR] Archivo guardado vacío: {dest_path}")
            dest_path.unlink(missing_ok=True)
            return False
        
        return True
    except Exception as e:
        log.error(f"[ERROR] download_file {file_id}: {e}")
        return False


# ========== PROCESADO DE MENSAJES ==========

def _save_with_active_prefix(ext: str, file_id: str = None, text_content: str = None, base_name: str = "") -> bool:
    """Guarda archivo o texto bajo el prefijo activo actual."""
    prefix = _get_active_prefix()
    active_state["last_time"] = datetime.now()
    
    active_state["file_count"] = active_state.get("file_count", 0) + 1
    seq = f"{active_state['file_count']:02d}"
    
    if text_content is not None:
        fname = f"{active_state['prefix']}_nota.txt"
    else:
        fname = f"{active_state['prefix']}_{active_state['file_count']:02d}{ext}"
    
    dest = RAW_JSON_DIR / fname
    
    success = False
    if file_id:
        success = download_file(file_id, dest)
    elif text_content is not None:
        try:
            with open(dest, "w", encoding="utf-8") as f:
                f.write(text_content)
            success = True
        except Exception as e:
            log.error(f"[ERROR] guardando nota: {e}")
    
    if success:
        _add_file_to_active(fname)
        return True
    return False


def _handle_media_group(message, chat_id):
    """Procesa mensaje parte de un media group."""
    media_group_id = message.get("media_group_id")
    
    if media_group_id not in _group_states:
        _group_states[media_group_id] = {
            "prefix": get_timestamp_prefix(),
            "file_count": 0,
            "files": [],
            "last_update": datetime.now(),
        }
    
    state = _group_states[media_group_id]
    state["last_update"] = datetime.now()
    
    # Foto
    if "photo" in message:
        photo = max(message["photo"], key=lambda p: p.get("file_size", 0))
        if _save_in_group(media_group_id, ".jpg", photo["file_id"]):
            pass
    
    # Documento
    if "document" in message:
        doc = message["document"]
        ext = Path(doc.get("file_name", "file")).suffix or ".bin"
        _save_in_group(media_group_id, ext, doc["file_id"])
    
    # Caption
    if message.get("caption") and "caption" not in _group_states[media_group_id]:
        _group_states[media_group_id]["caption"] = message["caption"]
        _save_note_in_group(media_group_id, message["caption"])


def _save_in_group(media_group_id: str, ext: str, file_id: str) -> bool:
    state = _group_states.get(media_group_id)
    if not state:
        return False
    
    state["file_count"] = state.get("file_count", 0) + 1
    seq = f"{state['file_count']:02d}"
    fname = f"{state['prefix']}_{seq}{ext}"
    dest = RAW_JSON_DIR / fname
    
    if download_file(file_id, dest):
        state["files"].append(fname)
        state["last_update"] = datetime.now()
        return True
    return False


def _save_note_in_group(media_group_id: str, text: str):
    state = _group_states.get(media_group_id)
    if not state:
        return
    fname = f"{state['prefix']}_nota.txt"
    dest = RAW_JSON_DIR / fname
    try:
        with open(dest, "w", encoding="utf-8") as f:
            f.write(text)
        state["files"].append(fname)
    except Exception as e:
        log.error(f"[ERROR] guardando caption en grupo: {e}")


def _finalize_media_group(chat_id, media_group_id):
    """Finaliza un media group y envía confirmación."""
    state = _group_states.pop(media_group_id, None)
    if state and state["files"]:
        files_str = ", ".join(state["files"])
        send_message(chat_id, f"Guardado bloque {state['prefix']}: {files_str}")
        log.info(f"[GUARDADO] Grupo {state['prefix']}: {files_str}")


def _check_group_timeouts(chat_id):
    """Finaliza grupos que han expirado (sin actividad > GROUP_WINDOW)."""
    now = datetime.now()
    expired = [
        gid for gid, state in _group_states.items()
        if now - state["last_update"] > timedelta(seconds=GROUP_WINDOW)
    ]
    for gid in expired:
        _finalize_media_group(chat_id, gid)


def _try_link_to_active(file_type: str, ext: str, file_id: str = None, text_content: str = None) -> bool:
    """Intenta vincular archivo/texto al bloque activo si está en ventana."""
    if not _is_within_window():
        return False
    
    success = _save_with_active_prefix(ext, file_id, text_content)
    if success:
        log.info(f"[VINCULADO] {file_type} al bloque {active_state['prefix']}")
    return success


def process_message(message):
    """Procesa un mensaje de Telegram con manejo completo de errores."""
    try:
        chat_id = message.get("chat", {}).get("id")
        user_id = message.get("from", {}).get("id")

        if user_id != ALLOWED_USER_ID:
            log.info(f"[IGNORADO] Usuario no autorizado: {user_id}")
            return

        # Comando /nuevo
        text = message.get("text", "").strip()
        if text == "/nuevo" or text.lower() == "nuevo":
            _finalize_and_confirm(chat_id)
            _reset_active()
            send_message(chat_id, "Bloque reseteado. Nuevo trade listo.")
            return

        media_group_id = message.get("media_group_id")
        now = datetime.now()

        # Verificar timeouts de media groups
        _check_group_timeouts(chat_id)

        # 1. MENSAJE PARTE DE UN MEDIA GROUP
        if media_group_id:
            _handle_media_group(message, chat_id)
            return

        # 2. INTENTAR VINCULAR AL BLOQUE ACTIVO
        # Voz
        if _try_link_to_active("audio", ".ogg", file_id=message.get("voice", {}).get("file_id")):
            return
        if _try_link_to_active("audio", ".ogg", file_id=message.get("audio", {}).get("file_id")):
            return
        if _try_link_to_active("audio", ".mp3", file_id=message.get("audio", {}).get("file_id")):
            return
        # Video
        if _try_link_to_active("video", ".mp4", file_id=message.get("video", {}).get("file_id")):
            return
        # Texto
        if _try_link_to_active("nota", ".txt", text_content=message.get("text")):
            return

        # 3. NUEVO BLOQUE (mensaje individual sin grupo activo)
        _process_single_message(message, chat_id)
    except Exception as e:
        log.exception(f"[ERROR] procesando mensaje: {e}")


def _process_single_message(message, chat_id):
    """Procesa mensaje individual creando nuevo bloque."""
    try:
        # Esto crea nuevo prefijo automáticamente via _get_active_prefix
        saved = False
        
        # Texto / caption
        text_content = message.get("text") or message.get("caption")
        if text_content:
            if _save_with_active_prefix("", file_id=None, text_content=text_content):
                pass
        
        # Foto
        if "photo" in message:
            photo = max(message["photo"], key=lambda p: p.get("file_size", 0))
            if _save_with_active_prefix(".jpg", file_id=photo["file_id"]):
                pass
        
        # Documento
        if "document" in message:
            doc = message["document"]
            ext = Path(doc.get("file_name", "file")).suffix or ".bin"
            if _save_with_active_prefix(ext, file_id=doc["file_id"]):
                pass
        
        # Voz
        if "voice" in message:
            if _save_with_active_prefix(".ogg", file_id=message["voice"]["file_id"]):
                pass
        
        # Audio
        if "audio" in message:
            audio = message["audio"]
            ext = Path(audio.get("file_name", "audio")).suffix or ".mp3"
            if _save_with_active_prefix(ext, file_id=audio["file_id"]):
                pass
        
        # Video
        if "video" in message:
            video = message["video"]
            ext = Path(video.get("file_name", "video")).suffix or ".mp4"
            if _save_with_active_prefix(ext, file_id=video["file_id"]):
                pass

        # Confirmación diferida (debounce)
        _debounced_confirm(chat_id)
        
    except Exception as e:
        log.exception(f"[ERROR] _process_single_message: {e}")


# ========== CONFIRMACIÓN CON DEBOUNCE ==========
_debounce_timer = None
_debounce_lock = threading.Lock()

def _debounced_confirm(chat_id):
    global _debounce_timer
    with _debounce_lock:
        if _debounce_timer:
            _debounce_timer.cancel()
        _debounce_timer = threading.Timer(DEBOUNCE_SEC, _finalize_and_confirm, args=[chat_id])
        _debounce_timer.start()


# ========== TELEGRAM HELPERS ==========
API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

def send_message(chat_id, text):
    try:
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={"chat_id": chat_id, "text": text},
            timeout=10
        )
    except Exception as e:
        log.error(f"[ERROR] send_message: {e}")

def download_file(file_id: str, dest_path: Path) -> bool:
    try:
        resp = requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/getFile", params={"file_id": file_id}, timeout=10)
        resp.raise_for_status()
        file_path = resp.json()["result"]["file_path"]
        
        file_url = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_path}"
        resp = requests.get(file_url, timeout=30)
        resp.raise_for_status()
        
        content = resp.content
        if not content:
            log.error(f"[ERROR] Archivo vacío descargado: {file_id}")
            return False
        
        with open(dest_path, "wb") as f:
            f.write(content)
        
        if dest_path.stat().st_size == 0:
            log.error(f"[ERROR] Archivo guardado vacío: {dest_path}")
            dest_path.unlink(missing_ok=True)
            return False
        
        return True
    except Exception as e:
        log.error(f"[ERROR] download_file {file_id}: {e}")
        return False


# ========== POLLING ==========
def get_updates(offset: int):
    try:
        resp = requests.get(
            f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates",
            params={
                "offset": offset,
                "timeout": 10,
                "allowed_updates": ["message"]
            },
            timeout=15
        )
        resp.raise_for_status()
        data = resp.json()
        if data.get("ok"):
            return data.get("result", [])
    except Exception as e:
        log.error(f"[ERROR] getUpdates: {e}")
    return []


# ========== MAIN ==========
def main():
    setup_logging()
    acquire_instance_lock()

    offset = load_offset()

    if offset == -1:
        log.info("[INIT] Primer arranque — descartando mensajes pendientes (offset=-1)...")
        updates = get_updates(-1)
        if updates:
            last_id = max(u["update_id"] for u in updates)
            offset = last_id + 1
            save_offset(offset)
            log.info(f"[INIT] Cola limpiada. Nuevo offset: {offset}")
        else:
            offset = 0
            save_offset(0)
            log.info("[INIT] Cola vacía. offset=0")
    else:
        log.info(f"[INIT] Offset restaurado desde disco: {offset}")

    log.info(f"[START] Telegram Bridge v6 corriendo...")
    log.info(f"[CONFIG] Usuario autorizado: {ALLOWED_USER_ID}")
    log.info(f"[CONFIG] Directorio destino: {RAW_JSON_DIR}")
    log.info(f"[CONFIG] Intervalo polling: {POLL_INTERVAL}s | Ventana: {GROUP_WINDOW}s | Debounce: {DEBOUNCE_SEC}s")
    log.info("-" * 50)

    while True:
        try:
            updates = get_updates(offset)
            for update in updates:
                # GUARDAR OFFSET INMEDIATAMENTE
                new_offset = update["update_id"] + 1
                offset = new_offset
                save_offset(offset)
                
                try:
                    if "message" in update:
                        process_message(update["message"])
                except Exception as e:
                    log.exception(f"[ERROR] procesando mensaje {update.get('update_id')}: {e}")
                    
        except KeyboardInterrupt:
            log.info("\n[STOP] Bridge detenido por el usuario")
            break
        except Exception as e:
            log.exception(f"[ERROR] Bucle principal: {e}")

        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        log.exception(f"[FATAL] Error fatal en main: {e}")
        sys.exit(1)