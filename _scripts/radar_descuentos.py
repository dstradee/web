#!/usr/bin/env python3
from __future__ import annotations
"""Radar de Descuentos de Fondeo - DSTRADE."""

# Lista ordenada de modelos candidatos activos para NVIDIA NIM

import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from typing import Any

import requests
from openai import OpenAI
from playwright.sync_api import Browser, sync_playwright

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "radar_props_config.json"
HASHES_PATH = BASE_DIR / "radar_hashes.json"
VISTOS_PATH = BASE_DIR / "descuentos_vistos.json"
PLANTILLA_PATH = BASE_DIR / "plantilla_descuento.html"
PLANTILLA_EXPIRADO_PATH = BASE_DIR / "plantilla_descuento_expirado.html"

DEFAULT_NVIDIA_BASE_URL = "https://integrate.api.nvidia.com/v1"
DEFAULT_NVIDIA_MODEL = "meta/llama-3.3-70b-instruct"
NVIDIA_CANDIDATE_MODELS = [
    "nvidia/llama-3.3-nemotron-super-49b-v1",
    "nvidia/llama-3.1-nemotron-70b-instruct",
    "qwen/qwen2.5-72b-instruct",
    "mistralai/mistral-small-24b-instruct",
    "google/gemma-2-27b-it",
    "meta/llama-3.1-70b-instruct",
    "meta/llama-3.3-70b-instruct",
]
GROQ_CANDIDATE_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
]
DEFAULT_NVIDIA_MODEL_FALLBACK = ["meta/llama-3.3-70b-instruct", "meta/llama3.3-70b-instruct"]
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)
MAX_TEXTO_CHARS = 6000

MESES_ES = {
    1: "ENE",
    2: "FEB",
    3: "MAR",
    4: "ABR",
    5: "MAY",
    6: "JUN",
    7: "JUL",
    8: "AGO",
    9: "SEP",
    10: "OCT",
    11: "NOV",
    12: "DIC",
}


def cargar_o_inicializar_json(ruta: Path, defecto: dict[str, Any]) -> dict[str, Any]:
    if not ruta.exists():
        guardar_json(ruta, defecto)
        return dict(defecto)

    contenido = ruta.read_text(encoding="utf-8").strip()
    if not contenido:
        guardar_json(ruta, defecto)
        return dict(defecto)

    data = json.loads(contenido)
    if not isinstance(data, dict):
        raise ValueError(f"El archivo {ruta} debe contener un objeto JSON válido.")
    return data


def guardar_json(ruta: Path, data: dict[str, Any]) -> None:
    ruta.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def fecha_actual_es(ahora: dt.datetime | None = None) -> str:
    fecha = ahora or dt.datetime.now(dt.timezone.utc)
    return f"{fecha.day:02d} {MESES_ES[fecha.month]} {fecha.year}"


