import re

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the glossary - remove fonetica field
old_glossary = '''def build_glosario_tecnico(episode_type: str) -> dict:
    if episode_type == 'stacked_imbalance':
        definiciones = [
            {"termino": "Stacked Imbalance", "fonetica": "stekt imbalans", "descripcion": "Secuencia de tres o mas niveles consecutivos con desequilibrio en la misma direccion (ej. Ask > 3x Bid en tres ticks seguidos). Indica iniciativa agresiva sostenida.", "ejemplo": "Stacked Imbalance alcista en el Footprint confirma la ruptura del VAH."},
            {"termino": "Single Prints", "fonetica": "sing-gol prints", "descripcion": "Niveles de precio donde solo se negocio en un lado (solo Bid o solo Ask) sin contrapartida en el otro lado. Indica iniciativa agresiva sin pausa.", "ejemplo": "Single Prints consecutivos acompañando un Stacked Imbalance confirman iniciativa agresiva sin pausa."},
            {"termino": "Absorcion", "fonetica": "absorpsion", "descripcion": "Situacion donde entra gran volumen agresivo en un nivel pero el precio no avanza, porque la liquidez pasiva lo absorbe. Senal de rechazo y posible giro.", "ejemplo": "Vimos absorcion clara en el VAH: 300 contratos comprados y precio estancado."},
            {"termino": "CVD Divergence", "fonetica": "si-vi-di daiver-yens", "descripcion": "Divergencia entre el Cumulative Volume Delta y el precio. Si el precio hace maximos crecientes pero el CVD hace maximos decrecientes, hay agotamiento comprador.", "ejemplo": "Stacked Imbalance alcista con CVD divergente senala absorcion y probable giro."},
            {"termino": "LVN / HVN", "fonetica": "el-vi-en / aich-vi-en", "descripcion": "Low Volume Node / High Volume Node. Niveles de precio con volumen anormalmente bajo (rechazo rapido) o alto (aceptacion/estancia).", "ejemplo": "Stacked Imbalance atravesando un LVN tiene alta probabilidad de continuidad direccional."}
        ]
        titulo = "GLOSARIO TECNICO: TERMINOS CLAVE DE STACKED IMBALANCE"
        subtitulo = "Definiciones precisas para operar desequilibrios apilados con precision."
    elif episode_type == 'footprint_general':
        definiciones = [
            {"termino": "Order Flow", "fonetica": "order flou", "descripcion": "Flujo total de ordenes que llegan al mercado. Incluye ordenes limite (pasivas) y ordenes a mercado (agresivas). Es la materia prima del analisis de microestructura.", "ejemplo": "El Order Flow del Nasdaq hoy muestra absorcion clara en el POC."},
            {"termino": "Footprint", "fonetica": "futprint", "descripcion": "Grafico que separa el volumen ejecutado en el Bid (ventas agresivas) y en el Ask (compras agresivas) dentro de cada vela. Revela la intencion real detras del precio.", "ejemplo": "El Footprint muestra absorcion clara en el maximo de la sesion."},
            {"termino": "POC", "fonetica": "pi-ou-si", "descripcion": "Point of Control. Nivel de precio donde se negocio el mayor volumen en el periodo analizado. Zona de maxima aceptacion y equilibrio entre compradores y vendedores.", "ejemplo": "El precio regresa al POC tras la expansion matutina."},
            {"termino": "Absorcion", "fonetica": "absorpsion", "descripcion": "Situacion donde entra gran volumen agresivo en un nivel pero el precio no avanza, porque la liquidez pasiva lo absorbe. Senal de rechazo y posible giro.", "ejemplo": "Vimos absorcion clara en el VAH: 300 contratos comprados y precio estancado."},
            {"termino": "Stacked Imbalance", "fonetica": "stekt imbalans", "descripcion": "Secuencia de tres o mas niveles consecutivos con desequilibrio en la misma direccion (ej. Ask > 3x Bid en tres ticks seguidos). Indica iniciativa agresiva sostenida.", "ejemplo": "Stacked Imbalance alcista en el Footprint confirma la ruptura del VAH."}
        ]
        titulo = "GLOSARIO TECNICO: TERMINOS CLAVE DE ORDER FLOW"
        subtitulo = "Definiciones precisas para operar con precision."
    else:
        definiciones = [
            {"termino": "Order Flow", "fonetica": "order flou", "descripcion": "Flujo total de ordenes que llegan al mercado. Incluye ordenes limite (pasivas) y ordenes a mercado (agresivas). Es la materia prima del analisis de microestructura.", "ejemplo": "El Order Flow del Nasdaq hoy muestra absorcion clara en el POC."},
            {"termino": "Footprint", "fonetica": "futprint", "descripcion": "Grafico que separa el volumen ejecutado en el Bid (ventas agresivas) y en el Ask (compras agresivas) dentro de cada vela. Revela la intencion real detras del precio.", "ejemplo": "El Footprint muestra absorcion clara en el maximo de la sesion."},
            {"termino": "POC", "fonetica": "pi-ou-si", "descripcion": "Point of Control. Nivel de precio donde se negocio el mayor volumen en el periodo analizado. Zona de maxima aceptacion y equilibrio entre compradores y vendedores.", "ejemplo": "El precio regresa al POC tras la expansion matutina."},
            {"termino": "Absorcion", "fonetica": "absorpsion", "descripcion": "Situacion donde entra gran volumen agresivo en un nivel pero el precio no avanza, porque la liquidez pasiva lo absorbe. Senal de rechazo y posible giro.", "ejemplo": "Vimos absorcion clara en el VAH: 300 contratos comprados y precio estancado."},
            {"termino": "Stacked Imbalance", "fonetica": "stekt imbalans", "descripcion": "Secuencia de tres o mas niveles consecutivos con desequilibrio en la misma direccion (ej. Ask > 3x Bid en tres ticks seguidos). Indica iniciativa agresiva sostenida.", "ejemplo": "Stacked Imbalance alcista en el Footprint confirma la ruptura del VAH."}
        ]
        titulo = "GLOSARIO TECNICO: TERMINOS CLAVE DE ORDER FLOW"
        subtitulo = "Definiciones precisas para operar con precision."'''

