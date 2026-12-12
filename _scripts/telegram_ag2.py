# Revised telegram_ag2.py with critical fixes
import os
import json
import time
import logging
import requests
from pathlib import Path
from datetime import datetime, timedelta

# ========== CONFIGURACIÓN ==========
CONFIG_PATH = Path(r"X:\DSTRADE\.env")
RAW_JSON_DIR = Path(r"X:\DSTRADE\_raw_json")
SCRIPTS_DIR = Path(r"X:\DSTRADE\_scripts")
OFFSET_FILE = SCRIPTS_DIR / ".ag2_offset"
LOG_FILE = SCRIPTS_DIR / "ag2.log"

TELEGRAM_API = "https://api.telegram.org/bot"
ALLOWED_USER_ID = 6519651464
POLL_INTERVAL = 3
AG2_API_URL = "http://127.0.0.1:31415/v1"
SERVER_API_URL = "http://127.0.0.1:8765"

# Asegurar directorios
RAW_JSON_DIR.mkdir(parents=True, exist_ok=True)
SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)

# ========== LOGGING ==========
def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )
    log = logging.getLogger(__name__)
    log.info("AG2 escuchando...")
    return log

log = setup_logging()

# ========== CONFIG LOAD ==========
def load_config():
    if not CONFIG_PATH.exists():
        log.error(f"Archivo .env no encontrado: {CONFIG_PATH}")
        return None, None
    
    config = {}
    try:
        with open(CONFIG_PATH, 'r', encoding='utf-8-sig') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' in line:
                    key, value = line.split('=', 1)
                    config[key.strip()] = value.strip().strip('"')  # Limpiar comillas
    except Exception as e:
        log.error(f"Error cargando .env: {e}")
        return None, None
    
    bot_token = config.get("TELEGRAM_BOT_TOKEN")
    chat_id = config.get("TELEGRAM_CHAT_ID")
    
    if not bot_token or not chat_id:
        log.error("Faltan TELEGRAM_BOT_TOKEN o TELEGRAM_CHAT_ID en .env")
        return None, None
    
    log.info(f"Configuración cargada - Bot ID: {bot_token[:10]}..., Chat ID: {chat_id}")
    return bot_token, int(chat_id)  # Asegurar chat_id como entero

BOT_TOKEN, CHAT_ID = load_config()
if not BOT_TOKEN:
    log.error("Faltan credenciales de Telegram - saliendo")
    exit(1)

# Eliminar webhook al iniciar
delete_url = f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook"
try:
    resp = requests.get(delete_url, timeout=5)
    if resp.status_code == 200:
        log.info("Webhook eliminado")
    else:
        log.error(f"Error eliminando webhook: {resp.status_code} - {resp.text}")
except Exception as e:
    log.error(f"Error eliminando webhook: {e}")

# ========== TELEGRAM HELPERS ==========
def send_telegram_message(text):
    if not CHAT_ID or not BOT_TOKEN:
        return False
    send_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHAT_ID,
        'text': text,
        # Eliminado parse_mode para evitar errores con guiones bajos
    }
    try:
        resp = requests.post(send_url, json=payload, timeout=10)
        log.info(f"Respuesta Telegram: {resp.status_code} - {resp.json()}")
        return resp.status_code == 200 and resp.json().get('ok')
    except Exception as e:
        log.error(f"Error enviando mensaje: {e}")
        return False

# ========== COMANDOS DIRECTOS ==========
def handle_direct_commands(text):
    global conversation_history
    if text == "/estado":
        estado_lines = []
        try:
            resp = requests.get(SERVER_API_URL, timeout=3)
            estado_server = "OK" if resp.status_code == 200 else f"ERROR {resp.status_code}"
            estado_lines.append(f"Servidor DSTRADE: {estado_server}")
        except Exception as e:
            estado_server = f"ERROR conexión: {e}"
            estado_lines.append(f"Servidor DSTRADE: {estado_server}")
        
        try:
            resp = requests.get(f"{AG2_API_URL}/models", timeout=3)
            if resp.status_code == 200:
                models = resp.json().get('data', [])
                estado_ag2 = f"OK ({len(models)} modelos)" if models else "OK (sin modelos)"
            else:
                estado_ag2 = f"ERROR {resp.status_code}"
            estado_lines.append(f"AG2: {estado_ag2}")
        except Exception as e:
            estado_ag2 = f"ERROR conexión: {e}"
            estado_lines.append(f"AG2: {estado_ag2}")
        
        send_telegram_message("\n".join(estado_lines))
        return True
    elif text == "/reset":
        conversation_history.clear()
        send_telegram_message("Historial AG2 reseteado")
        return True
    return False

# ========== AG2 CORE ==========
def query_ag2(text, chat_id):
    global conversation_history
    conversation_history = [msg for msg in conversation_history if datetime.now() - msg['timestamp'] < timedelta(hours=1)]
    conversation_history.append({'role': 'user', 'content': text, 'timestamp': datetime.now()})
    
    payload = {'model': 'auto', 'messages': conversation_history[-10:], 'tools': [...]}
    try:
        resp = requests.post(f"{AG2_API_URL}/chat/completions", json=payload, timeout=20)
        if resp.status_code == 200:
            result = resp.json()
            if 'choices' in result and result['choices']:
                response_text = result['choices'][0]['message']['content']
                send_telegram_message(response_text)
            else:
                error_msg = result.get('error', 'Error desconocido en AG2')
                send_telegram_message(f"Error AG2: {error_msg}")
        else:
            send_telegram_message(f"Error AG2: HTTP {resp.status_code}")
    except Exception as e:
        send_telegram_message(f"Error en AG2: {str(e)[:100]}")

# ========== PROCESAMIENTO DE MENSAJES ==========
def process_message(message):
    try:
        chat_id = message.get('chat', {}).get('id')
        user_id = message.get('from', {}).get('id')
        if str(user_id) != str(ALLOWED_USER_ID):
            log.info(f"Mensaje ignorado de usuario no autorizado: {user_id}")
            return
        text = message.get('text', '').strip()
        if not text:
            return
        if handle_direct_commands(text):
            return
        query_ag2(text, chat_id)
    except Exception as e:
        log.exception(f"Error procesando mensaje: {e}")

# ========== MAIN ==========
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        log.exception(f"Error fatal: {e}")
        exit(1)
