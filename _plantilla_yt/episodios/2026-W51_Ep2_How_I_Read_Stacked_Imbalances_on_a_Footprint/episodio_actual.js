window.EPISODIO_EXTERNO = {
  "titulo": "CÓMO LEO DESEQUILIBRIOS APILADOS EN UN FOOTPRINT",
  "marca": "DSTRADE",
  "diapositivas": [
    {
      "id": 1,
      "tipo": "portada",
      "titulo": "CÓMO LEO DESEQUILIBRIOS APILADOS EN UN FOOTPRINT",
      "subtitulo": "Lectura avanzada de desequilibrios apilados en Footprint: identificación, interpretación y aplicación práctica.",
      "datos": {
        "etiqueta": "EPISODIO EDUCATIVO · ORDER FLOW",
        "mercado": "Futuros (NQ, ES, CL, GC)",
        "enfoque": "Microestructura, Liquidez, Footprint, Volume Profile"
      },
      "guion_teleprompter": "Bienvenidos a DSTRADE. En este episodio vamos a explorar How I Read Stacked Imbalances on a Footprint, un concepto fundamental para entender como se mueve realmente el precio en los mercados de futuros. No nos basaremos en indicadores rezagados, sino en la microestructura real: quien compra, quien vende, y por que el precio se desplaza de un tick a otro. La lectura del mercado a traves del Order Flow nos permite ver lo que los indicadores tradicionales no muestran: la intencion real de los participantes, la lucha entre compradores y vendedores en cada nivel de precio, y la dinamica que genera el movimiento. Vamos a desglosar los conceptos fundamentales, analizar como leer el Footprint, el DOM y el Volume Profile, y entender como aplicar esto en nuestra operativa diaria. No buscamos promesas de rentabilidad ni metodos magicos, sino una comprension profunda de la mecanica del mercado. El Order Flow es la ventana a la intencion real de los participantes: nos muestra quien compra, quien vende, con que urgencia, y en que niveles. Cuando leemos el Footprint, vemos dentro de cada vela: separa el volumen ejecutado en el Bid de las ventas agresivas, del volumen en el Ask de las compras agresivas. El Delta nos da el balance neto por vela, y el CVD nos muestra la intencion acumulada de los grandes participantes a lo largo de la sesion. El Volume Profile nos dice donde se ha negociado mas volumen: el POC marca el punto de control, el VAH y VAL delimitan la zona de valor. El DOM nos muestra la liquidez en tiempo real. Todo esto junto forma un mapa completo de la subasta. En este episodio, basandonos en la investigacion del video \"How I Read Stacked Imbalances on a Footprint\" del canal Christopher Creamer | Orderflow Trader, vamos a desarrollar estos conceptos con profundidad tecnica y ejemplos practicos. No buscamos promesas de rentabilidad ni metodos magicos, sino una comprension profunda y aplicable de la mecanica del mercado para que puedas operar con claridad y precision."
    },
    {
      "id": 2,
      "tipo": "concept-card",
      "titulo": "FUNDAMENTOS DE STACKED IMBALANCE",
      "subtitulo": "Que son, como se forman y por que revelan la iniciativa agresiva real.",
      "datos": {
        "kicker": "FUNDAMENTOS DE STACKED IMBALANCE",
        "conceptos": [
          {
            "icono": "📊",
            "titulo": "Liquidez Pasiva y Agresiva",
            "descripcion": "La base de todo Stacked Imbalance: la liquidez pasiva descansa en el libro (BID/ASK) esperando contrapartida, mientras la agresion a mercado cruza el spread y consume esa liquidez. El desequilibrio ocurre cuando la agresion supera ampliamente a la liquidez disponible en un lado.",
            "tags": [
              "BID",
              "ASK",
              "DESEQUILIBRIO"
            ]
          },
          {
            "icono": "⚡",
            "titulo": "Desequilibrio Diagonal",
            "descripcion": "En el Footprint, la lectura es diagonal: el Bid de un precio se compara con el Ask del tick superior. Un Stacked Imbalance ocurre cuando este desequilibrio se repite en tres o mas niveles consecutivos en la misma direccion.",
            "tags": [
              "DIAGONAL",
              "STACKED",
              "CONSECUTIVO"
            ]
          },
          {
            "icono": "🔄",
            "titulo": "Delta y CVD en Imbalances",
            "descripcion": "El Delta por vela confirma la direccion del desequilibrio. El CVD (Cumulative Volume Delta) revela si la iniciativa agresiva es sostenida o momentanea. Un CVD divergente del precio durante un Stacked Imbalance senala agotamiento.",
            "tags": [
              "DELTA",
              "CVD",
              "DIVERGENCIA"
            ]
          }
        ]
      },
      "guion_teleprompter": "Para entender los Stacked Imbalances, primero hay que separar dos fuerzas opuestas que conviven en el libro de ordenes. La liquidez pasiva son ordenes limite que esperan pacientemente un precio fijo en el BID o en el ASK. Son los participantes que proporcionan profundidad al mercado. La agresion a mercado son ordenes que cruzan el spread al instante, consumen esa liquidez y obligan al precio a desplazarse al siguiente tick. No hay movimiento de precio sin consumo de liquidez. Un Stacked Imbalance ocurre cuando la agresion supera ampliamente a la liquidez pasiva en tres o mas niveles consecutivos en la misma direccion. En el Footprint, leemos esto en diagonal: el Bid de un precio se compara con el Ask del tick superior. Si el Ask supera ampliamente al Bid en tres o mas niveles consecutivos, hay Stacked Imbalance alcista. Si el Bid supera al Ask, hay Stacked Imbalance bajista. El Delta por vela nos dice el balance neto de agresividad. Un Delta positivo sostenido indica presion compradora real. El CVD nos da el contexto temporal: si el CVD hace maximos crecientes mientras el precio hace maximos decrecientes, hay divergencia bajista. Si el CVD hace minimos decrecientes mientras el precio hace minimos crecientes, hay divergencia alcista. Estas divergencias durante un Stacked Imbalance son senales de alerta temprana de posible agotamiento o continuacion."
    },
    {
      "id": 3,
      "tipo": "comparativa",
      "titulo": "LECTURA SUPERFICIAL VS LECTURA PROFUNDA",
      "subtitulo": "Lo que muestra una lectura superficial frente a lo que revela el analisis contextual profundo.",
      "datos": {
        "izquierda": {
          "etiqueta": "LECTURA SUPERFICIAL",
          "titulo": "ERRORES COMUNES AL LEER STACKED IMBALANCE",
          "items": [
            "Ve un desequilibrio y asume que el precio ira en esa direccion indefinidamente.",
            "No distingue entre un Stacked Imbalance genuino y un desequilibrio momentaneo de una sola vela.",
            "Ignora el contexto del Volume Profile (POC, VAH, VAL) donde ocurre el imbalance.",
            "Entrada inmediata sin validar CVD ni absorcion en el extremo opuesto."
          ]
        },
        "derecha": {
          "etiqueta": "LECTURA CON CONTEXTO",
          "titulo": "LECTURA CORRECTA DE STACKED IMBALANCE",
          "items": [
            "Valida que sean tres o mas niveles consecutivos con desequilibrio en la misma direccion.",
            "Analiza el CVD: ¿acompaña la direccion del imbalance o diverge?",
            "Verifica el contexto: ¿ocurre en POC, VAH, VAL, LVN, HVN?",
            "Espera pullback a zona de liquidez o confirmacion de CVD antes de entrar."
          ]
        }
      },
      "guion_teleprompter": "Cuando miramos un Footprint y vemos un desequilibrio claro, el error mas comun es asumir que el precio continuara en esa direccion sin mas. Un Stacked Imbalance genuino requiere tres o mas niveles consecutivos con desequilibrio en la misma direccion. Pero no basta con verlo: hay que validar el contexto. El CVD debe acompañar la direccion del imbalance. Si el CVD diverge, hay agotamiento. El Volume Profile nos dice donde estamos: un Stacked Imbalance en el POC tiene distinta implicacion que uno en el VAH o en un LVN. La lectura superficial ve numeros; la lectura profunda ve contexto, CVD, Volume Profile y estructura de mercado. La diferencia entre reaccionar a un numero y entender lo que ese numero significa en contexto es la diferencia entre operar por intuicion y operar por estructura."
    },
    {
      "id": 4,
      "tipo": "proceso",
      "titulo": "ANATOMÍA DE UN DESPLAZAMIENTO DE PRECIO",
      "subtitulo": "Secuencia exacta desde el reposo de liquidez hasta el cambio de cotizacion.",
      "datos": {
        "pasos": [
          {
            "numero": "01",
            "titulo": "LIQUIDEZ PASIVA",
            "descripcion": "Órdenes limite descansan en BID y ASK esperando contrapartida a precio fijo."
          },
          {
            "numero": "02",
            "titulo": "INICIATIVA AGRESIVA",
            "descripcion": "Entran ordenes Market con urgencia aceptando pagar el ASK o vender directo al BID."
          },
          {
            "numero": "03",
            "titulo": "CONSUMO DEL NIVEL",
            "descripcion": "Los contratos agresivos agotan la totalidad de contratos disponibles en ese tick."
          },
          {
            "numero": "04",
            "titulo": "DESPLAZAMIENTO",
            "descripcion": "Sin liquidez restante, la subasta salta al siguiente precio disponible."
          }
        ]
      },
      "guion_teleprompter": "Todo desplazamiento de precio sigue siempre cuatro fases ineludibles. Primero, la liquidez pasiva se coloca en el libro mediante ordenes limite en BID y ASK. Segundo, entra un participante agresivo a mercado buscando ejecucion inmediata. Tercero, esa agresividad consume todos los contratos disponibles en ese nivel de precio. Cuarto, al quedarse vacio el escalon, la subasta no tiene mas remedio que saltar al siguiente tick disponible. Entender esta secuencia te permite anticipar donde se detendra el precio."
    },
    {
      "id": 5,
      "tipo": "footprint",
      "titulo": "STACKED IMBALANCE: ANATOMIA DE UN DESEQUILIBRIO SOSTENIDO",
      "subtitulo": "Como se ve, como se mide y que significa un desequilibrio apilado genuino.",
      "datos": {
        "vela_1": {
          "tipo": "alcista",
          "etiqueta": "STACKED IMBALANCE ALCISTA (ASK DOMINANTE)",
          "niveles": [
            {
              "precio": "21451.00",
              "bid": 12,
              "ask": 89,
              "resaltado": "ask"
            },
            {
              "precio": "21450.75",
              "bid": 18,
              "ask": 156,
              "resaltado": "ask"
            },
            {
              "precio": "21450.50",
              "bid": 22,
              "ask": 134,
              "resaltado": "ask"
            },
            {
              "precio": "21450.25",
              "bid": 15,
              "ask": 98,
              "resaltado": "ask"
            }
          ]
        },
        "vela_2": {
          "tipo": "bajista",
          "etiqueta": "STACKED IMBALANCE BAJISTA (BID DOMINANTE)",
          "niveles": [
            {
              "precio": "21451.50",
              "bid": 234,
              "ask": 31,
              "resaltado": "bid"
            },
            {
              "precio": "21451.25",
              "bid": 198,
              "ask": 24,
              "resaltado": "bid"
            },
            {
              "precio": "21451.00",
              "bid": 167,
              "ask": 19,
              "resaltado": "bid"
            },
            {
              "precio": "21450.75",
              "bid": 145,
              "ask": 28,
              "resaltado": "bid"
            }
          ]
        },
        "explicacion": "Stacked Imbalance = tres o mas niveles consecutivos con desequilibrio en la misma direccion (ratio Ask/Bid > 3:1 o Bid/Ask > 3:1). La comparacion siempre es diagonal: el BID de un precio frente al ASK del tick inmediatamente superior."
      },
      "guion_teleprompter": "Un Stacked Imbalance genuino no es un simple desequilibrio en una vela. Requiere tres o mas niveles consecutivos donde la agresion en un lado supera ampliamente a la liquidez pasiva en el lado opuesto. En el Footprint, esto se ve como una escalera de desequilibrios en la misma direccion. En nuestro ejemplo alcista, vemos cuatro niveles consecutivos donde el Ask supera al Bid por ratios de 7:1, 8:1, 6:1 y 6:1 respectivamente. En el bajista, el Bid domina al Ask por ratios de 7:1, 8:1, 8:1 y 5:1. La clave no es solo el ratio en un nivel, sino la persistencia: la agresion se sostiene nivel tras nivel, consumiendo toda la liquidez pasiva que encuentra a su paso. Esto no es ruido; es iniciativa agresiva sostenida. Cuando vemos esto, sabemos que hay un participante grande ejecutando con urgencia. El ratio minimo que buscamos es 3:1 en al menos tres niveles consecutivos. Por debajo de eso, es ruido; por encima, es señal. Un Stacked Imbalance genuino no es un simple desequilibrio en una vela. Requiere tres o mas niveles consecutivos donde la agresion en un lado supera ampliamente a la liquidez pasiva en el lado opuesto. En el Footprint, esto se ve como una escalera de desequilibrios en la misma direccion. En nuestro ejemplo alcista, vemos cuatro niveles consecutivos donde el Ask supera al Bid por ratios de 7:1, 8:1, 6:1 y 6:1 respectivamente. En el bajista, el Bid domina al Ask por ratios de 7:1, 8:1, 8:1 y 5:1. La clave no es solo el ratio en un nivel, sino la persistencia: la agresion se sostiene nivel tras nivel, consumiendo toda la liquidez pasiva que encuentra a su paso. Esto no es ruido; es iniciativa agresiva sostenida. Cuando vemos esto, sabemos que hay un participante grande ejecutando con urgencia. El ratio minimo que buscamos es 3:1 en al menos tres niveles consecutivos. Por debajo de eso, es ruido; por encima, es señal. Ademas, debemos observar los Single Prints consecutivos que acompañan al imbalance: confirman que la agresion no tiene pausa. Y debemos mirar el CVD: si el CVD acompaña la direccion del imbalance, la señal es fuerte; si diverge, es advertencia de absorcion."
    },
    {
      "id": 6,
      "tipo": "analysis-card",
      "titulo": "STACKED IMBALANCE EN CONTEXTO: POC, VAH, VAL Y LVN",
      "subtitulo": "Donde ocurre el imbalance cambia radicalmente su significado.",
      "datos": {
        "titulo": "El Contexto Lo Es Todo",
        "points": [
          "Stacked Imbalance en POC: suele indicar continuacion de la subasta actual, no necesariamente ruptura.",
          "Stacked Imbalance en VAH/VAL: señal de posible ruptura o rechazo de la Value Area. Contexto critico.",
          "Stacked Imbalance en LVN (Low Volume Node): alta probabilidad de continuidad direccional, el precio 'vuela' a traves de zonas de bajo volumen.",
          "Stacked Imbalance en HVN/POC con CVD divergente: alta probabilidad de absorcion y giro. La agresion se agota contra liquidez pasiva concentrada.",
          "Stacked Imbalance durante apertura (RTH) vs ETH: la liquidez es distinta; los imbalances en RTH tienen mas peso.",
          "Stacked Imbalance con Single Prints consecutivos: confirmacion adicional de iniciativa agresiva sin pausa."
        ],
        "quote": "Un Stacked Imbalance sin contexto es solo un patron bonito. Con contexto, es una ventaja estadistica."
      },
      "guion_teleprompter": "Aqui es donde la mayoria de traders falla: ven un Stacked Imbalance y entran sin mas. Pero donde ocurre el imbalance cambia radicalmente su significado. Un Stacked Imbalance en el POC, en el centro de la Value Area, suele ser continuacion de la subasta actual, no una ruptura explosiva. En cambio, un Stacked Imbalance en el VAH o VAL, en el borde de la Value Area, es señal de posible ruptura o rechazo critico. Si ocurre en un LVN, en una zona de bajo volumen, el precio tiende a 'volar' a traves de esa zona con alta continuidad direccional. Pero si vemos un Stacked Imbalance en el POC o HVN con CVD divergente, estamos ante absorcion: la agresion se agota contra la liquidez pasiva concentrada y el precio gira. El contexto del Volume Profile no es opcional; es lo que convierte un patron en una ventaja estadistica. Ademas, la hora importa: un Stacked Imbalance en la apertura de RTH, con liquidez real, tiene mucho mas peso que uno en horas de baja liquidez. Y si vemos Single Prints consecutivos acompañando al imbalance, tenemos confirmacion adicional de iniciativa agresiva sin pausa. Aqui es donde la mayoria de traders falla: ven un Stacked Imbalance y entran sin mas. Pero donde ocurre el imbalance cambia radicalmente su significado. Un Stacked Imbalance en el POC, en el centro de la Value Area, suele ser continuacion de la subasta actual, no una ruptura explosiva. En cambio, un Stacked Imbalance en el VAH o VAL, en el borde de la Value Area, es señal de posible ruptura o rechazo critico. Si ocurre en un LVN, en una zona de bajo volumen, el precio tiende a 'volar' a traves de esa zona con alta continuidad direccional. Pero si vemos un Stacked Imbalance en el POC o HVN con CVD divergente, estamos ante absorcion: la agresion se agota contra la liquidez pasiva concentrada y el precio gira. El contexto del Volume Profile no es opcional; es lo que convierte un patron en una ventaja estadistica. Ademas, la hora importa: un Stacked Imbalance en la apertura de RTH, con liquidez real, tiene mucho mas peso que uno en horas de baja liquidez. Y si vemos Single Prints consecutivos acompañando al imbalance, tenemos confirmacion adicional de iniciativa agresiva sin pausa. El contexto lo es todo: un Stacked Imbalance en el POC, en el centro de la Value Area, suele ser continuacion de la subasta actual, no una ruptura explosiva. En cambio, un Stacked Imbalance en el VAH o VAL, en el borde de la Value Area, es señal de posible ruptura o rechazo critico. Si ocurre en un LVN, en una zona de bajo volumen, el precio tiende a 'volar' a traves de esa zona con alta continuidad direccional. Pero si vemos un Stacked Imbalance en el POC o HVN con CVD divergente, estamos ante absorcion: la agresion se agota contra la liquidez pasiva concentrada y el precio gira. El contexto del Volume Profile no es opcional; es lo que convierte un patron en una ventaja estadistica."
    },
    {
      "id": 7,
      "tipo": "key-points-card",
      "titulo": "ERRORES HABITUALES CON STACKED IMBALANCES Y COMO EVITARLOS",
      "subtitulo": "Trampas especificas al operar desequilibrios apilados.",
      "datos": {
        "kicker": "ERRORES ESPECIFICOS DE STACKED IMBALANCE",
        "izquierda": {
          "etiqueta": "ERRORES DE ENTRADA",
          "titulo": "Que NO hacer",
          "items": [
            "Operar solo por ver un imbalance sin validar que sea 'stacked' (3+ niveles).",
            "Ignorar el CVD: entrar con imbalance alcista pero CVD bajista/divergente.",
            "Entrar en imbalance en POC/HVN sin verificar absorcion en el extremo opuesto.",
            "Persiguir el precio tras un movimiento ya extendido sin pullback a zona de liquidez."
          ]
        },
        "derecha": {
          "etiqueta": "BUENAS PRACTICAS",
          "titulo": "Que SÍ hacer",
          "items": [
            "Validar 3+ niveles consecutivos con ratio > 3:1 antes de considerar entrada.",
            "Confirmar CVD: debe acompañar la direccion del imbalance o al menos no divergir fuertemente.",
            "Esperar pullback a zona de liquidez (POC, VAH, VAL, LVN) tras el imbalance inicial.",
            "Definir stop loss en estructura: LVN, otro lado del POC, zona de absorcion previa."
          ]
        }
      },
      "guion_teleprompter": "Tres errores especificos de Stacked Imbalances que veo constantemente. Primero, operar cualquier desequilibrio como si fuera 'stacked'. Un solo nivel con ratio 5:1 no es Stacked Imbalance; necesitas tres o mas niveles consecutivos. Segundo, ignorar el CVD. Un Stacked Imbalance alcista con CVD bajista es una trampa de absorcion: la agresion compradora se esta agotando. Tercero, entrar en el POC o HVN sin verificar absorcion. Si ves un Stacked Imbalance alcista en el POC pero el Bid en el extremo inferior empieza a crecer agresivamente, las manos fuertes estan absorbiendo. La solucion: valida 3+ niveles, confirma CVD, espera pullback a zona de liquidez, y define tu stop en estructura. Un LVN, el otro lado del POC, una zona de absorcion previa: ahi va tu stop. No en un porcentaje arbitrario, en un nivel estructural. Tres errores especificos de Stacked Imbalances que veo constantemente. Primero, operar cualquier desequilibrio como si fuera 'stacked'. Un solo nivel con ratio 5:1 no es Stacked Imbalance; necesitas tres o mas niveles consecutivos. Segundo, ignorar el CVD. Un Stacked Imbalance alcista con CVD bajista es una trampa de absorcion: la agresion compradora se esta agotando. Tercero, entrar en el POC o HVN sin verificar absorcion. Si ves un Stacked Imbalance alcista en el POC pero el Bid en el extremo inferior empieza a crecer agresivamente, las manos fuertes estan absorbiendo. La solucion: valida 3+ niveles, confirma CVD, espera pullback a zona de liquidez, y define tu stop en estructura. Un LVN, el otro lado del POC, una zona de absorcion previa: ahi va tu stop. No en un porcentaje arbitrario, en un nivel estructural. Tres errores especificos de Stacked Imbalances que veo constantemente. Primero, operar cualquier desequilibrio como si fuera 'stacked'. Un solo nivel con ratio 5:1 no es Stacked Imbalance; necesitas tres o mas niveles consecutivos. Segundo, ignorar el CVD. Un Stacked Imbalance alcista con CVD bajista es una trampa de absorcion: la agresion compradora se esta agotando. Tercero, entrar en el POC o HVN sin verificar absorcion. Si ves un Stacked Imbalance alcista en el POC pero el Bid en el extremo inferior empieza a crecer agresivamente, las manos fuertes estan absorbiendo. La solucion: valida 3+ niveles, confirma CVD, espera pullback a zona de liquidez, y define tu stop en estructura. Un LVN, el otro lado del POC, una zona de absorcion previa: ahi va tu stop. No en un porcentaje arbitrario, en un nivel estructural."
    },
    {
      "id": 8,
      "tipo": "volume_profile",
      "titulo": "VOLUME PROFILE APLICADO A STACKED IMBALANCES",
      "subtitulo": "Como el Volume Profile filtra y confirma los desequilibrios apilados.",
      "datos": {
        "poc": "21448.50",
        "vah": "21451.25",
        "val": "21445.75",
        "niveles": [
          {
            "precio": "21452.50",
            "volumen": 24,
            "zona": "lvn"
          },
          {
            "precio": "21451.25",
            "volumen": 68,
            "zona": "vah"
          },
          {
            "precio": "21450.00",
            "volumen": 82,
            "zona": "va"
          },
          {
            "precio": "21448.50",
            "volumen": 100,
            "zona": "poc"
          },
          {
            "precio": "21447.25",
            "volumen": 79,
            "zona": "va"
          },
          {
            "precio": "21445.75",
            "volumen": 64,
            "zona": "val"
          },
          {
            "precio": "21444.50",
            "volumen": 21,
            "zona": "lvn"
          }
        ]
      },
      "guion_teleprompter": "El Volume Profile es el filtro definitivo para los Stacked Imbalances. El POC marca donde el mercado ha pasado mas tiempo y donde hay maxima aceptacion. Un Stacked Imbalance en el POC suele ser continuacion, no ruptura. El VAH y el VAL son los bordes de la Value Area: un Stacked Imbalance aqui es señal de posible ruptura o rechazo. Los LVN son zonas de bajo volumen donde el precio no encuentra aceptacion; un Stacked Imbalance empujando a traves de un LVN tiene alta probabilidad de continuidad. El POC es el HVN principal; si vemos absorcion aqui con CVD divergente, el giro es muy probable. No operes un Stacked Imbalance sin saber en que zona del Volume Profile esta ocurriendo. El mismo patron en el POC, en el VAH o en un LVN tiene implicaciones radicalmente distintas. El Volume Profile no es un adorno; es el mapa de donde el mercado ha aceptado precio y donde lo ha rechazado. El Volume Profile es el filtro definitivo para los Stacked Imbalances. El POC marca donde el mercado ha pasado mas tiempo y donde hay maxima aceptacion. Un Stacked Imbalance en el POC suele ser continuacion, no ruptura. El VAH y el VAL son los bordes de la Value Area: un Stacked Imbalance aqui es señal de posible ruptura o rechazo. Los LVN son zonas de bajo volumen donde el precio no encuentra aceptacion; un Stacked Imbalance empujando a traves de un LVN tiene alta probabilidad de continuidad. El POC es el HVN principal; si vemos absorcion aqui con CVD divergente, el giro es muy probable. No operes un Stacked Imbalance sin saber en que zona del Volume Profile esta ocurriendo. El mismo patron en el POC, en el VAH o en un LVN tiene implicaciones radicalmente distintas. El Volume Profile no es un adorno; es el mapa de donde el mercado ha aceptado precio y donde lo ha rechazado. El Volume Profile es el filtro definitivo para los Stacked Imbalances. El POC marca donde el mercado ha pasado mas tiempo y donde hay maxima aceptacion. Un Stacked Imbalance en el POC suele ser continuacion, no ruptura. El VAH y el VAL son los bordes de la Value Area: un Stacked Imbalance aqui es señal de posible ruptura o rechazo. Los LVN son zonas de bajo volumen donde el precio no encuentra aceptacion; un Stacked Imbalance empujando a traves de un LVN tiene alta probabilidad de continuidad. El POC es el HVN principal; si vemos absorcion aqui con CVD divergente, el giro es muy probable. No operes un Stacked Imbalance sin saber en que zona del Volume Profile esta ocurriendo. El mismo patron en el POC, en el VAH o en un LVN tiene implicaciones radicalmente distintas. El Volume Profile no es un adorno; es el mapa de donde el mercado ha aceptado precio y donde lo ha rechazado."
    },
    {
      "id": 9,
      "tipo": "definition-card",
      "titulo": "GLOSARIO TECNICO: TERMINOS CLAVE DE STACKED IMBALANCE",
      "subtitulo": "Definiciones precisas para operar desequilibrios apilados con precision.",
      "datos": {
        "definiciones": [
          {
            "termino": "Stacked Imbalance",
            "descripcion": "Secuencia de tres o mas niveles consecutivos con desequilibrio en la misma direccion (ej. Ask > 3x Bid en tres ticks seguidos). Indica iniciativa agresiva sostenida.",
            "ejemplo": "Stacked Imbalance alcista en el Footprint confirma la ruptura del VAH."
          },
          {
            "termino": "Single Prints",
            "descripcion": "Niveles de precio donde solo se negocio en un lado (solo Bid o solo Ask) sin contrapartida en el otro lado. Indica iniciativa agresiva sin pausa.",
            "ejemplo": "Single Prints consecutivos acompañando un Stacked Imbalance confirman iniciativa agresiva sin pausa."
          },
          {
            "termino": "Absorcion",
            "descripcion": "Situacion donde entra gran volumen agresivo en un nivel pero el precio no avanza, porque la liquidez pasiva lo absorbe. Senal de rechazo y posible giro.",
            "ejemplo": "Vimos absorcion clara en el VAH: 300 contratos comprados y precio estancado."
          },
          {
            "termino": "CVD Divergence",
            "descripcion": "Divergencia entre el Cumulative Volume Delta y el precio. Si el precio hace maximos crecientes pero el CVD hace maximos decrecientes, hay agotamiento comprador.",
            "ejemplo": "Stacked Imbalance alcista con CVD divergente senala absorcion y probable giro."
          },
          {
            "termino": "LVN / HVN",
            "descripcion": "Low Volume Node / High Volume Node. Niveles de precio con volumen anormalmente bajo (rechazo rapido) o alto (aceptacion/estancia).",
            "ejemplo": "Stacked Imbalance atravesando un LVN tiene alta probabilidad de continuidad direccional."
          }
        ]
      },
      "guion_teleprompter": "Para operar Stacked Imbalances con precision, necesitas tener claros estos cinco terminos. Stacked Imbalance: secuencia de tres o mas niveles consecutivos con desequilibrio en la misma direccion. Single Prints: niveles donde solo se negocio en un lado, indicando iniciativa agresiva sin pausa. Absorcion: mucho volumen agresivo sin avance de precio, las manos fuertes frenan el movimiento. CVD Divergence: divergencia entre CVD y precio, senala agotamiento. LVN/HVN: nodos de bajo y alto volumen, zonas de rechazo o aceptacion. Domina estos terminos y leerás los Stacked Imbalances con otra claridad. No son jerga para impresionar, son las herramientas basicas para leer lo que realmente pasa en el libro de ordenes. Si no sabes que es un Single Print, no puedes confirmar la calidad de un Stacked Imbalance. Si no sabes que es CVD Divergence, no puedes detectar absorcion durante un imbalance. La terminologia no es opcional, es el idioma del mercado."
    },
    {
      "id": 10,
      "tipo": "key-points-card",
      "titulo": "ERRORES ESPECIFICOS DE STACKED IMBALANCE Y COMO EVITARLOS",
      "subtitulo": "Trampas especificas al operar desequilibrios apilados.",
      "datos": {
        "kicker": "ERRORES ESPECIFICOS DE STACKED IMBALANCE",
        "izquierda": {
          "etiqueta": "ERRORES DE ENTRADA",
          "titulo": "Que NO hacer",
          "items": [
            "Operar solo por ver un imbalance sin validar que sea 'stacked' (3+ niveles).",
            "Ignorar el CVD: entrar con imbalance alcista pero CVD bajista/divergente.",
            "Entrar en imbalance en POC/HVN sin verificar absorcion en el extremo opuesto.",
            "Persiguir el precio tras un movimiento ya extendido sin pullback a zona de liquidez."
          ]
        },
        "derecha": {
          "etiqueta": "BUENAS PRACTICAS",
          "titulo": "Que SÍ hacer",
          "items": [
            "Validar 3+ niveles consecutivos con ratio > 3:1 antes de considerar entrada.",
            "Confirmar CVD: debe acompañar la direccion del imbalance o al menos no divergir fuertemente.",
            "Esperar pullback a zona de liquidez (POC, VAH, VAL, LVN) tras el imbalance inicial.",
            "Definir stop loss en estructura: LVN, otro lado del POC, zona de absorcion previa."
          ]
        }
      },
      "guion_teleprompter": "Tres errores especificos de Stacked Imbalances que veo constantemente. Primero, operar cualquier desequilibrio como si fuera 'stacked'. Un solo nivel con ratio 5:1 no es Stacked Imbalance; necesitas tres o mas niveles consecutivos. Segundo, ignorar el CVD. Un Stacked Imbalance alcista con CVD bajista es una trampa de absorcion: la agresion compradora se esta agotando. Tercero, entrar en el POC o HVN sin verificar absorcion. Si ves un Stacked Imbalance alcista en el POC pero el Bid en el extremo inferior empieza a crecer agresivamente, las manos fuertes estan absorbiendo. La solucion: valida 3+ niveles, confirma CVD, espera pullback a zona de liquidez, y define tu stop en estructura. Un LVN, el otro lado del POC, una zona de absorcion previa: ahi va tu stop. No en un porcentaje arbitrario, en un nivel estructural."
    },
    {
      "id": 11,
      "tipo": "cierre",
      "titulo": "TRES REGLAS PARA OPERAR STACKED IMBALANCES",
      "subtitulo": "Sintesis inquebrantable para aplicar la lectura de desequilibrios apilados desde la apertura.",
      "datos": {
        "puntos": [
          {
            "numero": "01",
            "titulo": "VALIDA EL STACKED IMBALANCE COMPLETO",
            "detalle": "Tres o mas niveles consecutivos, ratio > 3:1, CVD acompañando. Sin esto, es ruido, no señal."
          },
          {
            "numero": "02",
            "titulo": "EL CONTEXTO DEL VOLUME PROFILE ES OBLIGATORIO",
            "detalle": "Un Stacked Imbalance en POC, VAH, VAL, LVN o HVN tiene implicaciones radicalmente distintas. Contexto o apuesta."
          },
          {
            "numero": "03",
            "titulo": "CVD Y ABSORCION SON TUS FILTROS DE SEGURIDAD",
            "detalle": "CVD divergente = no entres. Absorcion en extremo opuesto = no entres. Protege tu capital."
          }
        ],
        "llamada": "Domina el Stacked Imbalance, respeta el contexto, protege tu capital. DSTRADE."
      },
      "guion_teleprompter": "Para cerrar, tres reglas inquebrantables para operar Stacked Imbalances. Primera: valida el Stacked Imbalance completo. Tres o mas niveles consecutivos, ratio mayor a tres a uno, CVD acompañando la direccion. Sin esto, es ruido, no señal. Segunda: el contexto del Volume Profile es obligatorio. Un Stacked Imbalance en el POC, en el VAH, en el VAL, en un LVN o en un HVN tiene implicaciones radicalmente distintas. Contexto o apuesta a ciegas. Tercera: CVD y absorcion son tus filtros de seguridad. CVD divergente, no entres. Absorcion en el extremo opuesto, no entres. Protege tu capital siempre. Domina el Stacked Imbalance, respeta el contexto, protege tu capital. Esto ha sido DSTRADE, nos vemos en el proximo episodio."
    }
  ]
};