new_glossary = '''def build_glosario_tecnico(episode_type: str) -> dict:
    if episode_type == 'stacked_imbalance':
        definiciones = [
            {"termino": "Stacked Imbalance", "descripcion": "Secuencia de tres o mas niveles consecutivos con desequilibrio en la misma direccion (ej. Ask > 3x Bid en tres ticks seguidos). Indica iniciativa agresiva sostenida.", "ejemplo": "Stacked Imbalance alcista en el Footprint confirma la ruptura del VAH."},
            {"termino": "Single Prints", "descripcion": "Niveles de precio donde solo se negocio en un lado (solo Bid o solo Ask) sin contrapartida en el otro lado. Indica iniciativa agresiva sin pausa.", "ejemplo": "Single Prints consecutivos acompañando un Stacked Imbalance confirman iniciativa agresiva sin pausa."},
            {"termino": "Absorcion", "descripcion": "Situacion donde entra gran volumen agresivo en un nivel pero el precio no avanza, porque la liquidez pasiva lo absorbe. Senal de rechazo y posible giro.", "ejemplo": "Vimos absorcion clara en el VAH: 300 contratos comprados y precio estancado."},
            {"termino": "CVD Divergence", "descripcion": "Divergencia entre el Cumulative Volume Delta y el precio. Si el precio hace maximos crecientes pero el CVD hace maximos decrecientes, hay agotamiento comprador.", "ejemplo": "Stacked Imbalance alcista con CVD divergente senala absorcion y probable giro."},
            {"termino": "LVN / HVN", "descripcion": "Low Volume Node / High Volume Node. Niveles de precio con volumen anormalmente bajo (rechazo rapido) o alto (aceptacion/estancia).", "ejemplo": "Stacked Imbalance atravesando un LVN tiene alta probabilidad de continuidad direccional."}
        ]
        titulo = "GLOSARIO TECNICO: TERMINOS CLAVE DE STACKED IMBALANCE"
        subtitulo = "Definiciones precisas para operar desequilibrios apilados con precision."
    elif episode_type == 'footprint_general':
        definiciones = [
            {"termino": "Order Flow", "descripcion": "Flujo total de ordenes que llegan al mercado. Incluye ordenes limite (pasivas) y ordenes a mercado (agresivas). Es la materia prima del analisis de microestructura.", "ejemplo": "El Order Flow del Nasdaq hoy muestra absorcion clara en el POC."},
            {"termino": "Footprint", "descripcion": "Grafico que separa el volumen ejecutado en el Bid (ventas agresivas) y en el Ask (compras agresivas) dentro de cada vela. Revela la intencion real detras del precio.", "ejemplo": "El Footprint muestra absorcion clara en el maximo de la sesion."},
            {"termino": "POC", "descripcion": "Point of Control. Nivel de precio donde se negocio el mayor volumen en el periodo analizado. Zona de maxima aceptacion y equilibrio entre compradores y vendedores.", "ejemplo": "El precio regresa al POC tras la expansion matutina."},
            {"termino": "Absorcion", "descripcion": "Situacion donde entra gran volumen agresivo en un nivel pero el precio no avanza, porque la liquidez pasiva lo absorbe. Senal de rechazo y posible giro.", "ejemplo": "Vimos absorcion clara en el VAH: 300 contratos comprados y precio estancado."},
            {"termino": "Stacked Imbalance", "descripcion": "Secuencia de tres o mas niveles consecutivos con desequilibrio en la misma direccion (ej. Ask > 3x Bid en tres ticks seguidos). Indica iniciativa agresiva sostenida.", "ejemplo": "Stacked Imbalance alcista en el Footprint confirma la ruptura del VAH."}
        ]
        titulo = "GLOSARIO TECNICO: TERMINOS CLAVE DE ORDER FLOW"
        subtitulo = "Definiciones precisas para operar con precision."
    else:
        definiciones = [
            {"termino": "Order Flow", "descripcion": "Flujo total de ordenes que llegan al mercado. Incluye ordenes limite (pasivas) y ordenes a mercado (agresivas). Es la materia prima del analisis de microestructura.", "ejemplo": "El Order Flow del Nasdaq hoy muestra absorcion clara en el POC."},
            {"termino": "Footprint", "descripcion": "Grafico que separa el volumen ejecutado en el Bid (ventas agresivas) y en el Ask (compras agresivas) dentro de cada vela. Revela la intencion real detras del precio.", "ejemplo": "El Footprint muestra absorcion clara en el maximo de la sesion."},
            {"termino": "POC", "descripcion": "Point of Control. Nivel de precio donde se negocio el mayor volumen en el periodo analizado. Zona de maxima aceptacion y equilibrio entre compradores y vendedores.", "ejemplo": "El precio regresa al POC tras la expansion matutina."},
            {"termino": "Absorcion", "descripcion": "Situacion donde entra gran volumen agresivo en un nivel pero el precio no avanza, porque la liquidez pasiva lo absorbe. Senal de rechazo y posible giro.", "ejemplo": "Vimos absorcion clara en el VAH: 300 contratos comprados y precio estancado."},
            {"termino": "Stacked Imbalance", "descripcion": "Secuencia de tres o mas niveles consecutivos con desequilibrio en la misma direccion (ej. Ask > 3x Bid en tres ticks seguidos). Indica iniciativa agresiva sostenida.", "ejemplo": "Stacked Imbalance alcista en el Footprint confirma la ruptura del VAH."}
        ]
        titulo = "GLOSARIO TECNICO: TERMINOS CLAVE DE ORDER FLOW"
        subtitulo = "Definiciones precisas para operar con precision."'''

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(old_glossary, new_glossary)

with open('X:\DSTRADE\_scripts\generar_episodio_yt.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Glossary fixed - fonetica removed")