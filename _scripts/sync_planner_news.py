#!/usr/bin/env python3
"""
sync_planner_news.py

Descarga el calendario iCal de Google "Noticias", extrae la hora NY del título
de eventos de todo el día, la convierte a Europe/Madrid y sirve un .ics transformado
en localhost:8787 para que PhoneBox lo consuma.

- Eventos con hora en el título (ej: "[CPI] 08:30"): convierten NY -> Madrid
- Eventos sin hora en el título: se dejan como "TODO EL DÍA" (all-day)
- Se ejecuta cada 5 minutos y actualiza el .ics servido
"""

import re
import sys
import time
import socket
import urllib.request
import threading
from datetime import datetime, timedelta, timezone, date
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
from icalendar import Calendar, Event
import pytz

# Configuración
ICS_URL = "https://calendar.google.com/calendar/ical/6f71f53e87eb03b7c63af92169b3e1f4e67137d26048c718788d9fe533cb65c0%40group.calendar.google.com/public/basic.ics"
LOCAL_TEST_ICS = Path(r"X:\DSTRADE\_scripts\test_sample.ics")
LOCAL_ICS_PATH = Path(r"X:\DSTRADE\_scripts\noticias_transformed.ics")
LOCAL_SERVER_PORT = 8787
POLL_INTERVAL = 300  # 5 minutos
NY_TZ = pytz.timezone('America/New_York')
MADRID_TZ = pytz.timezone('Europe/Madrid')
UTC = pytz.UTC

# Regex para extraer hora del título (ej: "08:30", "8:30", "14:00")
TIME_RE = re.compile(r'\b([01]?\d|2[0-3]):([0-5]\d)\b')

_lock_socket = None
LOCK_PORT = 47293


def acquire_lock():
    global _lock_socket
    _lock_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    _lock_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        _lock_socket.bind(("127.0.0.1", LOCK_PORT))
        _lock_socket.listen(1)
    except OSError:
        print(f"[INFO] sync_planner_news ya está corriendo (puerto {LOCK_PORT} ocupado).")
        sys.exit(0)


def download_ics():
    """Descarga el .ics original de Google Calendar, con fallback a archivo local."""
    req = urllib.request.Request(ICS_URL, headers={'User-Agent': 'PhoneBox-Planner/1.0'})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read()
    except Exception as e:
        print(f"[WARN] Google Calendar no accesible ({e}), usando archivo local de prueba")
        return LOCAL_TEST_ICS.read_bytes()


def is_all_day(dtstart_prop):
    """Detecta si un evento es all-day (VALUE=DATE)."""
    dt = dtstart_prop.dt
    # date object (no time) -> all-day
    if isinstance(dt, date) and not isinstance(dt, datetime):
        return True
    # datetime at midnight with no timezone info might be all-day
    if isinstance(dt, datetime) and dt.hour == 0 and dt.minute == 0 and dt.second == 0:
        return True
    return False


def parse_ics_and_transform(raw_ics):
    """
    Parsea el .ics original, convierte eventos all-day con hora en el título
    de America/New_York a Europe/Madrid, y genera un nuevo .ics.
    """
    cal = Calendar.from_ical(raw_ics)
    new_cal = Calendar()
    new_cal.add('prodid', '-//PhoneBox Planner//Noticias Transformadas//ES')
    new_cal.add('version', '2.0')
    new_cal.add('calscale', 'GREGORIAN')
    new_cal.add('method', 'PUBLISH')
    new_cal.add('x-wr-calname', 'Noticias (NY→Madrid)')
    new_cal.add('x-wr-timezone', 'Europe/Madrid')

    for component in cal.walk():
        if component.name != "VEVENT":
            continue

        # Crear nuevo evento
        new_event = Event()

        # Copiar propiedades básicas (EXCEPTO dtstart/dtend, summary, description)
        for prop in ['uid', 'dtstamp', 'created', 'last-modified', 'sequence',
                     'location', 'url', 'status', 'transp', 'class', 'categories']:
            val = component.get(prop)
            if val:
                new_event.add(prop, val)

        dtstart_prop = component.get('dtstart')
        dtend_prop = component.get('dtend')

        if dtstart_prop is None:
            continue

        summary = str(component.get('summary', ''))
        is_ad = is_all_day(dtstart_prop)

        if is_ad:
            # Intentar extraer hora del título
            match = TIME_RE.search(summary)
            if match:
                hour = int(match.group(1))
                minute = int(match.group(2))

                # La fecha del evento all-day
                event_date = dtstart_prop.dt
                if isinstance(event_date, datetime):
                    event_date = event_date.date()

                # Crear datetime en America/New_York a esa hora
                ny_dt = NY_TZ.localize(datetime(event_date.year, event_date.month, event_date.day, hour, minute))

                # Convertir a Europe/Madrid
                madrid_dt = ny_dt.astimezone(MADRID_TZ)

                # IMPORTANTE: agregar dtstart como datetime (no date) para que NO sea all-day
                new_event.add('dtstart', madrid_dt)
                # Duración por defecto: 30 min para noticias
                new_event.add('dtend', madrid_dt + timedelta(minutes=30))

                # Añadir nota al summary indicando la conversión
                new_event.add('summary', f"{summary} · {madrid_dt.strftime('%H:%M')} MAD ({hour:02d}:{minute:02d} NY)")
                new_event.add('description', f"Original: {summary}\nConvertido de NY ({hour:02d}:{minute:02d}) a Madrid ({madrid_dt.strftime('%H:%M')})")
            else:
                # Sin hora en el título -> dejar como all-day
                new_event.add('dtstart', dtstart_prop.dt)
                if dtend_prop:
                    new_event.add('dtend', dtend_prop.dt)
        else:
            # Evento con hora normal - copiar tal cual
            new_event.add('dtstart', dtstart_prop.dt)
            if dtend_prop:
                new_event.add('dtend', dtend_prop.dt)

        new_cal.add_component(new_event)

    return new_cal.to_ical()


def update_local_ics():
    """Descarga, transforma y guarda el .ics local."""
    try:
        raw = download_ics()
        transformed = parse_ics_and_transform(raw)
        LOCAL_ICS_PATH.write_bytes(transformed)
        print(f"[{datetime.now().strftime('%H:%M:%S')}] .ics transformado guardado ({len(transformed)} bytes)")
        return True
    except Exception as e:
        print(f"[ERROR] Actualizando .ics: {e}")
        return False


class ICSHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/noticias.ics':
            if LOCAL_ICS_PATH.exists():
                self.send_response(200)
                self.send_header('Content-Type', 'text/calendar; charset=utf-8')
                self.send_header('Cache-Control', 'no-cache')
                self.end_headers()
                self.wfile.write(LOCAL_ICS_PATH.read_bytes())
            else:
                self.send_response(404)
                self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        # Silenciar logs del servidor HTTP
        pass


def run_server():
    server = HTTPServer(('127.0.0.1', LOCAL_SERVER_PORT), ICSHandler)
    print(f"[START] Servidor ICS local en http://127.0.0.1:{LOCAL_SERVER_PORT}/noticias.ics")
    server.serve_forever()


def main():
    if '--once' in sys.argv:
        update_local_ics()
        return

    acquire_lock()

    # Primera actualización
    update_local_ics()

    # Iniciar servidor HTTP en hilo separado
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()

    print(f"[START] sync_planner_news activo cada {POLL_INTERVAL}s...")
    while True:
        try:
            update_local_ics()
        except Exception as e:
            print(f"[ERROR] {e}")
        time.sleep(POLL_INTERVAL)


if __name__ == '__main__':
    main()