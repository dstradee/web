import re

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Add the translation function before build_portada
translation_func = '''def traducir_titulo_si_ingles(titulo: str) -> str:
    """Traduce títulos comunes en inglés al español si están en inglés."""
    traducciones = {
        "I STUDIED ORDER FLOW TRADING FOR 5 YEARS FOOTPRINT CHARTS BEAT EVERYTHING": "ESTUDIE ORDER FLOW TRADING DURANTE 5 AÑOS: LOS FOOTPRINT CHARTS SUPERAN A TODO",
        "HOW I READ STACKED IMBALANCES ON A FOOTPRINT": "CÓMO LEO DESEQUILIBRIOS APILADOS EN UN FOOTPRINT",
    }
    # Si el título está en mayúsculas y parece inglés, intentar traducir
    if titulo.upper() == titulo and len(titulo.split()) > 3:
        for eng, esp in traducciones.items():
            if eng.upper() in titulo.upper():
                return titulo.upper().replace(eng.upper(), esp.upper())
    return titulo


'''

# Find the build_portada function and insert translation function before it
content = content.replace(
    'def build_portada(titulo: str, research: dict, episode_type: str) -> dict:',
    translation_func + 'def build_portada(titulo: str, research: dict, episode_type: str) -> dict:'
)

# Update build_portada to use translation
old_build_portada = '''def build_portada(titulo: str, research: dict, episode_type: str) -> dict:
    subtitulos = {
        'stacked_imbalance': "Lectura avanzada de desequilibrios apilados en Footprint: identificación, interpretación y aplicación práctica.",
        'footprint_general': "Fundamentos de lectura de Footprint: desequilibrios, absorción y estructura de mercado.",
        'order_flow_general': "Fundamentos de Order Flow: microestructura, liquidez y lectura de mercado."
    }

    return {
        "id": 1,
        "tipo": "portada",
        "titulo": titulo,
        "subtitulo": subtitulos.get(episode_type, subtitulos['order_flow_general']),
        "datos": {
            "etiqueta": "EPISODIO EDUCATIVO · ORDER FLOW",
            "mercado": "Futuros (NQ, ES, CL, GC)",
            "enfoque": "Microestructura, Liquidez, Footprint, Volume Profile"
        },'''

new_build_portada = '''def build_portada(titulo: str, research: dict, episode_type: str) -> dict:
    subtitulos = {
        'stacked_imbalance': "Lectura avanzada de desequilibrios apilados en Footprint: identificación, interpretación y aplicación práctica.",
        'footprint_general': "Fundamentos de lectura de Footprint: desequilibrios, absorción y estructura de mercado.",
        'order_flow_general': "Fundamentos de Order Flow: microestructura, liquidez y lectura de mercado."
    }

    titulo_traducido = traducir_titulo_si_ingles(titulo)

    return {
        "id": 1,
        "tipo": "portada",
        "titulo": titulo_traducido,
        "subtitulo": subtitulos.get(episode_type, subtitulos['order_flow_general']),
        "datos": {
            "etiqueta": "EPISODIO EDUCATIVO · ORDER FLOW",
            "mercado": "Futuros (NQ, ES, CL, GC)",
            "enfoque": "Microestructura, Liquidez, Footprint, Volume Profile"
        },'''

content = content.replace(old_build_portada, new_build_portada)

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done")