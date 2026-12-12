window.EPISODIO_EXTERNO = {
  "titulo": "DOMINANDO EL ORDER FLOW: POR QUÉ LOS FOOTPRINT CHARTS SUPERAN A OTRO ANÁLISIS TRAS 5 AÑOS DE PRÁCTICA",
  "marca": "DSTRADE",
  "diapositivas": [
    {
      "id": 1,
      "tipo": "portada",
      "titulo": "DOMINANDO EL ORDER FLOW: POR QUÉ LOS FOOTPRINT CHARTS SUPERAN A OTRO ANÁLISIS TRAS 5 AÑOS DE PRÁCTICA",
      "subtitulo": "Técnicas avanzadas de lectura de Footprint, Volume Profile y CVD para identificar desequilibrios, absorción y oportunidades operativas.",
      "datos": {
        "etiqueta": "LECTURA DEL MERCADO · FOOTPRINT",
        "mercado": "Futuros (NQ, ES, CL, GC)",
        "enfoque": "Microestructura, Liquidez, Footprint, Volume Profile"
      },
      "guion_teleprompter": "Bienvenidos a DSTRADE. En este episodio vamos a explorar I Studied Order Flow Trading for 5 Years — Footprint Charts Beat Everything, un concepto fundamental para entender como se mueve realmente el precio en los mercados de futuros. No nos basaremos en indicadores rezagados, sino en la microestructura real: quien compra, quien vende, y por que el precio se desplaza de un tick a otro. La lectura del mercado a traves del Order Flow nos permite ver lo que los indicadores tradicionales no muestran: la intencion real de los participantes, la lucha entre compradores y vendedores en cada nivel de precio, y la dinamica que genera el movimiento. Vamos a desglosar los conceptos fundamentales, analizar como leer el Footprint, el DOM y el Volume Profile, y entender como aplicar esto en nuestra operativa diaria. No buscamos promesas de rentabilidad ni metodos magicos, sino una comprension profunda de la mecanica del mercado. El Order Flow es la ventana a la intencion real de los participantes: nos muestra quien compra, quien vende, con que urgencia, y en que niveles. Cuando leemos el Footprint, vemos dentro de cada vela: separa el volumen ejecutado en el Bid de las ventas agresivas, del volumen en el Ask de las compras agresivas. El Delta nos da el balance neto por vela, y el CVD nos muestra la intencion acumulada de los grandes participantes a lo largo de la sesion. El Volume Profile nos dice donde se ha negociado mas volumen: el POC marca el punto de control, el VAH y VAL delimitan la zona de valor. El DOM nos muestra la liquidez en tiempo real. Todo esto junto forma un mapa completo de la subasta. En este episodio, basandonos en la investigacion del video \"I Studied Order Flow Trading for 5 Years — Footprint Charts Beat Everything\" del canal The Secret Mindset, vamos a desarrollar estos conceptos con profundidad tecnica y ejemplos practicos. No buscamos promesas de rentabilidad ni metodos magicos, sino una comprension profunda y aplicable de la mecanica del mercado para que puedas operar con claridad y precision."
    },
    {
      "id": 2,
      "tipo": "concept-card",
      "titulo": "CONCEPTOS FUNDAMENTALES: LIQUIDEZ Y AGRESIÓN",
      "subtitulo": "Las dos fuerzas que mueven el mercado: quien provee y quien consume.",
      "datos": {
        "kicker": "FUNDAMENTOS DE ORDER FLOW",
        "conceptos": [
          {
            "icono": "📊",
            "titulo": "Liquidez Pasiva",
            "descripcion": "Órdenes limite que descansan en el libro (BID/ASK) esperando contrapartida. Proporcionan profundidad y actuan como freno o muro.",
            "tags": [
              "BID",
              "ASK",
              "PROFUNDIDAD"
            ]
          },
          {
            "icono": "⚡",
            "titulo": "Iniciativa Agresiva",
            "descripcion": "Órdenes a mercado (Market) que cruzan el spread al instante. Consumen la liquidez disponible y son el unico combustible capaz de desplazar el precio tick a tick.",
            "tags": [
              "MARKET",
              "CONSUMO",
              "URGENCIA"
            ]
          },
          {
            "icono": "🔄",
            "titulo": "Delta y CVD",
            "descripcion": "El Delta mide la diferencia neta entre volumen agresivo comprador y vendedor por vela. El CVD acumula esa diferencia en el tiempo, revelando la intencion neta de los participantes de gran tamano.",
            "tags": [
              "DELTA",
              "CVD",
              "INTENCIÓN NETA"
            ]
          }
        ]
      },
      "guion_teleprompter": "Para entender Order Flow, primero hay que separar dos fuerzas opuestas que conviven en el libro de ordenes. La liquidez pasiva son ordenes limite que esperan pacientemente un precio fijo en el BID o en el ASK. Son los participantes que proporcionan profundidad al mercado, que ponen contrapartida disponible para quien quiera ejecutar ya. La agresion a mercado son ordenes que cruzan el spread al instante, consumen esa liquidez y obligan al precio a desplazarse al siguiente tick. No hay movimiento de precio sin consumo de liquidez. El Delta nos dice quien está ganando esa batalla vela a vela: si hay mas volumen agresivo comprador que vendedor, el Delta es positivo y el precio tiende a subir. El CVD, o Cumulative Volume Delta, acumula esa diferencia en el tiempo y nos muestra la intencion neta acumulada de los participantes de gran tamano a lo largo de la sesion. Si el CVD sube mientras el precio se mantiene plano, hay acumulacion silenciosa. Si el CVD diverge del precio, hay una señal de alerta. Estos conceptos no son teoricos: son la base de toda lectura de Order Flow profesional. La liquidez pasiva no es estatica: se coloca, se cancela, se modifica. Los market makers y participantes de gran tamano gestionan su liquidez activamente. Cuando vemos un muro de liquidez en el DOM, no significa que vaya a aguantar: puede ser retirado en milisegundos. Por eso el Footprint es clave: nos muestra lo que realmente se ejecuto, no lo que se anuncio. El Delta por vela nos dice el balance neto de agresividad. Un Delta positivo sostenido indica presion compradora real. Un Delta negativo sostenido indica presion vendedora real. El CVD nos da el contexto temporal: si el CVD hace maximos crecientes mientras el precio hace maximos decrecientes, hay divergencia bajista. Si el CVD hace minimos decrecientes mientras el precio hace minimos crecientes, hay divergencia alcista. Estas divergencias son senales de alerta temprana de posibles giros."
    },
    {
      "id": 3,
      "tipo": "comparativa",
      "titulo": "LECTURA TRADICIONAL VS ORDER FLOW",
      "subtitulo": "Lo que muestra una vela japonesa frente a lo que ocurre dentro del libro de ordenes.",
      "datos": {
        "izquierda": {
          "etiqueta": "ANALISIS SUPERFICIAL",
          "titulo": "LIMITACIONES DE VELAS TRADICIONALES",
          "items": [
            "Muestra solo apertura, maximo, minimo y cierre.",
            "Oculta cuantos contratos fueron necesarios para romper un nivel.",
            "No distingue si un giro es por falta de demanda o por absorcion.",
            "Obliga a reaccionar cuando el desplazamiento ya termino."
          ]
        },
        "derecha": {
          "etiqueta": "LECTURA DE FLUJO",
          "titulo": "VISIÓN INTERNA CON FOOTPRINT",
          "items": [
            "Separa volumen ejecutado en BID (ventas agresivas) vs ASK (compras agresivas).",
            "Identifica donde la liquidez pasiva frena una iniciativa agresiva.",
            "Detecta desequilibrios reales (Delta) antes del cierre de vela.",
            "Permite validar si una ruptura tiene participacion real detras."
          ]
        }
      },
      "guion_teleprompter": "Cuando miramos un gráfico de velas tradicional solo vemos el resultado final: cuatro precios aislados: apertura, maximo, minimo y cierre. No sabemos si esa vela alcista se construyo con conviccion real o con muy poca liquidez en el libro. No sabemos cuantos contratos fueron necesarios para romper un nivel, ni si un giro es por falta de demanda o por absorcion. Con el Footprint abrimos la vela por dentro y separamos quien espera con ordenes limite y quien golpea a mercado. El desequilibrio diagonal entre Bid y Ask nos dice si hay conviccion real o si el movimiento es frágil. Una vela tradicional te dice el que: abrio aqui, cerro aqui, maximo aqui, minimo aqui. El Footprint te dice el como y el por que: en cada nivel de precio, cuantos contratos se compraron agresivamente en el Ask y cuantos se vendieron agresivamente en el Bid. El desequilibrio diagonal es la clave: comparas el Bid de un precio con el Ask del tick superior. Si el Ask supera ampliamente al Bid en varios niveles consecutivos, hay desequilibrio comprador. Si el Bid supera al Ask, hay desequilibrio vendedor. Un Stacked Imbalance —tres o mas niveles consecutivos con desequilibrio en la misma direccion— confirma iniciativa agresiva sostenida. La absorcion es lo opuesto: volumen agresivo elevado en un extremo pero sin avance de precio. La liquidez pasiva absorbe la agresividad y frena el movimiento. La lectura tradicional reacciona; la lectura de flujo anticipa."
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
            "descripcion": "Los contratos agresivos agotan la totalidad de la liquidez pasiva en ese tick especifico."
          },
          {
            "numero": "04",
            "titulo": "DESPLAZAMIENTO",
            "descripcion": "Al quedar vacio el escalon, la subasta salta automaticamente al siguiente precio disponible."
          }
        ]
      },
      "guion_teleprompter": "Todo movimiento de precio, sin excepción, sigue esta secuencia de cuatro pasos. Primero, la liquidez pasiva se establece en el Order Book, en los niveles de BID y ASK, creando los puntos de interés que luego serán probados. Segundo, un participante agresivo entra con una Market Order, buscando ejecutar inmediatamente contra esa liquidez. Tercero, y crucial, esa agresividad consume *todos* los contratos disponibles en ese tick. Si solo consume la mitad, el precio se detiene en ese nivel. Cuarto, solo cuando el nivel queda completamente agotado, la subasta no tiene otra opción que saltar al siguiente precio disponible. Entender esta mecánica es clave porque te permite saber dónde *debe* detenerse el precio, no solo dónde *terminó*. Si ves un nivel con baja liquidez pasiva, una inyección agresiva lo atravesará rápido. Si ves un nivel con alta liquidez pasiva, es probable que se detenga ahí, ya sea por absorción o por rechazo. Esta comprensión te da una ventaja predictiva sobre la simple observación del cierre de vela."
    },
    {
      "id": 5,
      "tipo": "footprint",
      "titulo": "FOOTPRINT: DESEQUILIBRIO Y ABSORCIÓN EN ACCIÓN",
      "subtitulo": "La clave es la comparación diagonal: Bid vs Ask en niveles adyacentes.",
      "datos": {
        "vela_1": {
          "tipo": "alcista",
          "etiqueta": "VELA ALCISTA · DESEQUILIBRIO EN ASK",
          "niveles": [
            {
              "precio": "21451.00",
              "bid": 14,
              "ask": 68,
              "resaltado": "ask"
            },
            {
              "precio": "21450.75",
              "bid": 22,
              "ask": 118,
              "resaltado": "ask"
            },
            {
              "precio": "21450.50",
              "bid": 19,
              "ask": 94,
              "resaltado": "ask"
            },
            {
              "precio": "21450.25",
              "bid": 31,
              "ask": 42,
              "resaltado": "none"
            }
          ]
        },
        "vela_2": {
          "tipo": "bajista",
          "etiqueta": "VELA BAJISTA · ABSORCIÓN EN MÁXIMOS",
          "niveles": [
            {
              "precio": "21451.50",
              "bid": 45,
              "ask": 312,
              "resaltado": "absorcion"
            },
            {
              "precio": "21451.25",
              "bid": 140,
              "ask": 285,
              "resaltado": "absorcion"
            },
            {
              "precio": "21451.00",
              "bid": 168,
              "ask": 64,
              "resaltado": "bid"
            },
            {
              "precio": "21450.75",
              "bid": 195,
              "ask": 29,
              "resaltado": "bid"
            }
          ]
        },
        "explicacion": "La comparacion siempre es diagonal: el BID de un precio frente al ASK del tick inmediatamente superior."
      },
      "guion_teleprompter": "El poder del Footprint reside en su lectura diagonal: comparamos el volumen agresivo en el Bid de un nivel con el volumen agresivo en el Ask del tick inmediatamente superior. En la vela alcista, si el Ask domina consistentemente al Bid, estamos ante un Stacked Imbalance alcista, indicando iniciativa agresiva sostenida, ideal para confirmar rupturas. Pero el caso de la vela bajista es más revelador: observamos un volumen masivo de compras agresivas (Ask) en los máximos, pero el precio no avanza; en cambio, el Bid se infla. Esto es Absorción. La liquidez pasiva está absorbiendo la agresividad, frenando el movimiento y señalando un rechazo inminente. Un Stacked Imbalance requiere tres o más niveles consecutivos con una ratio clara, típicamente 3:1 o más. La Absorción, en cambio, es la incapacidad del precio de moverse a pesar de la alta agresividad. Dominar esta distinción es crucial: no todo volumen agresivo es convicción; parte es simplemente liquidez pasiva conteniendo el movimiento. Este es el secreto que la lectura tradicional ignora por completo."
    },
    {
      "id": 6,
      "tipo": "volume_profile",
      "titulo": "VOLUME PROFILE: MEMORIA DE LA SUBASTA",
      "subtitulo": "Identificando zonas de aceptación (POC) y rechazo (LVN) en la historia del precio.",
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
      "guion_teleprompter": "El Volume Profile es la memoria horizontal de la subasta. No nos dice qué pasó hoy, sino dónde se ha negociado más volumen históricamente. El POC, Point of Control, es el nivel de máxima aceptación, donde el equilibrio entre agresividad compradora y vendedora fue más fuerte. El VAH y VAL definen la Value Area, el 70% de la actividad; es la zona de consenso. Cuando el precio sale de esta área con un Stacked Imbalance confirmado por Footprint, estamos ante una subasta direccional válida. Los LVN (Low Volume Nodes) son zonas de rechazo rápido; el precio las atraviesa sin detenerse. Los HVN (High Volume Nodes) son zonas de consolidación. Usar el Volume Profile como mapa es vital: te dice dónde están los bloques de liquidez pasiva más grandes. No entres a una ruptura sin saber si está rompiendo un LVN (fácil) o un POC (difícil y con alta probabilidad de retroceso). El mapa te da el contexto estructural necesario antes de aplicar el microscopio del Footprint."
    },
    {
      "id": 7,
      "tipo": "analysis-card",
      "titulo": "CLAVE OPERATIVA: CONTEXTO INTEGRAL",
      "subtitulo": "Volume Profile (MAP) + Footprint (MICROSCOPE) + CVD (CONFIRMACIÓN).",
      "datos": {
        "titulo": "La Alineación de la Subasta",
        "points": [
          "El Volume Profile define las zonas estructurales (POC, VAH, VAL) donde los participantes de gran tamaño tienen posiciones.",
          "El Footprint confirma la *calidad* del movimiento: ¿es Absorción o Stacked Imbalance?",
          "El CVD confirma la *sostenibilidad* de la intención: ¿el flujo agresivo se mantiene acumulativo o diverge del precio?",
          "La entrada debe ocurrir en un nivel estructural (POC, VAH) con alineación de los tres elementos."
        ],
        "quote": "El precio no sigue a la acción, sigue a la liquidez y la convicción real que esta liquidez soporta."
      },
      "guion_teleprompter": "El error más grande es usar una herramienta aislada. El Volume Profile te da el mapa: dónde están los niveles importantes de liquidez pasiva. El Footprint te da el microscopio: qué está pasando *dentro* de la vela en ese nivel (¿absorción o desequilibrio?). Pero el CVD, Cumulative Volume Delta, te da la confirmación de la tendencia: ¿la agresividad es sostenida? Si el precio sube, pero el CVD diverge (hace máximos más bajos), significa que la agresividad compradora no es sostenible y es una señal de agotamiento. La estrategia robusta requiere la alineación: precio en un POC, Footprint mostrando Stacked Imbalance, y CVD confirmando el delta positivo. Esto elimina las falsas rupturas. No es sobre predecir, es sobre confirmar la mecánica de la subasta en tiempo real. Entender esta tríada te permite operar con la certeza de que estás alineado con la intención real de los participantes de gran tamaño, no solo con el movimiento superficial del precio."
    },
    {
      "id": 8,
      "tipo": "dom",
      "titulo": "DOM: LIQUIDEZ EN TIEMPO REAL",
      "subtitulo": "Observar el Order Book para ver dónde se está acumulando la liquidez pasiva AHORA.",
      "datos": {
        "instrumento": "NQ Futures",
        "nota_accion": "El DOM muestra las órdenes límite pendientes en BID y ASK. Es la fuente de la liquidez pasiva que el Footprint consume.",
        "niveles": [
          {
            "precio": "21451.50",
            "bid_qty": 500,
            "ask_qty": 1200
          },
          {
            "precio": "21451.25",
            "bid_qty": 800,
            "ask_qty": 1500
          },
          {
            "precio": "21451.00",
            "bid_qty": 1200,
            "ask_qty": 900
          },
          {
            "precio": "21450.75",
            "bid_qty": 1500,
            "ask_qty": 600
          }
        ]
      },
      "guion_teleprompter": "El DOM, o Depth of Market, es la ventana a la liquidez pasiva *actual*. Mientras el Footprint te muestra lo que *ya pasó* dentro de la vela, el DOM te muestra lo que *está esperando* en este instante. Observar el DOM te ayuda a contextualizar la absorción: si hay una inyección agresiva de compra, pero el Ask está muy profundo, esa agresividad será absorbida por esa liquidez pasiva, frenando el movimiento. Si el BID está muy delgado, una venta agresiva lo consumirá rápido. Usar el DOM junto al Footprint es poderoso: el Footprint te dice que hubo absorción en el máximo, y el DOM te muestra *cuánta* liquidez pasiva quedó esperando en ese nivel o cerca. Esto permite definir stops y objetivos con precisión estructural, no con porcentajes arbitrarios. Es la confirmación en tiempo real de dónde está el 'muro' de liquidez que detiene o impulsa el precio. No es solo ver números; es entender la disposición de la contraparte."
    },
    {
      "id": 9,
      "tipo": "definition-card",
      "titulo": "GLOSARIO AVANZADO: CONCEPTOS CLAVE",
      "subtitulo": "Definiciones precisas para operar con la mentalidad de la subasta.",
      "datos": {
        "definiciones": [
          {
            "termino": "Stacked Imbalance",
            "descripcion": "Secuencia de tres o más niveles consecutivos donde el volumen agresivo de un lado supera significativamente al otro (ej. Ask > 3x Bid). Indica convicción agresiva sostenida.",
            "ejemplo": "Un Stacked Imbalance alcista en el Footprint confirma la ruptura del VAH."
          },
          {
            "termino": "Absorption",
            "descripcion": "Gran volumen agresivo en un extremo (ej. máximos) sin avance de precio, porque la liquidez pasiva lo absorbe. Señal de agotamiento y posible giro.",
            "ejemplo": "Vimos absorción clara en el VAH: 300 contratos comprados y precio estancado."
          },
          {
            "termino": "POC",
            "descripcion": "Point of Control. Nivel de precio con el mayor volumen negociado en el periodo, zona de máxima aceptación y equilibrio.",
            "ejemplo": "El precio tiende a regresar al POC tras una expansión direccional."
          },
          {
            "termino": "CVD Divergence",
            "descripcion": "Cuando el precio hace un nuevo máximo, pero el CVD hace un máximo más bajo. Indica que la agresividad subyacente no es sostenible y hay agotamiento.",
            "ejemplo": "Precio sube, pero CVD diverge a la baja, señal de posible reversión."
          },
          {
            "termino": "Single Prints",
            "descripcion": "Niveles donde solo una dirección ejecutó volumen agresivo (solo Bid o solo Ask), indicando iniciativa sin oposición inmediata.",
            "ejemplo": "Consecutivos Single Prints en dirección de un Stacked Imbalance son confirmación potente."
          }
        ]
      },
      "guion_teleprompter": "Para operar con rigor, la terminología debe ser precisa. Un Stacked Imbalance no es solo un desequilibrio; es una secuencia de tres o más niveles con una ratio clara, confirmando convicción. La Absorción es el contrapunto: mucha agresividad sin movimiento, porque la liquidez pasiva está conteniendo. El POC es el ancla estructural, el nivel de máxima aceptación. El CVD Divergence es una alerta de agotamiento, más fiable que solo mirar el precio. Y los Single Prints, niveles con iniciativa sin oposición, son confirmaciones potentes. Dominar estos conceptos te permite dejar de interpretar velas y empezar a leer la mecánica de la subasta. No son jerga; son el lenguaje técnico que describe la interacción real entre agresividad y liquidez pasiva. Si no entiendes la diferencia entre Absorción y Stacked Imbalance, estás operando a ciegas, asumiendo que todo volumen agresivo es positivo."
    },
    {
      "id": 10,
      "tipo": "key-points-card",
      "titulo": "ERRORES HABITUALES Y MATICES CRÍTICOS",
      "subtitulo": "Evitando trampas: la diferencia entre correlación y causalidad en Order Flow.",
      "datos": {
        "kicker": "RIESGO OPERATIVO",
        "izquierda": {
          "etiqueta": "RIESGOS COMUNES",
          "titulo": "Lo que NO debes hacer",
          "items": [
            "Operar solo por Delta sin validar la naturaleza del volumen en Footprint.",
            "Entrar en rupturas sin confirmar volumen agresivo real en el nivel roto.",
            "Ignorar el contexto estructural del Volume Profile (POC, VAH, VAL).",
            "Persistir en una dirección tras señales claras de Absorción o CVD Divergence."
          ]
        },
        "derecha": {
          "etiqueta": "PRÁCTICA AVANZADA",
          "titulo": "La metodología DSTRADE",
          "items": [
            "Validar Stacked Imbalance (3+ niveles, 3:1+) en Footprint antes de entrar.",
            "Esperar pullbacks a zonas de liquidez estructural (POC, VAH/VAL).",
            "Usar CVD para confirmar la sostenibilidad de la intención agresiva.",
            "Definir Stop Loss basado en estructura (LVN, zona de absorción), no en porcentaje."
          ]
        }
      },
      "guion_teleprompter": "Los errores más costosos provienen de la simplificación. El error número uno es confiar solo en el Delta; el Footprint te dice *cómo* se generó ese delta. El segundo es entrar en rupturas sin ver el volumen agresivo real; una ruptura sin pies es una trampa de liquidez. El tercer error es operar sin el mapa del Volume Profile; ignorar el POC es ignorar el punto de máxima aceptación histórica. La solución es un proceso secuencial: primero, identifica la zona estructural con Volume Profile. Segundo, espera el pullback. Tercero, usa Footprint para confirmar si es un Stacked Imbalance o Absorción. Cuarto, usa CVD para confirmar la sostenibilidad. Finalmente, tu stop loss no es un número arbitrario; es estructural: debe ir detrás de un LVN o en el lado opuesto de un POC. Esta disciplina te protege de las trampas de liquidez y te enfoca en la mecánica real de la subasta."
    },
    {
      "id": 11,
      "tipo": "chart-card",
      "titulo": "EJEMPLO PRÁCTICO: ALINEACIÓN PERFECTA",
      "subtitulo": "Trade exit en POC con confirmación de Stacked Imbalance y CVD.",
      "datos": {
        "svg": "<svg viewBox=\"0 0 800 400\" xmlns=\"http://www.w3.org/2000/svg\"><defs><style>.grid{fill:none;stroke:rgba(255,255,255,0.05)}.band{fill:none;stroke:#E06E47;stroke-width:2}.poc{fill:none;stroke:#E06E47;stroke-width:3;stroke-dasharray:5,5}.cvd-line{fill:none;stroke:#6BCB77;stroke-width:2}.hh-label{fill:#6BCB77;font-family:Inter,sans-serif;font-size:12px;font-weight:600}.price-label{fill:#FFFFFF;font-family:Inter,sans-serif;font-size:11px}.metric{fill:#B8C0CC;font-family:Inter,sans-serif;font-size:10px}</style></defs><rect class=\"grid\" width=\"800\" height=\"400\"/><!-- Price axis --><line x1=\"100\" y1=\"50\" x2=\"100\" y2=\"350\" stroke=\"rgba(255,255,255,0.1)\"/><!-- Candles --><rect x=\"150\" y=\"220\" width=\"40\" height=\"80\" fill=\"#2E7D32\"/><!-- Bull candle --><rect x=\"200\" y=\"180\" width=\"40\" height=\"120\" fill=\"#1565C0\"/><!-- Bear candle --><rect x=\"250\" y=\"200\" width=\"40\" height=\"100\" fill=\"#2E7D32\"/><!-- Green candle at POC --><rect x=\"300\" y=\"240\" width=\"40\" height=\"60\" fill=\"#1565C0\"/><!-- Blue candle --><rect x=\"350\" y=\"210\" width=\"40\" height=\"90\" fill=\"#2E7D32\"/><!-- Green candle --><rect x=\"400\" y=\"230\" width=\"40\" height=\"70\" fill=\"#1565C0\"/><!-- Blue candle --><rect x=\"450\" y=\"250\" width=\"40\" height=\"50\" fill=\"#2E7D32\"/><!-- Green candle --><rect x=\"500\" y=\"270\" width=\"40\" height=\"30\" fill=\"#1565C0\"/><!-- Small green candle --><rect x=\"550\" y=\"280\" width=\"40\" height=\"20\" fill=\"#1565C0\"/><!-- Mini green candle --><line class=\"poc\" x1=\"320\" y1=\"50\" x2=\"320\" y2=\"350\"/><text class=\"price-label\" x=\"325\" y=\"48\">POC</text><text class=\"price-label\" x=\"325\" y=\"365\">21448.50</text><!-- CVD line --><path class=\"cvd-line\" d=\"M100,300 L150,280 L200,260 L250,240 L300,220 L350,200 L400,180 L450,165 L500,155 L550,148 L600,145\"/><text class=\"hh-label\" x=\"610\" y=\"143\">CVD: HH</text><!-- Volume Profile bar --><rect x=\"700\" y=\"250\" width=\"20\" height=\"100\" fill=\"#E06E47\"/><rect x=\"700\" y=\"270\" width=\"20\" height=\"80\" fill=\"#E06E47\"/><rect x=\"700\" y=\"290\" width=\"20\" height=\"60\" fill=\"#E06E47\"/><rect x=\"700\" y=\"310\" width=\"20\" height=\"40\" fill=\"#E06E47\"/><rect x=\"700\" y=\"330\" width=\"20\" height=\"20\" fill=\"#E06E47\"/><text class=\"price-label\" x=\"725\" y=\"248\">POC</text><text class=\"price-label\" x=\"725\" y=\"358\">VAH</text><!-- Metrics --><text class=\"metric\" x=\"15\" y=\"20\">POC hit: Sí ✓</text><text class=\"metric\" x=\"15\" y=\"35\">Stacked Imbalance (3+): Confirmado ✓</text><text class=\"metric\" x=\"15\" y=\"50\">CVD Alignment: HH/HL ✓</text><text class=\"metric\" x=\"15\" y=\"65\">Stop: por debajo de LVN</text></svg>",
        "titulo": "Entrada en POC con Confirmación",
        "descripcion": "Elprecio retrocede al POC (línea discontinua en verde). En ese nivel, el Footprint muestra un Stacked Imbalance alcista (velas verdes/azules crecientes de volumen), y el CVD hace Higher Highs (línea verde ascendente). Esta alineación confirma la entrada. Stop definido estructuralmente.",
        "metrics": [
          {
            "label": "POC hit",
            "value": "Sí",
            "accent": true
          },
          {
            "label": "Stacked Imbalance (3+)",
            "value": "Confirmado",
            "accent": true
          },
          {
            "label": "CVD Alignment",
            "value": "HH/HL",
            "accent": true
          },
          {
            "label": "Stop below LVN",
            "value": "Estructural",
            "accent": false
          }
        ]
      },
      "guion_teleprompter": "Imaginemos un escenario ideal: el mercado está en tendencia alcista, pero retrocede a nuestro POC. En ese nivel clave, no vemos solo un rebote; vemos en el Footprint un Stacked Imbalance alcista claro, confirmando que la agresividad compradora está reingresando con convicción. Simultáneamente, el CVD está haciendo Higher Highs junto con el precio. Esta alineación de tres elementos —Mapa (VP), Microscopio (FP), Confirmación (CVD)— es la señal de alta probabilidad. Entramos en Long en el POC, definiendo el stop loss no arbitrariamente, sino estructuralmente, por debajo de un LVN reciente o del mínimo de la absorción previa. Este enfoque elimina la subjetividad. No estamos adivinando; estamos leyendo la evidencia de la subasta. Este es el nivel de precisión que ofrece el Order Flow, permitiendo que el riesgo esté definido por la estructura del mercado, no por la emoción del trader."
    },
    {
      "id": 12,
      "tipo": "chart-card",
      "titulo": "EJEMPLO PRÁCTICO: TRAMPA DE ABSORCIÓN",
      "subtitulo": "Fallo de ruptura: volumen agresivo sin avance de precio.",
      "datos": {
        "svg": "<svg viewBox=\"0 0 800 400\" xmlns=\"http://www.w3.org/2000/svg\"><defs><style>.grid{fill:none;stroke:rgba(255,255,255,0.05)}.band{fill:none;stroke:#E06E47;stroke-width:2}.poc{fill:none;stroke:#E06E47;stroke-width:3;stroke-dasharray:5,5}.absorption{fill:#795548}.cvd-flat{fill:none;stroke:#9E9E9E;stroke-width:2;stroke-dasharray:5,3}.trap-label{fill:#FF9800;font-family:Inter,sans-serif;font-size:11px;font-weight:600}.price-label{fill:#FFFFFF;font-family:Inter,sans-serif;font-size:11px}.metric{fill:#B8C0CC;font-family:Inter,sans-serif;font-size:10px}</style></defs><rect class=\"grid\" width=\"800\" height=\"400\"/><!-- VAH line --><line x1=\"320\" y1=\"50\" x2=\"320\" y2=\"350\" stroke=\"#E06E47\" stroke-width=\"2\"/><text class=\"price-label\" x=\"325\" y=\"48\">VAH</text><text class=\"price-label\" x=\"325\" y=\"365\">21451.25</text><!-- Candles: false breakout --><rect x=\"150\" y=\"220\" width=\"40\" height=\"80\" fill=\"#2E7D32\"/><!-- Green candle at POC --><rect x=\"200\" y=\"150\" width=\"40\" height=\"150\" fill=\"#1565C0\"/><!-- Blue candle pushing to VAH --><rect x=\"250\" y=\"80\" width=\"40\" height=\"220\" fill=\"#1565C0\"/><!-- Strong blue candle at VAH --><rect x=\"300\" y=\"100\" width=\"40\" height=\"200\" fill=\"#1565C0\"/><!-- Very strong blue --><!-- ABSORPTION zone with many orders (thin red bars) --><rect x=\"200\" y=\"80\" width=\"40\" height=\"180\" fill=\"#795548\"/><rect x=\"250\" y=\"70\" width=\"40\" height=\"190\" fill=\"#795548\"/><rect x=\"300\" y=\"60\" width=\"40\" height=\"200\" fill=\"#795548\"/><!-- CVD flat/diverging --><path class=\"cvd-flat\" d=\"M100,280 L150,290 L200,300 L250,310 L300,325 L350,340 L400,350\"/><text class=\"trap-label\" x=\"315\" y=\"50\">TRAMPA</text><text class=\"trap-label\" x=\"315\" y=\"80\">Absorción</text><!-- Arrow showing reversal --><path d=\"M320,350 L370,320 L400,340\" stroke=\"#FF9800\" stroke-width=\"3\" fill=\"none\" marker-end=\"url(#arrow)\"/><!-- Metrics --><text class=\"metric\" x=\"15\" y=\"20\">VAH Break: Sí ✓</text><text class=\"metric\" x=\"15\" y=\"35\">Footprint Absorption: Masiva ⚠️</text><text class=\"metric\" x=\"15\" y=\"50\">CVD Flattening: Confirmado ⚠️</text><text class=\"metric\" x=\"15\" y=\"65\">Reversal to VA: Completo</text></svg>",
        "titulo": "Fallo de Ruptura por Absorción",
        "descripcion": "Elprecio rompe el VAH (línea naranja) con momentum aparente, pero el Footprint muestra absorción masiva: muchas órdenes agresivas comprando (velas azules fuertes) pero sin llegar a subir el precio sostenidamente. El CVD se aplana (línea gris discontinua), indicando que la agresividad fue contenida. La liquidez pasiva absorbió la presión y el precio retrocedió al Value Area.",
        "metrics": [
          {
            "label": "VAH Break",
            "value": "Sí",
            "accent": true
          },
          {
            "label": "Footprint Absorption",
            "value": "Masiva",
            "accent": true
          },
          {
            "label": "CVD Flattening",
            "value": "Confirmado",
            "accent": true
          },
          {
            "label": "Reversal to VA",
            "value": "Completo",
            "accent": false
          }
        ]
      },
      "guion_teleprompter": "El ejemplo de la trampa es tan importante como el de la entrada. El precio rompe el VAH, generando euforia, pero al mirar el Footprint, vemos que esa vela de ruptura es, en realidad, una vela de Absorción: enormes compras agresivas en los máximos, pero el precio no avanza significativamente. El CVD no confirma la fuerza; se aplana. Esto es una señal de agotamiento. La liquidez pasiva está absorbiendo la agresividad, conteniendo el movimiento. El resultado es una reversión violenta de vuelta al Value Area. Esta lección es vital: nunca confíes en una ruptura solo por el precio. Siempre valida la *calidad* del movimiento con el Footprint. Si la agresividad no se traduce en avance de precio sostenido, es una trampa de liquidez diseñada para capturar a los traders reactivos. La absorción es el aviso de que la subasta se está deteniendo en ese nivel."
    },
    {
      "id": 13,
      "tipo": "analysis-card",
      "titulo": "LA VISIÓN COMPLETA: MAPA, MICROSCOPIO, CONFIRMACIÓN",
      "subtitulo": "Integrando Volume Profile, Footprint y CVD en un único marco de decisión.",
      "datos": {
        "titulo": "Marco de Decisión DSTRADE",
        "points": [
          "1. Volume Profile: Identifica el contexto estructural (POC, VAH/VAL). ¿Dónde está la liquidez pasiva clave?",
          "2. Footprint: Analiza la microestructura en el nivel clave. ¿Es Stacked Imbalance o Absorción?",
          "3. CVD: Confirma la sostenibilidad de la intención. ¿El flujo agresivo es acumulativo o divergente?",
          "4. DOM: Verifica la liquidez pasiva *actual* para definir riesgos precisos."
        ],
        "quote": "No es una herramienta, es un sistema de validación cruzada de la mecánica de la subasta."
      },
      "guion_teleprompter": "Para resumir la aplicación, necesitamos un sistema de validación cruzada. Primero, el Volume Profile nos da el mapa: dónde están los puntos de interés estructurales como el POC. Segundo, el Footprint es el microscopio: nos dice si el precio en ese POC está siendo impulsado por convicción (Stacked Imbalance) o frenado (Absorción). Tercero, el CVD es el termómetro de la intención: ¿es una fuerza real o un pico temporal? Finalmente, el DOM nos da la realidad en tiempo real de la liquidez pasiva disponible. Un trade solo es válido cuando estos cuatro elementos convergen. Si el precio está en el POC, pero el Footprint muestra absorción, no hay trade. Si hay Stacked Imbalance, pero el CVD diverge, tampoco hay trade. Este enfoque sistemático elimina la subjetividad y te permite operar con la certeza de que estás alineado con la mecánica real de la subasta, no con el ruido del mercado."
    },
    {
      "id": 14,
      "tipo": "concept-card",
      "titulo": "SINGLE PRINTS: INICIATIVA SIN OPOSICIÓN",
      "subtitulo": "Identificando niveles donde solo una dirección ejecutó volumen agresivo.",
      "datos": {
        "kicker": "CONFIRMACIÓN DE INICIATIVA",
        "conceptos": [
          {
            "icono": "➡️",
            "titulo": "Definición",
            "descripcion": "Niveles de precio donde solo hay volumen agresivo en el Bid (solo ventas) o solo en el Ask (solo compras), sin contraparte inmediata.",
            "tags": [
              "INICIATIVA",
              "SIN OPOSICIÓN"
            ]
          },
          {
            "icono": "🔥",
            "titulo": "Importancia",
            "descripcion": "Muestran iniciativa pura sin fricción de liquidez pasiva en ese tick. Son confirmaciones potentes cuando ocurren consecutivamente en dirección de un Stacked Imbalance.",
            "tags": [
              "CONFIRMACIÓN",
              "FUERZA"
            ]
          },
          {
            "icono": "💡",
            "titulo": "Aplicación",
            "descripcion": "Busca Single Prints consecutivos en la misma dirección del desequilibrio para aumentar la confianza en la tesis de entrada, validando la fuerza del Stacked Imbalance.",
            "tags": [
              "VALIDACIÓN",
              "FUERZA_AGRESIVA"
            ]
          }
        ]
      },
      "guion_teleprompter": "Los Single Prints son una herramienta de confirmación de alta pureza. Representan niveles donde la agresividad fue total y no hubo oposición inmediata en el libro de órdenes. Si un nivel solo registra volumen en el Ask, significa que hubo compras agresivas sin que existiera una liquidez pasiva de venta inmediata para consumirlas. Esto indica una iniciativa muy fuerte. Cuando observamos una secuencia de Single Prints en la dirección de un Stacked Imbalance, la convicción de los participantes de gran tamaño se refuerza exponencialmente. No es un indicador de entrada por sí solo, sino un validador de la tesis. Nos ayuda a diferenciar un desequilibrio frágil de uno sostenido por una fuerza agresiva ininterrumpida. Esta capa de análisis, sumada a los otros tres elementos, nos lleva de una simple observación a una lectura mecánica y robusta de la subasta."
    },
    {
      "id": 15,
      "tipo": "key-points-card",
      "titulo": "RESUMEN DEL MARCO DE DECISIÓN",
      "subtitulo": "Checklist final antes de ejecutar cualquier operación.",
      "datos": {
        "kicker": "CHECKLIST OPERATIVO",
        "izquierda": {
          "etiqueta": "PREGUNTA ESTRUCTURAL",
          "titulo": "¿Dónde está la liquidez pasiva clave?",
          "items": [
            "¿El precio está en POC, VAH o VAL?",
            "¿Hay un LVN o HVN relevante cerca?",
            "¿El DOM muestra profundidad en la zona de interés?"
          ]
        },
        "derecha": {
          "etiqueta": "PREGUNTA DE FLUJO",
          "titulo": "¿Cuál es la calidad del movimiento?",
          "items": [
            "¿Footprint muestra Stacked Imbalance (3+ niveles, 3:1+)?",
            "¿O muestra Absorción (volumen alto sin avance de precio)?",
            "¿CVD confirma la sostenibilidad de la intención agresiva?"
          ]
        }
      },
      "guion_teleprompter": "Antes de presionar el botón de entrada, hazte estas preguntas de manera secuencial. Primero, el mapa: ¿estamos en un nivel estructural importante definido por el Volume Profile? Si no, el contexto es débil. Segundo, el microscopio: ¿el Footprint confirma una convicción sostenida (Stacked Imbalance) o es un rechazo (Absorción)? Tercero, la confirmación: ¿el CVD soporta esa convicción? Si respondes afirmativamente a todos los puntos, tienes una tesis mecánica sólida. Si hay inconsistencias, el trade no se ejecuta. Este proceso de validación cruzada es lo que transforma la especulación en análisis mecánico. No buscamos el movimiento perfecto, sino la alineación de la mecánica de la subasta. Esta disciplina es lo que separa la operación emocional de la operación basada en evidencia de mercado."
    },
    {
      "id": 16,
      "tipo": "analysis-card",
      "titulo": "LA MENTALIDAD DEL OPERADOR DE ORDER FLOW",
      "subtitulo": "De la predicción a la lectura de la realidad del mercado.",
      "datos": {
        "titulo": "El Mercado es una Subasta, no un Oráculo",
        "points": [
          "No se trata de predecir el futuro, sino de leer la intención actual de los participantes de gran tamaño.",
          "El mercado recompensa la ejecución basada en la mecánica de la subasta, no en opiniones o pronósticos.",
          "El riesgo se define por la estructura (LVN, POC, Absorción), no por porcentajes arbitrarios.",
          "La comprensión profunda de la interacción agresivo-pasivo es tu ventaja competitiva."
        ],
        "quote": "El Order Flow es la ventana a la intención real; es la mecánica, no la magia."
      },
      "guion_teleprompter": "Es crucial cambiar la mentalidad: el mercado no es un oráculo que podemos predecir con certeza, es una subasta dinámica donde la liquidez pasiva y la agresividad compiten. Tu ventaja no es saber qué pasará, sino saber *por qué* está pasando ahora. El Order Flow te da esa respuesta mecánica. El riesgo debe estar anclado a la estructura del mercado —por ejemplo, por debajo de un LVN o en el lado opuesto de un POC—, no a un porcentaje de riesgo inventado. Esta disciplina te protege de la sobreconfianza. La comprensión de que el precio busca liquidez es el principio rector. Los participantes de gran tamaño necesitan contrapartida, y esa contrapartida está en los bloques pasivos. Operar bajo esta premisa te permite ser paciente, esperar la alineación perfecta de Mapa, Microscopio y Confirmación, y ejecutar con la máxima convicción técnica."
    },
    {
      "id": 17,
      "tipo": "concept-card",
      "titulo": "RESUMEN DE LA MECÁNICA DE LA SUBASTA",
      "subtitulo": "El ciclo completo: Liquidez -> Agresividad -> Consumo -> Desplazamiento.",
      "datos": {
        "kicker": "CICLO DE MERCADO",
        "conceptos": [
          {
            "icono": "💧",
            "titulo": "Liquidez Pasiva (DOM)",
            "descripcion": "Provee la contraparte en BID/ASK, creando puntos de interés estructurales.",
            "tags": [
              "LIQUIDEZ",
              "ESTRUCTURA"
            ]
          },
          {
            "icono": "⚡",
            "titulo": "Agresividad (Market Orders)",
            "descripcion": "Consume la liquidez pasiva, siendo el motor del movimiento tick a tick.",
            "tags": [
              "CONSUMO",
              "IMPULSO"
            ]
          },
          {
            "icono": "🔍",
            "titulo": "Footprint (Microscopio)",
            "descripcion": "Muestra el consumo en cada nivel, identificando Absorción o Stacked Imbalance.",
            "tags": [
              "ANÁLISIS",
              "INTENCIÓN"
            ]
          },
          {
            "icono": "🗺️",
            "titulo": "Volume Profile (Mapa)",
            "descripcion": "Define el contexto estructural (POC, VAH/VAL) donde la liquidez pasiva es más significativa.",
            "tags": [
              "CONTEXTO",
              "ESTRUCTURA"
            ]
          }
        ]
      },
      "guion_teleprompter": "Para finalizar la parte técnica, visualicemos el ciclo completo. Todo comienza con la Liquidez Pasiva en el DOM, creando los puntos de interés. Luego, entra la Agresividad, consumiendo esa liquidez. El Footprint nos registra ese consumo en detalle, permitiéndonos distinguir si fue una absorción o un desequilibrio sostenido. Finalmente, el Volume Profile nos da el mapa de dónde está la liquidez más importante históricamente. Estos cuatro elementos no son independientes; son secuenciales y dependientes. El POC (VP) te dice dónde buscar; el Footprint te dice qué buscar; el CVD te dice si es real; y el DOM te da la confirmación en tiempo real. Entender este ciclo completo es entender la mecánica de la subasta. No estás adivinando; estás leyendo el registro de transacciones de los participantes de gran tamaño. Esta comprensión te otorga una ventaja mecánica sobre cualquier indicador basado en el precio pasado."
    },
    {
      "id": 18,
      "tipo": "key-points-card",
      "titulo": "REGLAS DE OPERACIÓN DSTRADE",
      "subtitulo": "Síntesis práctica para la ejecución disciplinada.",
      "datos": {
        "kicker": "DISCIPLINA",
        "izquierda": {
          "etiqueta": "NUNCA",
          "titulo": "Evitar Trampas",
          "items": [
            "Operar solo por el color de la vela (verde/rojo).",
            "Entrar en rupturas sin Footprint confirmation.",
            "Ignorar el contexto del POC/VAH/VAL.",
            "Definir stop loss basado en porcentajes arbitrarios."
          ]
        },
        "derecha": {
          "etiqueta": "SIEMPRE",
          "titulo": "Validar Mecánica",
          "items": [
            "Validar Stacked Imbalance (3+ niveles, 3:1+) en Footprint.",
            "Esperar pullback a zona de liquidez estructural (POC, VAH/VAL).",
            "Usar CVD para confirmar la sostenibilidad de la intención.",
            "Definir stop loss en estructura (LVN, zona de absorción)."
          ]
        }
      },
      "guion_teleprompter": "La disciplina es el puente entre el conocimiento técnico y la rentabilidad. Hay reglas claras que definen la operativa basada en Order Flow. Nunca operes solo por el color de la vela; eso es reactivo y erróneo. Siempre valida cualquier ruptura con el Footprint; sin desequilibrio real, es ruido. Nunca ignores el contexto del Volume Profile; el POC es tu ancla estructural. Y nunca definas tu riesgo por un porcentaje; defínelo por la estructura de la subasta, por ejemplo, detrás de un LVN o en la zona de absorción. La regla de oro es: espera el pullback a una zona de liquidez estructural, y solo entra si el Footprint y el CVD confirman una convicción agresiva sostenida. Esta metodología te protege de las trampas de liquidez y te enfoca en la mecánica real, no en la emoción del mercado. Esta es la diferencia entre operar y gestionar una subasta."
    },
    {
      "id": 19,
      "tipo": "diagram-card",
      "titulo": "FLUJO DE ANÁLISIS INTEGRADO",
      "subtitulo": "De la macroestructura (VP) al microdetalle (FP) y confirmación (CVD).",
      "datos": {
        "svg": "<svg viewBox=\"0 0 900 500\" xmlns=\"http://www.w3.org/2000/svg\"><defs><style>.node{fill:#1E2636;stroke:rgba(255,255,255,0.12);stroke-width:1;border-radius:8px;padding:12px}.node-title{fill:#FFFFFF;font-family:Montserrat,sans-serif;font-size:14px;font-weight:700}.node-desc{fill:#A0AAB8;font-family:Inter,sans-serif;font-size:11px;margin-top:6px}.connector{fill:none;stroke:#E06E47;stroke-width:2;marker-end:url(#arrow)}.vp-node{background:linear-gradient(135deg,#151B26 0%,#1E2636 100%)}.fp-node{background:linear-gradient(135deg,#1E2636 0%,#2C3A4A 100%)}.cvd-node{background:linear-gradient(135deg,#2C3A4A 0%,#3A4B50 100%)}.dom-node{background:linear-gradient(135deg,#3A4B50 0%,#475B60 100%)}.entry-node{background:linear-gradient(135deg,#E06E47 0%,#FF7F50 100%)}.arrow{fill:#E06E47}.flow-step{fill:none;stroke:#E06E47;stroke-width:2}.step-text{fill:#FFFFFF;font-family:Inter,sans-serif;font-size:13px;font-weight:600}.legend-item{fill:#FFFFFF;font-family:Inter,sans-serif;font-size:11px}.legend-color{stroke:#E06E47;stroke-width:2}.legend-bg{fill:#1E2636}</style><defs><marker id=\"arrow\" markerWidth=\"10\" markerHeight=\"10\" refX=\"10\" refY=\"3\" orient=\"auto\"><polygon points=\"0,0 10,3 0,6\" fill=\"#E06E47\"/></marker></defs><rect class=\"legend-bg\" x=\"720\" y=\"20\" width=\"170\" height=\"180\" rx=\"8\"/><text x=\"730\" y=\"45\" class=\"legend-title\" font-weight=\"800\">LEYENDA</text><rect x=\"725\" y=\"60\" width=\"15\" height=\"15\" stroke=\"#E06E47\" stroke-width=\"2\"/><text x=\"750\" y=\"72\" class=\"legend-item\">VP: Mapa histórico</text><rect x=\"725\" y=\"85\" width=\"15\" height=\"15\" stroke=\"#4A8FE7\" stroke-width=\"2\"/><text x=\"750\" y=\"97\" class=\"legend-item\">FP: Microscopio</text><rect x=\"725\" y=\"110\" width=\"15\" height=\"15\" stroke=\"#6BCB77\" stroke-width=\"2\"/><text x=\"750\" y=\"122\" class=\"legend-item\">CVD: Confirmación</text><rect x=\"725\" y=\"135\" width=\"15\" height=\"15\" stroke=\"#FFD93D\" stroke-width=\"2\"/><text x=\"750\" y=\"147\" class=\"legend-item\">DOM: Verificación</text><!-- Flow: VP → FP → CVD → DOM → Entry --><rect x=\"100\" y=\"200\" width=\"200\" height=\"80\" class=\"vp-node\"><text x=\"120\" y=\"225\" class=\"node-title\">VOLUME PROFILE</text><text x=\"120\" y=\"245\" class=\"node-desc\">POC, VAH, VAL</text></rect><rect x=\"350\" y=\"200\" width=\"200\" height=\"80\" class=\"fp-node\"><text x=\"370\" y=\"225\" class=\"node-title\">FOOTPRINT</text><text x=\"370\" y=\"245\" class=\"node-desc\">Stacked Imbalance / Absorción</text></rect><rect x=\"600\" y=\"200\" width=\"200\" height=\"80\" class=\"cvd-node\"><text x=\"620\" y=\"225\" class=\"node-title\">CVD</text><text x=\"620\" y=\"245\" class=\"node-desc\">Higher Highs / Divergence</text></rect><rect x=\"850\" y=\"200\" width=\"200\" height=\"80\" class=\"entry-node\"><text x=\"865\" y=\"225\" class=\"node-title\">ENTRADA</text><text x=\"865\" y=\"245\" class=\"node-desc\">Stop: estructural</text></rect><path d=\"M300,240 L350,240\" class=\"connector\"/><path d=\"M550,240 L600,240\" class=\"connector\"/><path d=\"M800,240 L850,240\" class=\"connector\"/><text x=\"275\" y=\"195\" class=\"flow-step\">1</text><text x=\"525\" y=\"195\" class=\"flow-step\">2</text><text x=\"775\" y=\"195\" class=\"flow-step\">3</text><text x=\"950\" y=\"195\" class=\"flow-step\">4</text></svg>",
        "leyenda": [
          {
            "color": "#E06E47",
            "label": "VP: Mapa de liquidez pasiva histórica"
          },
          {
            "color": "#4A8FE7",
            "label": "FP: Microscopio de la interacción agresivo-pasivo actual"
          },
          {
            "color": "#6BCB77",
            "label": "CVD: Termómetro de la sostenibilidad de la intención"
          },
          {
            "color": "#FFD93D",
            "label": "DOM: Verificación de liquidez pasiva en tiempo real"
          }
        ],
        "caption": "La convergencia de estos cuatro elementos define una tesis de alta probabilidad en la mecánica de la subasta."
      },
      "guion_teleprompter": "Visualicemos el proceso completo como un flujo de decisión. Comenzamos con el Volume Profile para mapear las zonas de liquidez pasiva clave, como el POC. Esperamos a que el precio llegue a esa zona. En ese punto, cambiamos al Footprint para ver la microestructura: ¿hay un Stacked Imbalance o es Absorción? Si es un desequilibrio, verificamos el CVD para asegurar que la agresividad es sostenible y no un pico temporal. Finalmente, el DOM nos da la confirmación en tiempo real de la liquidez disponible. Este flujo no es lineal, es de validación cruzada. Cada herramienta refina la tesis de la anterior. No se trata de usar todas las herramientas, sino de saber *cuándo* usar cada una y *qué* pregunta responder. Esta integración es lo que transforma la observación en una ventaja mecánica y sistemática en el trading de Order Flow."
    },
    {
      "id": 20,
      "tipo": "cierre",
      "titulo": "TRES REGLAS PARA TU OPERATIVA DIARIA",
      "subtitulo": "Síntesis práctica: Liquidez atrae, Desequilibrio confirma, Absorción anuncia giro.",
      "datos": {
        "puntos": [
          {
            "numero": "01",
            "titulo": "LA LIQUIDEZ ATRAE AL PRECIO",
            "detalle": "Los bloques pasivos en el DOM y VP son imanes; el precio busca donde hay contraparte disponible para ejecutar grandes órdenes."
          },
          {
            "numero": "02",
            "titulo": "EL DESEQUILIBRIO CONFIRMA LA INTENCION",
            "detalle": "Una ruptura sin volumen agresivo real en el Footprint es una trampa de liquidez y no una subasta válida."
          },
          {
            "numero": "03",
            "titulo": "LA ABSORCIÓN ANUNCIA EL GIRO",
            "detalle": "Alto volumen agresivo sin avance de precio indica que la liquidez pasiva está frenando el movimiento y señalando agotamiento."
          }
        ],
        "llamada": "Guarda este esquema, aplícalo en tu próxima sesión y observa la diferencia en la claridad de tu toma de decisiones. DSTRADE."
      },
      "guion_teleprompter": "Para concluir, quiero que te lleves estas tres reglas operativas como tu guía diaria. Primero, recuerda que la liquidez pasiva atrae al precio; los grandes participantes ejecutan donde hay contraparte disponible en el DOM y en los POC del Volume Profile. Segundo, toda ruptura debe ser validada por el Footprint: si no hay un Stacked Imbalance real, es ruido y trampa. Tercero, la Absorción es tu señal de alerta de agotamiento; mucho volumen sin avance de precio significa que la liquidez pasiva está conteniendo la agresividad y un giro es probable. Aplica este marco de validación cruzada en tu próxima sesión. El Order Flow no es una estrategia mágica, es la lectura precisa de la mecánica de la subasta. Deja de adivinar y empieza a leer la evidencia de lo que está sucediendo en tiempo real. Esto ha sido DSTRADE, enfocado en la comprensión técnica profunda. Hasta la próxima sesión de análisis de mercado."
    }
  ]
};