def calcular_hash_sha256(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def limpiar_y_recortar_texto(fragmentos: list[str], limite: int = MAX_TEXTO_CHARS) -> str:
    lineas_vistas: set[str] = set()
    lineas_limpias: list[str] = []

    for bloque in fragmentos:
        if not bloque:
            continue
        for linea in bloque.splitlines():
            normalizada = re.sub(r"\s+", " ", linea).strip()
            if len(normalizada) < 2:
                continue
            clave = normalizada.lower()
            if clave in lineas_vistas:
                continue
            lineas_vistas.add(clave)
            lineas_limpias.append(normalizada)

    texto = "\n".join(lineas_limpias)
    return texto[:limite]


def sanitizar_condiciones(texto: str) -> str:
    limpio = re.sub(r"\s+", " ", str(texto or "")).strip()
    limpio = re.sub(r"\binstitucionales\b", "de evaluación", limpio, flags=re.IGNORECASE)
    limpio = re.sub(r"\binstitucional\b", "de evaluación", limpio, flags=re.IGNORECASE)
    if not limpio:
        return "Aplicable a cuentas de evaluación según condiciones vigentes."
    return limpio[:180]


def normalizar_codigo(codigo: Any) -> str:
    texto = str(codigo or "").strip().upper()
    if not texto or texto in {"NONE", "NULL", "N/A", "NA", "NO CODE", "SIN CODIGO", "SIN CÓDIGO"}:
        return "SIN CÓDIGO"
    return texto[:40]


def parsear_respuesta_ia(raw_text: str) -> dict[str, Any]:
    contenido = raw_text.strip()
    if contenido.startswith("```"):
        contenido = re.sub(r"^```(?:json)?\s*", "", contenido, flags=re.IGNORECASE)
        contenido = re.sub(r"\s*```$", "", contenido)

    match = re.search(r"\{.*\}", contenido, flags=re.DOTALL)
    if match:
        contenido = match.group(0)

    data = json.loads(contenido)

    raw_hay = data.get("hay_descuento", False)
    if isinstance(raw_hay, str):
        hay_descuento = raw_hay.strip().lower() in {"true", "1", "sí", "si", "yes"}
    else:
        hay_descuento = bool(raw_hay)

    raw_pct = data.get("porcentaje", 0)
    if isinstance(raw_pct, str):
        num_match = re.search(r"\d+", raw_pct)
        porcentaje = int(num_match.group(0)) if num_match else 0
    else:
        try:
            porcentaje = int(round(float(raw_pct)))
        except (TypeError, ValueError):
            porcentaje = 0

    porcentaje = max(0, min(porcentaje, 100))
    codigo = normalizar_codigo(data.get("codigo"))
    condiciones = sanitizar_condiciones(data.get("condiciones", ""))

    return {
        "hay_descuento": hay_descuento,
        "porcentaje": porcentaje,
        "codigo": codigo,
        "condiciones": condiciones,
    }


def extraer_texto_web(browser: Browser, url: str) -> str:
    context = browser.new_context(
        user_agent=USER_AGENT,
        viewport={"width": 1440, "height": 900},
        locale="en-US",
    )
    page = context.new_page()
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(3500)
        try:
            page.wait_for_load_state("networkidle", timeout=5000)
        except Exception:
            pass

        fragmentos: list[str] = page.evaluate(
            """() => {
                const selectoresPrioritarios = [
                    'header',
                    'nav',
                    '[class*="banner"]',
                    '[class*="promo"]',
                    '[class*="discount"]',
                    '[class*="offer"]',
                    '[class*="announcement"]',
                    '[class*="pricing"]',
                    '[class*="price"]',
                    '[id*="banner"]',
                    '[id*="promo"]',
                    'h1',
                    'h2',
                    'h3'
                ];
                const resultados = [];
                for (const sel of selectoresPrioritarios) {
                    const nodos = document.querySelectorAll(sel);
                    for (const nodo of nodos) {
                        const txt = (nodo.innerText || '').trim();
                        if (txt) resultados.push(txt);
                    }
                }
                if (document.body && document.body.innerText) {
                    resultados.push(document.body.innerText);
                }
                return resultados;
            }"""
        )
        return limpiar_y_recortar_texto(fragmentos, MAX_TEXTO_CHARS)
    finally:
        context.close()


def crear_cliente_openai(base_url: str, api_key: str | None = None) -> OpenAI:
    """Crea un cliente OpenAI (NVIDIA o Groq) según la API Key."""
    api_key_env = api_key or os.getenv("NVIDIA_API_KEY", "").strip()
    nvidia_base_url_env = os.getenv("NVIDIA_BASE_URL", "").strip()

    # Si la clave empieza por "gsk_" y no hay NVIDIA_BASE_URL explícita, usar Groq base_url
    if api_key_env.startswith("gsk_") and not nvidia_base_url_env:
        return OpenAI(
            base_url="https://api.groq.com/openai/v1",
            api_key=api_key_env,
            default_headers={
                "x-team": "DSTRADE",  # Groq-specific header for team quota tracking
            }
        )
    return OpenAI(base_url=base_url, api_key=api_key_env)


def obtener_modelos_activos(client: OpenAI, api_key: str) -> list[str]:
    """Obtiene la lista de modelos activos en la API y los ordena prioritariamente."""
    descartar = ["whisper", "tts", "guard", "embed", "rerank", "playai", "orpheus", "vision", "image", "ocr", "parse"]
    prioritarios = ["llama", "qwen", "gpt-oss", "kimi", "mistral", "gemma", "deepseek"]

    try:
        models_resp = client.models.list()
        m_ids = [m.id for m in models_resp.data if hasattr(m, "id") and m.id]
        
        # Descartar
        filtrados = [
            m_id for m_id in m_ids
            if not any(d in m_id.lower() for d in descartar)
        ]

        # Ordenar prioritarios primero
        def peso_prioridad(m_id: str) -> int:
            m_lower = m_id.lower()
            for idx, p in enumerate(prioritarios):
                if p in m_lower:
                    return idx
            return len(prioritarios) + 100

        filtrados.sort(key=peso_prioridad)
        return filtrados
    except Exception as exc:
        print(f"[AVISO] No se pudo obtener la lista de modelos de la API: {exc}")
        return []



# Cache para el modelo que funciona en la ejecución actual
_MODELO_ACTIVO_CACHE: str | None = None

def analizar_descuento_con_nvidia(
    client: OpenAI,
    modelo_inicial: str,
    empresa: str,
    texto_web: str,
    api_key: str = "",
) -> dict[str, Any]:
    global _MODELO_ACTIVO_CACHE
    
    system_prompt = (
        "Eres un analista de promociones de cuentas de fondeo de futuros. "
        "Analiza el texto extraído de la web y responde ÚNICAMENTE con un objeto JSON válido, "
        "sin texto adicional ni markdown. "
        "Regla estricta de vocabulario: está terminantemente prohibido usar la palabra "
        "'institucional' o 'institucionales' en cualquier campo."
    )

    user_prompt = (
        f"Empresa: {empresa}\n\n"
        "Extrae si existe un descuento o promoción activa visible en el texto. "
        "Devuelve exactamente este esquema JSON:\n"
        "{\n"
        '  "hay_descuento": boolean,\n'
        '  "porcentaje": integer (solo número entero, 0 si no hay porcentaje claro),\n'
        '  "codigo": string (código promocional en mayúsculas o "SIN CÓDIGO" si no requiere/no aparece),\n'
        '  "condiciones": string (resumen corto en español de máx. 14 palabras; PROHIBIDO usar "institucional" o "institucionales")\n'
        "}\n\n"
        f"Texto extraído:\n{texto_web}"
    )

    # Determinar candidatos
    if _MODELO_ACTIVO_CACHE:
        candidatos = [_MODELO_ACTIVO_CACHE]
    else:
        modelos_api = obtener_modelos_activos(client, api_key)
        print(f"[INFO] Modelos activos en API: {modelos_api}")
        
        candidatos = []
        if modelo_inicial and modelo_inicial in modelos_api:
            candidatos.append(modelo_inicial)
        
        # Añadir resto de modelos de la API
        for m in modelos_api:
            if m not in candidatos:
                candidatos.append(m)

        # Fallback de listas estáticas si la API no devolvió nada
        base_url = str(client.base_url).lower()
        if not candidatos:
            if "groq.com" in base_url:
                candidatos = list(GROQ_CANDIDATE_MODELS)
            else:
                candidatos = list(NVIDIA_CANDIDATE_MODELS)
                if modelo_inicial and modelo_inicial not in candidatos:
                    candidatos.insert(0, modelo_inicial)

    last_error = None
    for modelo in candidatos:
        try:
            response = client.chat.completions.create(
                model=modelo,
                temperature=0.1,
                max_tokens=300,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                response_format={"type": "json_object"},
            )
            contenido = response.choices[0].message.content or "{}"
            _MODELO_ACTIVO_CACHE = modelo  # Guardar el que funcionó
            return parsear_respuesta_ia(contenido)
        except Exception as exc:
            last_error = exc
            status_code = getattr(exc, "status_code", None)
            is_unavailable = False
            if status_code in (404, 410, 400, 403):
                is_unavailable = True
            
            error_msg = str(exc).lower()
            if any(x in error_msg for x in ["model not found", "not available", "not found", "410", "404", "400", "403"]):
                is_unavailable = True

            if is_unavailable:
                print(f"[AVISO] Modelo {modelo} no disponible, probando siguiente...")
                continue
            else:
                # Error real de otro tipo (quota, auth, etc.)
                raise exc
    
    if last_error:
        raise last_error
    return parsear_respuesta_ia("{}")




def renderizar_tarjeta_html(
    empresa: str,
    porcentaje: int,
    codigo: str,
    condiciones: str,
    fecha: str,
    plantilla_path: Path = PLANTILLA_PATH,
    descuento_texto: str | None = None,
) -> str:
    plantilla = plantilla_path.read_text(encoding="utf-8")
    descuento_final = descuento_texto or f"{porcentaje}% OFF"
    reemplazos = {
        "{{FECHA}}": html.escape(fecha),
        "{{EMPRESA}}": html.escape(empresa),
        "{{CONDICIONES}}": html.escape(condiciones),
        "{{DESCUENTO}}": html.escape(descuento_final),
        "{{CODIGO}}": html.escape(codigo),
    }
    resultado = plantilla
    for marcador, valor in reemplazos.items():
        resultado = resultado.replace(marcador, valor)
    return resultado


def generar_png_descuento(browser: Browser, html_contenido: str, ruta_png: Path) -> None:
    context = browser.new_context(
        viewport={"width": 1200, "height": 630},
        device_scale_factor=1,
    )
    page = context.new_page()
    try:
        page.set_content(html_contenido, wait_until="networkidle", timeout=30000)
        page.evaluate("() => document.fonts ? document.fonts.ready : Promise.resolve()")
        page.wait_for_timeout(300)
        page.screenshot(path=str(ruta_png), full_page=False)
    finally:
        context.close()


def enviar_a_discord(
    webhook_url: str,
    empresa: str,
    porcentaje: int,
    codigo: str,
    condiciones: str,
    enlace: str,
    ruta_png: Path,
) -> None:
    mensaje = (
        f"🚨 **Radar DSTRADE · {empresa}**\n"
        f"**Descuento:** {porcentaje}% OFF | **Código:** `{codigo}`\n"
        f"**Condiciones:** {condiciones}\n"
        f"🔗 {enlace}"
    )

    with ruta_png.open("rb") as img_file:
        response = requests.post(
            webhook_url,
            data={"payload_json": json.dumps({"content": mensaje}, ensure_ascii=False)},
            files={"file": (f"descuento_{empresa.lower().replace(' ', '_')}.png", img_file, "image/png")},
            timeout=30,
        )
    response.raise_for_status()


def enviar_expirado_a_discord(
    webhook_url: str,
    empresa: str,
    descuento: str,
    codigo: str,
    enlace: str,
    ruta_png: Path,
) -> None:
    mensaje = (
        f"⏹️ **Promoción Finalizada · {empresa}**\n"
        f"La oferta de **{descuento}** (código `{codigo}`) ya no está disponible en la web oficial.\n"
        f"🔗 {enlace}"
    )

    with ruta_png.open("rb") as img_file:
        response = requests.post(
            webhook_url,
            data={"payload_json": json.dumps({"content": mensaje}, ensure_ascii=False)},
            files={"file": (f"expirado_{empresa.lower().replace(' ', '_')}.png", img_file, "image/png")},
            timeout=30,
        )
    response.raise_for_status()


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Radar de Descuentos de Fondeo para DSTRADE."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Muestra resultados en consola sin enviar notificaciones a Discord ni guardar cambios permanentes.",
    )
    parser.add_argument(
        "--forzar",
        action="store_true",
        help="Ignora los hashes guardados para forzar la llamada a la API de NVIDIA.",
    )
    return parser


def main() -> int:
    args = construir_parser().parse_args()

    if not CONFIG_PATH.exists():
        print(f"[ERROR] No existe el archivo de configuración: {CONFIG_PATH}", file=sys.stderr)
        return 1

    if not PLANTILLA_PATH.exists():
        print(f"[ERROR] No existe la plantilla HTML: {PLANTILLA_PATH}", file=sys.stderr)
        return 1

    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    descuento_minimo = int(config.get("descuento_minimo_porcentaje", 35))
    empresas = config.get("empresas", [])

    radar_hashes = cargar_o_inicializar_json(HASHES_PATH, {})
    descuentos_vistos = cargar_o_inicializar_json(VISTOS_PATH, {})

    nvidia_api_key = os.getenv("NVIDIA_API_KEY", "").strip()
    nvidia_base_url = os.getenv("NVIDIA_BASE_URL", "").strip() or DEFAULT_NVIDIA_BASE_URL
    nvidia_model = os.getenv("NVIDIA_MODEL", "").strip() or DEFAULT_NVIDIA_MODEL
    discord_webhook = os.getenv("DISCORD_WEBHOOK_DESCUENTOS", "").strip()

    openai_client: OpenAI | None = None
    fecha_hoy = fecha_actual_es()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for item in empresas:
                nombre = str(item.get("nombre", "")).strip()
                url = str(item.get("url", "")).strip()
                enlace = str(item.get("enlace", url)).strip()

                if not nombre or not url:
                    continue

                print(f"\n[RADAR] Analizando {nombre} ({url})...")
                try:
                    texto_web = extraer_texto_web(browser, url)
                except Exception as exc:
                    print(f"[AVISO] No se pudo extraer {nombre}: {exc}")
                    continue

                if not texto_web:
                    print(f"[AVISO] Texto vacío en {nombre}; se omite.")
                    continue

                nuevo_hash = calcular_hash_sha256(texto_web)
                hash_anterior = radar_hashes.get(nombre)

                if not args.forzar and hash_anterior == nuevo_hash:
                    hubo_reset = False
                    for reg in descuentos_vistos.values():
                        if isinstance(reg, dict) and reg.get("empresa") == nombre and reg.get("activo", True):
                            if int(reg.get("ausencias_seguidas", 0)) != 0:
                                reg["ausencias_seguidas"] = 0
                                hubo_reset = True
                    if hubo_reset and not args.dry_run:
                        guardar_json(VISTOS_PATH, descuentos_vistos)
                    print(f"[SALTO] Sin cambios en {nombre} (hash coincide). Ahorrando llamada NVIDIA.")
                    continue

                if not nvidia_api_key:
                    print("[ERROR] Falta la variable de entorno NVIDIA_API_KEY.", file=sys.stderr)
                    return 1

                if openai_client is None:
                    openai_client = crear_cliente_openai(nvidia_base_url, nvidia_api_key)

                try:
                    analisis = analizar_descuento_con_nvidia(
                        client=openai_client,
                        modelo_inicial=nvidia_model,
                        empresa=nombre,
                        texto_web=texto_web,
                        api_key=nvidia_api_key,
                    )
                except Exception as exc:
                    print(f"[ERROR] Falló análisis NVIDIA para {nombre}: {exc}")
                    print(f"[INFO] Cuerpo del error: {getattr(exc, 'body', '')}")
                    continue

                if not args.dry_run:
                    radar_hashes[nombre] = nuevo_hash
                    guardar_json(HASHES_PATH, radar_hashes)

                hay_descuento = analisis["hay_descuento"]
                porcentaje = analisis["porcentaje"]
                codigo = analisis["codigo"]
                condiciones = analisis["condiciones"]

                print(
                    f"[IA] {nombre} -> hay_descuento={hay_descuento}, "
                    f"porcentaje={porcentaje}%, codigo={codigo}, condiciones='{condiciones}'"
                )

                # Seguimiento de ofertas previas activas de esta empresa
                cambio_vistos = False
                for clave_prev, reg in list(descuentos_vistos.items()):
                    if not isinstance(reg, dict) or reg.get("empresa") != nombre:
                        continue
                    if not reg.get("activo", True):
                        continue

                    codigo_prev = normalizar_codigo(reg.get("codigo"))
                    sigue_vigente = bool(
                        hay_descuento and porcentaje >= descuento_minimo and codigo == codigo_prev
                    )

                    if sigue_vigente:
                        if int(reg.get("ausencias_seguidas", 0)) != 0:
                            reg["ausencias_seguidas"] = 0
                            cambio_vistos = True
                    else:
                        ausencias = int(reg.get("ausencias_seguidas", 0)) + 1
                        reg["ausencias_seguidas"] = ausencias
                        cambio_vistos = True
                        print(f"[SEGUIMIENTO] {clave_prev} ausente ({ausencias}/2).")

                        if ausencias >= 3:
                            desc_prev = str(reg.get("descuento") or f"{reg.get('porcentaje', 0)}% OFF")
                            cond_prev = sanitizar_condiciones(reg.get("condiciones", ""))
                            url_prev = str(reg.get("url") or reg.get("enlace") or enlace)
                            if PLANTILLA_EXPIRADO_PATH.exists():
                                html_exp = renderizar_tarjeta_html(
                                    empresa=nombre,
                                    porcentaje=int(reg.get("porcentaje", 0)),
                                    codigo=codigo_prev,
                                    condiciones=cond_prev,
                                    fecha=fecha_hoy,
                                    plantilla_path=PLANTILLA_EXPIRADO_PATH,
                                    descuento_texto=desc_prev,
                                )
                                tmp_exp = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
                                tmp_exp_path = Path(tmp_exp.name)
                                tmp_exp.close()
                                try:
                                    generar_png_descuento(browser, html_exp, tmp_exp_path)
                                    if args.dry_run:
                                        print(f"[DRY-RUN] Promoción finalizada -> {clave_prev}")
                                    else:
                                        if not discord_webhook:
                                            print(
                                                "[ERROR] Falta la variable de entorno DISCORD_WEBHOOK_DESCUENTOS.",
                                                file=sys.stderr,
                                            )
                                            return 1
                                        enviar_expirado_a_discord(
                                            webhook_url=discord_webhook,
                                            empresa=nombre,
                                            descuento=desc_prev,
                                            codigo=codigo_prev,
                                            enlace=url_prev,
                                            ruta_png=tmp_exp_path,
                                        )
                                        reg["activo"] = False
                                        print(f"[EXPIRADO] Notificado en Discord y marcado inactivo: {clave_prev}")
                                finally:
                                    if tmp_exp_path.exists():
                                        tmp_exp_path.unlink()

                if cambio_vistos and not args.dry_run:
                    guardar_json(VISTOS_PATH, descuentos_vistos)

                if not hay_descuento or porcentaje < descuento_minimo:
                    print(
                        f"[INFO] {nombre} no alcanza el mínimo ({descuento_minimo}%) o no tiene descuento activo."
                    )
                    continue

                clave_visto = f"{nombre}_{porcentaje}_{codigo}"
                if clave_visto in descuentos_vistos:
                    print(f"[INFO] Descuento ya notificado previamente: {clave_visto}")
                    continue

                html_final = renderizar_tarjeta_html(
                    empresa=nombre,
                    porcentaje=porcentaje,
                    codigo=codigo,
                    condiciones=condiciones,
                    fecha=fecha_hoy,
                )

                tmp_file = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
                tmp_png_path = Path(tmp_file.name)
                tmp_file.close()

                try:
                    generar_png_descuento(browser, html_final, tmp_png_path)

                    if args.dry_run:
                        tamano_kb = tmp_png_path.stat().st_size / 1024
                        print(
                            f"[DRY-RUN] Listo para Discord -> clave={clave_visto} | "
                            f"PNG={tamano_kb:.1f} KB | enlace={enlace}"
                        )
                    else:
                        if not discord_webhook:
                            print(
                                "[ERROR] Falta la variable de entorno DISCORD_WEBHOOK_DESCUENTOS.",
                                file=sys.stderr,
                            )
                            return 1

                        enviar_a_discord(
                            webhook_url=discord_webhook,
                            empresa=nombre,
                            porcentaje=porcentaje,
                            codigo=codigo,
                            condiciones=condiciones,
                            enlace=enlace,
                            ruta_png=tmp_png_path,
                        )
                        descuentos_vistos[clave_visto] = {
                            "empresa": nombre,
                            "porcentaje": porcentaje,
                            "descuento": f"{porcentaje}% OFF",
                            "codigo": codigo,
                            "condiciones": condiciones,
                            "url": url,
                            "enlace": enlace,
                            "fecha": fecha_hoy,
                            "activo": True,
                            "ausencias_seguidas": 0,
                            "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                        }
                        guardar_json(VISTOS_PATH, descuentos_vistos)
                        print(f"[OK] Publicado en Discord y guardado en descuentos_vistos.json: {clave_visto}")
                finally:
                    if tmp_png_path.exists():
                        tmp_png_path.unlink()
        finally:
            browser.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
