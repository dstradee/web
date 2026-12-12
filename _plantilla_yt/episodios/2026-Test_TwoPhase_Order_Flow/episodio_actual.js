window.EPISODIO_EXTERNO = {
  "titulo": "I Studied Order Flow Trading for 5 Years — Footprint Charts Beat Everything",
  "marca": "DSTRADE",
  "diapositivas": [
    {
      "id": 1,
      "tipo": "portada",
      "titulo": "Introducción y Título del Episodio",
      "subtitulo": "",
      "datos": {
        "etiqueta": "EPISODIO EDUCATIVO · ORDER FLOW",
        "mercado": "Futuros E-mini S&P 500 (ES) & Nasdaq 100 (NQ)",
        "enfoque": "Microestructura y Análisis con Gráficos Footprint"
      },
      "guion_teleprompter": "Imagina que observas una vela que cierra verde, sólida, con un cuerpo grande. Tu instinto te dice: 'compra'. Entras en posición larga y un segundo después el precio se desploma, golpeando tu stop loss. ¿Qué falló? Mientras esa vela cerraba verde, muy probablemente había una cantidad masiva de órdenes de venta agresivas ejecutándose en el interior de la vela. Los compradores pasivos estaban absorbiendo esa presión, pero tú no podías verlo. Las velas tradicionales son una fachada; te muestran solo...",
      "_meta": {
        "justificacion_visual": "Inicia la lección estableciendo un contraste visual impactante sobre la incapacidad de las velas tradicionales frente a la potencia del footprint chart.",
        "animaciones_sugeridas": {
          "contenedor": "anim-fade-up",
          "elementos_internos": {
            "title": "emphasis-pulse"
          }
        }
      }
    },
    {
      "id": 2,
      "tipo": "comparativa",
      "titulo": "La Ilusión de la Vela Tradicional",
      "subtitulo": "",
      "datos": {
        "izquierda": {
          "etiqueta": "VELA JAPONESA TRADICIONAL",
          "titulo": "Información Superficial (OHLC)",
          "items": [
            "Vela alcista verde grande que sugiere fuerza compradora",
            "Oculta la absorción de ventas en la parte superior",
            "Induce a compras emocionales tardías (FOMO)",
            "Frecuentemente resulta en falsas rupturas y stop outs"
          ]
        },
        "derecha": {
          "etiqueta": "VELA FOOTPRINT (ORDEN FLOW)",
          "titulo": "Información de la Microestructura",
          "items": [
            "Revela el volumen real de compras y ventas por tick",
            "Muestra absorción pasiva de vendedores agresivos",
            "Permite anticipar el agotamiento antes del giro del precio",
            "Suministra zonas precisas de invalidez estructural"
          ]
        }
      },
      "guion_teleprompter": "Imagina que observas una vela que cierra verde, sólida, con un cuerpo grande. Tu instinto te dice: 'compra'. Entras en posición larga y un segundo después el precio se desploma, golpeando tu stop loss. ¿Qué falló? Mientras esa vela cerraba verde, muy probablemente había una cantidad masiva de órdenes de venta agresivas ejecutándose en el interior de la vela. Los compradores pasivos estaban absorbiendo esa presión, pero tú no podías verlo. Las velas tradicionales son una fachada; te muestran solo...",
      "_meta": {
        "justificacion_visual": "Contrasta lado a lado la vela tradicional que ciega al trader con la vela footprint que ilumina las transacciones reales en el micro-nivel.",
        "animaciones_sugeridas": {
          "contenedor": "anim-slide-left stagger-2",
          "elementos_internos": {
            "columna_derecha": "emphasis-glow"
          }
        }
      }
    },
    {
      "id": 3,
      "tipo": "definition-card",
      "titulo": "Fundamentos: Órdenes Agresivas vs. Pasivas",
      "subtitulo": "",
      "datos": {
        "definiciones": [
          {
            "termino": "Market Orders (Órdenes Agresivas)",
            "descripcion": "Órdenes de compra o venta inmediata al mejor precio disponible. Son las causantes de mover el precio al consumir la liquidez pasiva preexistente.",
            "ejemplo": "Un trader presiona 'Buy Market' consumiendo los contratos límites situados en el Ask.",
            "fonetica": "Már-ket Ór-ders"
          },
          {
            "termino": "Limit Orders (Órdenes Pasivas)",
            "descripcion": "Órdenes pendientes situadas en el libro a precios específicos. Proveen liquidez al mercado y detienen o ralentizan el avance del precio por absorción.",
            "ejemplo": "Un market maker coloca 500 contratos en el Ask en 4500 esperando ser ejecutado.",
            "fonetica": "Lí-mit Ór-ders"
          }
        ]
      },
      "guion_teleprompter": "Para dominar el Order Flow, primero debemos entender la mecánica básica de cualquier transacción. El mercado se compone exclusivamente de dos tipos de órdenes: agresivas y pasivas. Las órdenes de mercado son agresivas; quieren comprar o vender AHORA MISMO al precio que esté disponible. Las órdenes límite son pasivas; se sienten en el libro de órdenes a un precio específico, esperando a que alguien opere contra ellas. El libro de órdenes, o DOM (Depth of Market), muestra todas estas órdenes limit...",
      "_meta": {
        "justificacion_visual": "Establece la base conceptual más importante antes de pasar a gráficos más complejos, definiendo las fuerzas motrices del mercado.",
        "animaciones_sugeridas": {
          "contenedor": "anim-fade-up",
          "elementos_internos": {
            "definiciones": "stagger-3"
          }
        }
      }
    },
    {
      "id": 4,
      "tipo": "footprint",
      "titulo": "Anatomía del Footprint Chart",
      "subtitulo": "",
      "datos": {
        "vela_1": {
          "tipo": "alcista",
          "etiqueta": "Anatomía Básica",
          "niveles": [
            {
              "precio": "4501.25",
              "bid": 10,
              "ask": 45,
              "resaltado": "none"
            },
            {
              "precio": "4501.00",
              "bid": 120,
              "ask": 350,
              "resaltado": "none"
            },
            {
              "precio": "4500.75",
              "bid": 85,
              "ask": 190,
              "resaltado": "none"
            },
            {
              "precio": "4500.50",
              "bid": 210,
              "ask": 95,
              "resaltado": "none"
            }
          ]
        },
        "vela_2": {
          "tipo": "bajista",
          "etiqueta": "Lectura de Flujo",
          "niveles": [
            {
              "precio": "4501.00",
              "bid": 90,
              "ask": 15,
              "resaltado": "none"
            },
            {
              "precio": "4500.75",
              "bid": 310,
              "ask": 110,
              "resaltado": "none"
            },
            {
              "precio": "4500.50",
              "bid": 240,
              "ask": 80,
              "resaltado": "none"
            },
            {
              "precio": "4500.25",
              "bid": 50,
              "ask": 5,
              "resaltado": "none"
            }
          ]
        },
        "explicacion": "Columna Izquierda (Bid): Órdenes de Venta a Mercado vs. Compradores Pasivos. Columna Derecha (Ask): Órdenes de Compra a Mercado vs. Vendedores Pasivos."
      },
      "guion_teleprompter": "El gráfico Footprint toma esta interacción y la plasma visualmente dentro de cada vela. En lugar de ver un bloque sólido de color, vemos una cuadrícula detallada. Cada vela Footprint tiene dos columnas de datos en cada nivel de precio. La columna de la izquierda representa el volumen ejecutado en el Bid, es decir, las órdenes de venta a mercado que impactaron a los compradores pasivos. La columna de la derecha muestra el volumen ejecutado en el Ask, es decir, las órdenes de compra a mercado que ...",
      "_meta": {
        "justificacion_visual": "Muestra por primera vez un par de velas footprint reales para desmitificar las dos columnas (Bid vs Ask) y guiar la vista hacia el volumen transaccionado.",
        "animaciones_sugeridas": {
          "contenedor": "anim-scale-in",
          "elementos_internos": {
            "vela_1": "fp-anim-col-reveal",
            "vela_2": "fp-anim-bidask-reveal"
          }
        }
      }
    },
    {
      "id": 5,
      "tipo": "footprint",
      "titulo": "La Comparación Diagonal",
      "subtitulo": "",
      "datos": {
        "vela_1": {
          "tipo": "alcista",
          "etiqueta": "Lucha Diagonal",
          "niveles": [
            {
              "precio": "12105.00",
              "bid": 45,
              "ask": 310,
              "resaltado": "ask"
            },
            {
              "precio": "12104.75",
              "bid": 80,
              "ask": 250,
              "resaltado": "ask"
            },
            {
              "precio": "12104.50",
              "bid": 60,
              "ask": 95,
              "resaltado": "none"
            },
            {
              "precio": "12104.25",
              "bid": 25,
              "ask": 40,
              "resaltado": "none"
            }
          ]
        },
        "vela_2": {
          "tipo": "bajista",
          "etiqueta": "Interacción de Ticks",
          "niveles": [
            {
              "precio": "12104.75",
              "bid": 150,
              "ask": 30,
              "resaltado": "none"
            },
            {
              "precio": "12104.50",
              "bid": 290,
              "ask": 45,
              "resaltado": "bid"
            },
            {
              "precio": "12104.25",
              "bid": 320,
              "ask": 25,
              "resaltado": "bid"
            },
            {
              "precio": "12104.00",
              "bid": 95,
              "ask": 10,
              "resaltado": "none"
            }
          ]
        },
        "explicacion": "Compara el Bid en precio X diagonalmente arriba con el Ask en precio X+1. Los desequilibrios representan mayor urgencia y agresión del lado dominante."
      },
      "guion_teleprompter": "La clave para leer el Footprint es la comparación DIAGONAL. Comparas el volumen Bid a un precio con el volumen Ask al precio SUPERIOR. ¿Por qué diagonal? Porque los compradores agresivos en el precio X están luchando contra los vendedores pasivos en el precio X+1 tick. Si el Ask Volume en el precio X+1 es mucho más alto que el Bid Volume en el precio X, eso es presión compradora. No mires la fila completa; mira la interacción entre el esfuerzo de compra de un nivel y la resistencia de venta del ...",
      "_meta": {
        "justificacion_visual": "Visualiza la lectura en diagonal, que es un concepto que suele confundir a los principiantes. Los desequilibrios resaltados en diagonal aclaran la dinámica de inmediato.",
        "animaciones_sugeridas": {
          "contenedor": "anim-fade-in",
          "elementos_internos": {
            "vela_1": "fp-anim-imbalance"
          }
        }
      }
    },
    {
      "id": 6,
      "tipo": "footprint",
      "titulo": "Absorción: El Freno de Mano",
      "subtitulo": "",
      "datos": {
        "vela_1": {
          "tipo": "alcista",
          "etiqueta": "Vela Alcista Atrapada",
          "niveles": [
            {
              "precio": "15320.50",
              "bid": 850,
              "ask": 120,
              "resaltado": "absorcion"
            },
            {
              "precio": "15320.25",
              "bid": 720,
              "ask": 90,
              "resaltado": "absorcion"
            },
            {
              "precio": "15320.00",
              "bid": 250,
              "ask": 310,
              "resaltado": "none"
            },
            {
              "precio": "15319.75",
              "bid": 110,
              "ask": 190,
              "resaltado": "none"
            }
          ]
        },
        "vela_2": {
          "tipo": "bajista",
          "etiqueta": "Reversión Siguiente",
          "niveles": [
            {
              "precio": "15320.25",
              "bid": 410,
              "ask": 50,
              "resaltado": "none"
            },
            {
              "precio": "15320.00",
              "bid": 580,
              "ask": 85,
              "resaltado": "none"
            },
            {
              "precio": "15319.75",
              "bid": 390,
              "ask": 60,
              "resaltado": "none"
            },
            {
              "precio": "15319.50",
              "bid": 180,
              "ask": 15,
              "resaltado": "none"
            }
          ]
        },
        "explicacion": "Vela 1 cierra alcista pero con masivo Bid Volume en el máximo. Vendedores pasivos mantuvieron su posición; la vela siguiente se desploma confirmando el giro."
      },
      "guion_teleprompter": "Déjame mostrarte lo que significa. Aquí hay un ejemplo real de futuros NQ. Mira esta vela: cerró verde. Los traders tradicionales ven una vela verde y piensan 'alcista'. Pero mira dentro: en la parte superior de la vela, hay una venta agresiva masiva (alto Bid Volume) mientras que la compra agresiva (Ask Volume) es relativamente baja. Esto es ABSORCIÓN. Compradores pasivos están absorbiendo a los vendedores agresivos. La vela cierra verde porque el precio subió un tick, pero la estructura intern...",
      "_meta": {
        "justificacion_visual": "Ilustra el fenómeno de la absorción (alto volumen de venta ejecutado que detiene el precio porque hay compradores pasivos invisibles bloqueando la subida).",
        "animaciones_sugeridas": {
          "contenedor": "anim-slide-right",
          "elementos_internos": {
            "vela_1": "fp-anim-absorption"
          }
        }
      }
    },
    {
      "id": 7,
      "tipo": "footprint",
      "titulo": "Desequilibrios Apilados (Stacked Imbalance)",
      "subtitulo": "",
      "datos": {
        "vela_1": {
          "tipo": "alcista",
          "etiqueta": "Stacked Ask Imbalance",
          "niveles": [
            {
              "precio": "4415.75",
              "bid": 40,
              "ask": 380,
              "resaltado": "ask"
            },
            {
              "precio": "4415.50",
              "bid": 35,
              "ask": 290,
              "resaltado": "ask"
            },
            {
              "precio": "4415.25",
              "bid": 50,
              "ask": 320,
              "resaltado": "ask"
            },
            {
              "precio": "4415.00",
              "bid": 120,
              "ask": 110,
              "resaltado": "none"
            }
          ]
        },
        "vela_2": {
          "tipo": "alcista",
          "etiqueta": "Soporte Estructural",
          "niveles": [
            {
              "precio": "4416.50",
              "bid": 90,
              "ask": 150,
              "resaltado": "none"
            },
            {
              "precio": "4416.25",
              "bid": 110,
              "ask": 210,
              "resaltado": "none"
            },
            {
              "precio": "4416.00",
              "bid": 180,
              "ask": 240,
              "resaltado": "none"
            },
            {
              "precio": "4415.75",
              "bid": 290,
              "ask": 80,
              "resaltado": "none"
            }
          ]
        },
        "explicacion": "Tres imbalances de compra apilados de forma consecutiva (ratio > 3:1) en la Vela 1. Este bloque actúa ahora como soporte agresivo insuperable para el mercado."
      },
      "guion_teleprompter": "Cuando la diferencia diagonal entre compradores y vendedores agresivos supera un umbral determinado, típicamente una proporción de tres a uno, se genera un desequilibrio o Imbalance. Esto nos muestra una agresividad unilateral muy marcada. Sin embargo, un solo nivel de imbalance puede ser transitorio. Lo que realmente buscamos para confirmar la presencia de operadores profesionales es un Stacked Imbalance, o desequilibrio apilado. Esto ocurre cuando identificamos tres o más niveles de precio con...",
      "_meta": {
        "justificacion_visual": "Enseña el 'Stacked Imbalance', uno de los patrones de confirmación institucional de compra más potentes y lógicos del trading sistemático.",
        "animaciones_sugeridas": {
          "contenedor": "anim-fade-up",
          "elementos_internos": {
            "vela_1": "fp-anim-imbalance"
          }
        }
      }
    },
    {
      "id": 8,
      "tipo": "diagram-card",
      "titulo": "El Delta y el Delta Acumulado (CVD)",
      "subtitulo": "",
      "datos": {
        "svg": "Flujo de Cálculo: Bid Vol & Ask Vol (Footprint) -> Resta Directa (Ask - Bid) = Delta Unitario -> Sumatoria Acumulada Intra-día = CVD (Tendencia de Agresión Global)",
        "leyenda": [
          {
            "color": "#10B981",
            "label": "Compra Agresiva (Ask)"
          },
          {
            "color": "#EF4444",
            "label": "Venta Agresiva (Bid)"
          },
          {
            "color": "#3B82F6",
            "label": "Cumulative Volume Delta (CVD)"
          }
        ],
        "caption": "Arquitectura de datos del Flujo de Órdenes: Desde transacciones individuales hasta la construcción del Cumulative Volume Delta."
      },
      "guion_teleprompter": "Para complementar la lectura detallada del Footprint, necesitamos una herramienta que nos muestre el panorama general del flujo agresivo: el Delta y el Cumulative Volume Delta, o CVD. El Delta es un cálculo simple: restamos el volumen ejecutado en el Bid al volumen ejecutado en el Ask para una sola vela. Si el resultado es positivo, significa que hubo más agresión compradora; si es negativo, dominó la agresión vendedora. El CVD toma este Delta y lo va acumulando continuamente a lo largo de la se...",
      "_meta": {
        "justificacion_visual": "Representa el flujo matemático del cálculo del delta y su integración en el acumulado CVD, facilitando el procesamiento lógico del concepto.",
        "animaciones_sugeridas": {
          "contenedor": "anim-scale-in",
          "elementos_internos": {
            "svg": "diagram-anim-connection"
          }
        }
      }
    },
    {
      "id": 9,
      "tipo": "chart-card",
      "titulo": "Divergencias del CVD",
      "subtitulo": "",
      "datos": {
        "svg": "[Gráfico lineal superior: PRECIO marca nuevo máximo más alto] vs [Gráfico lineal inferior: CVD marca un máximo descendente claro en el mismo período de tiempo]",
        "titulo": "Divergencia Bajista de CVD (Límites de Liquidez)",
        "descripcion": "El precio rompe el máximo anterior con falsedad institucional debido a que el volumen de agresión de compra neta (CVD) es descendente. Refleja un sweep de liquidez sin compradores reales.",
        "metrics": [
          {
            "label": "Precio NQ",
            "value": "Nuevo Máximo",
            "accent": false
          },
          {
            "label": "CVD Sesión",
            "value": "Máximo Descendente",
            "accent": true
          },
          {
            "label": "Divergencia",
            "value": "Confirmada / Cortos",
            "accent": true
          }
        ]
      },
      "guion_teleprompter": "Una de las señales más rentables del análisis de flujo de órdenes es la divergencia de CVD. Esto ocurre cuando el precio y el indicador de volumen acumulado se mueven en direcciones opuestas. Por ejemplo, supongamos que el precio realiza un nuevo máximo de la sesión, lo que sugeriría una continuación alcista. Sin embargo, al mirar el CVD, observamos que este no logra superar su máximo anterior y hace un máximo más bajo. ¿Qué nos está diciendo esto? Que el nuevo máximo del precio no se ha logrado...",
      "_meta": {
        "justificacion_visual": "El gráfico esquematizado de divergencias precio-CVD ayuda a entender visualmente cómo el precio sube por inercia o manipulación, pero sin volumen de compra que lo soporte.",
        "animaciones_sugeridas": {
          "contenedor": "anim-slide-left",
          "elementos_internos": {
            "svg": "divergence-anim-mark"
          }
        }
      }
    },
    {
      "id": 10,
      "tipo": "volume_profile",
      "titulo": "Contexto con Volume Profile",
      "subtitulo": "",
      "datos": {
        "poc": "4420.00",
        "vah": "4435.00",
        "val": "4405.00",
        "niveles": [
          {
            "precio": "4440.00",
            "volumen": 15,
            "zona": "lvn"
          },
          {
            "precio": "4435.00",
            "volumen": 60,
            "zona": "vah"
          },
          {
            "precio": "4428.00",
            "volumen": 80,
            "zona": "va"
          },
          {
            "precio": "4420.00",
            "volumen": 100,
            "zona": "poc"
          },
          {
            "precio": "4412.00",
            "volumen": 75,
            "zona": "va"
          },
          {
            "precio": "4405.00",
            "volumen": 55,
            "zona": "val"
          },
          {
            "precio": "4400.00",
            "volumen": 20,
            "zona": "hvn"
          }
        ]
      },
      "guion_teleprompter": "Operar únicamente basándose en los números del Footprint sin tener en cuenta el contexto general es un billete directo al fracaso. El Footprint nos da el microscopio para ver qué ocurre justo ahora, pero el Volume Profile nos proporciona el mapa del territorio. El Volume Profile nos muestra la distribución del volumen acumulado a cada nivel de precio durante un período determinado. Aquí identificamos niveles vitales: el POC, que es el precio con mayor volumen y, por tanto, el precio de mayor ace...",
      "_meta": {
        "justificacion_visual": "Representa la anatomía de un Volume Profile completo con sus zonas estructurales, aportando el contexto macro necesario para filtrar señales del footprint.",
        "animaciones_sugeridas": {
          "contenedor": "anim-fade-up",
          "elementos_internos": {
            "niveles": "vp-anim-bar-build"
          }
        }
      }
    },
    {
      "id": 11,
      "tipo": "chart-card",
      "titulo": "Setup 1: Retroceso al POC con Imbalances Apilados",
      "subtitulo": "",
      "datos": {
        "svg": "Línea de tendencia alcista -> Retroceso estructurado tocando el soporte del POC -> Generación de un Stacked Imbalance comprador -> Reanudación alcista agresiva",
        "titulo": "Setup de Retroceso al POC",
        "descripcion": "El precio valida el nivel de alta aceptación de volumen (POC) y responde de inmediato con un desequilibrio de compradores activos en el footprint. Menor riesgo, alta probabilidad.",
        "metrics": [
          {
            "label": "Zona Entrada",
            "value": "Re-test POC",
            "accent": false
          },
          {
            "label": "Filtro Confirmación",
            "value": "Stacked Imbalance Compra",
            "accent": true
          },
          {
            "label": "Riesgo / Beneficio",
            "value": "1:3 Estimado",
            "accent": true
          }
        ]
      },
      "guion_teleprompter": "Vamos a estructurar nuestro primer setup operativo de alta precisión: la continuación de tendencia en el punto de control o POC. Primero, identificamos un mercado que esté claramente en tendencia alcista. En lugar de perseguir el precio, esperamos pacientemente a que se produzca un retroceso hacia el POC de la sesión actual o de la anterior. Una vez que el precio alcanza esta zona, no entramos a ciegas; encendemos el microscopio, que es nuestro Footprint. Lo que queremos ver es el rechazo de est...",
      "_meta": {
        "justificacion_visual": "Modela el primer setup uniendo los conceptos anteriores (Volume Profile y Stacked Imbalances) en una clara guía de ejecución operativa.",
        "animaciones_sugeridas": {
          "contenedor": "anim-scale-in",
          "elementos_internos": {
            "svg": "diagram-anim-arrow"
          }
        }
      }
    },
    {
      "id": 12,
      "tipo": "footprint",
      "titulo": "Setup 2: Falsa ruptura y absorción en el VAH",
      "subtitulo": "",
      "datos": {
        "vela_1": {
          "tipo": "alcista",
          "etiqueta": "Intento Ruptura VAH",
          "niveles": [
            {
              "precio": "4450.50",
              "bid": 1050,
              "ask": 150,
              "resaltado": "absorcion"
            },
            {
              "precio": "4450.25",
              "bid": 980,
              "ask": 220,
              "resaltado": "absorcion"
            },
            {
              "precio": "4450.00",
              "bid": 300,
              "ask": 450,
              "resaltado": "none"
            },
            {
              "precio": "4449.75",
              "bid": 150,
              "ask": 200,
              "resaltado": "none"
            }
          ]
        },
        "vela_2": {
          "tipo": "bajista",
          "etiqueta": "Reintroducción al Área",
          "niveles": [
            {
              "precio": "4449.75",
              "bid": 610,
              "ask": 80,
              "resaltado": "none"
            },
            {
              "precio": "4449.50",
              "bid": 450,
              "ask": 120,
              "resaltado": "none"
            },
            {
              "precio": "4449.25",
              "bid": 380,
              "ask": 95,
              "resaltado": "none"
            },
            {
              "precio": "4449.00",
              "bid": 210,
              "ask": 40,
              "resaltado": "none"
            }
          ]
        },
        "explicacion": "Vela 1 intenta romper el VAH (situado en 4450.00). Los compradores agresivos son absorbidos por vendedores pasivos limit (alto Bid). El precio retrocede inmediatamente."
      },
      "guion_teleprompter": "El segundo setup es una falsa ruptura de valor, un patrón clásico de manipulación del mercado que atrapa a muchos operadores minoristas. El precio sube e intenta romper el límite superior del área de valor, el VAH. Para el analista de gráficos tradicional, esto parece una ruptura inminente y entra en compra. Sin embargo, nosotros miramos el Footprint de esa vela de ruptura. Detectamos que en la parte superior de la vela hay un volumen de compra gigantesco, pero el precio se detiene en seco. Esto...",
      "_meta": {
        "justificacion_visual": "Muestra el mecanismo interno exacto de un failed breakout de valor estructural utilizando las velas footprint de absorción para confirmar la trampa.",
        "animaciones_sugeridas": {
          "contenedor": "anim-slide-left",
          "elementos_internos": {
            "vela_1": "fp-anim-absorption"
          }
        }
      }
    },
    {
      "id": 13,
      "tipo": "footprint",
      "titulo": "Single Prints: La huella de la iniciativa pura",
      "subtitulo": "",
      "datos": {
        "vela_1": {
          "tipo": "alcista",
          "etiqueta": "Ruptura (Single Prints)",
          "niveles": [
            {
              "precio": "4480.00",
              "bid": 150,
              "ask": 290,
              "resaltado": "none"
            },
            {
              "precio": "4479.75",
              "bid": 0,
              "ask": 350,
              "resaltado": "ask"
            },
            {
              "precio": "4479.50",
              "bid": 0,
              "ask": 410,
              "resaltado": "ask"
            },
            {
              "precio": "4479.25",
              "bid": 85,
              "ask": 180,
              "resaltado": "none"
            }
          ]
        },
        "vela_2": {
          "tipo": "alcista",
          "etiqueta": "Vela de Seguimiento",
          "niveles": [
            {
              "precio": "4480.75",
              "bid": 95,
              "ask": 140,
              "resaltado": "none"
            },
            {
              "precio": "4480.50",
              "bid": 120,
              "ask": 230,
              "resaltado": "none"
            },
            {
              "precio": "4480.25",
              "bid": 180,
              "ask": 310,
              "resaltado": "none"
            },
            {
              "precio": "4480.00",
              "bid": 110,
              "ask": 190,
              "resaltado": "none"
            }
          ]
        },
        "explicacion": "Los ceros (0) en el Bid con volúmenes masivos en el Ask representan impresiones únicas de compra rápida, dejando ineficiencias de mercado de alta probabilidad."
      },
      "guion_teleprompter": "Existe un patrón visual extremadamente valioso dentro del Footprint que muchos traders pasan por alto: los Single Prints o impresiones únicas. Estos ocurren cuando, a un nivel de precio específico, la columna de un lado muestra volumen cero, mientras que el otro lado muestra volumen negociado. Esto nos habla de una prisa extrema y de una falta total de negociación bilateral. Un grupo de Single Prints de compra nos indica que los compradores a mercado estaban tan decididos a entrar que Barrieron ...",
      "_meta": {
        "justificacion_visual": "El uso del footprint con valores cero (Single Prints) deja en evidencia cómo la agresión masiva unilateral barre precios sin cruzar volumen bilateral.",
        "animaciones_sugeridas": {
          "contenedor": "anim-fade-up",
          "elementos_internos": {
            "vela_1": "fp-anim-col-reveal"
          }
        }
      }
    },
    {
      "id": 14,
      "tipo": "analysis-card",
      "titulo": "La gestión del riesgo y stops estructurales",
      "subtitulo": "",
      "datos": {
        "titulo": "Gestión Estructural del Riesgo en Order Flow",
        "points": [
          "Stop Loss situado exactamente 1 tick por debajo de la zona del Stacked Imbalance.",
          "Si la subasta consume la zona defensiva del imbalance, la tesis alcista es inválida.",
          "Salida inmediata ante una rotación de flujo adversa (sin esperar el stop duro).",
          "Ratios Riesgo-Beneficio medidos dinámicamente según la liquidez opuesta del DOM."
        ],
        "quote": "No pongas tu stop donde tu psicología se sienta cómoda; ponlo donde el mercado te demuestre de forma cuantificable que estás equivocado."
      },
      "guion_teleprompter": "Una de las mayores ventajas de operar con Order Flow es la precisión matemática y estructural que nos da para gestionar nuestro riesgo. Olvídense de los stop loss arbitrarios basados en un número fijo de pips o puntos que no tienen sentido para el mercado. Con el Footprint, colocamos nuestros stops basándonos en zonas de invalidación reales de la subasta. Por ejemplo, si entramos largos basándonos en un Stacked Imbalance de compra, nuestra premisa operativa es que ese desequilibrio representa un...",
      "_meta": {
        "justificacion_visual": "Destaca la importancia de una gestión de riesgo basada en la microestructura (invalidación de desequilibrios) en lugar de usar números de pips estáticos.",
        "animaciones_sugeridas": {
          "contenedor": "anim-scale-in",
          "elementos_internos": {
            "quote": "emphasis-sweep"
          }
        }
      }
    },
    {
      "id": 15,
      "tipo": "key-points-card",
      "titulo": "Errores comunes de interpretación",
      "subtitulo": "",
      "datos": {
        "kicker": "PREVENCIÓN DE ERRORES",
        "izquierda": {
          "etiqueta": "ERRORES DE LECTURA",
          "titulo": "Trampas de Flujo Comunes",
          "items": [
            "Creer que Delta siempre positivo es igual a alcista continuo.",
            "Operar desequilibrios en el vacío sin niveles del Profile.",
            "Ignorar las variaciones de volumen según la sesión.",
            "Confundir absorción institucional con debilidad."
          ]
        },
        "derecha": {
          "etiqueta": "CORRECCIÓN TÉCNICA",
          "titulo": "Soluciones de Lectura Profesional",
          "items": [
            "Monitorear Delta Clímax y agotamiento en extremos.",
            "Operar imbalances únicamente en POC, VAH o VAL.",
            "Ajustar parámetros según volatilidad y volumen de sesión.",
            "Validar la absorción con una vela de confirmación siguiente."
          ]
        },
        "nota": "El flujo de órdenes no es una señal de entrada aislada, es la lupa de confirmación de tu mapa estructural."
      },
      "guion_teleprompter": "Como en cualquier disciplina avanzada de trading, es fácil caer en errores de interpretación cuando se empieza con el Order Flow. Uno de los mayores malentendidos es creer que un Delta sumamente positivo siempre es alcista. Hacia el final de una tendencia madura, un Delta extremadamente alto y positivo suele ser en realidad un clímax de compras de agotamiento, donde los últimos compradores desesperados están entrando justo al nivel donde los operadores profesionales están distribuyendo activamen...",
      "_meta": {
        "justificacion_visual": "El formato comparativo de checklist ayuda al estudiante a memorizar lo que NO debe hacer y cómo rectificar sus lecturas en caliente.",
        "animaciones_sugeridas": {
          "contenedor": "anim-slide-right stagger-2",
          "elementos_internos": {
            "nota": "emphasis-pulse"
          }
        }
      }
    },
    {
      "id": 16,
      "tipo": "proceso",
      "titulo": "La rutina del analista de Order Flow",
      "subtitulo": "",
      "datos": {
        "pasos": [
          {
            "numero": "01",
            "titulo": "Trazar el Mapa Estructural",
            "descripcion": "Delimitar POC, VAH y VAL del Volume Profile diario antes de la apertura del mercado."
          },
          {
            "numero": "02",
            "titulo": "Monitorear el Sesgo (CVD)",
            "descripcion": "Verificar la dirección y fuerza del CVD para identificar tendencias en la agresión de órdenes."
          },
          {
            "numero": "03",
            "titulo": "Filtrar en Zonas Clave",
            "descripcion": "Esperar a que el precio testee los niveles de volumen trazados antes de mirar el footprint."
          },
          {
            "numero": "04",
            "titulo": "Confirmar y Ejecutar",
            "descripcion": "Ejecutar cuando aparezcan Stacked Imbalances o absorción, fijando el stop de forma estructural."
          }
        ]
      },
      "guion_teleprompter": "Para operar con Order Flow con éxito continuo, es fundamental establecer una rutina de trabajo clara y estructurada. Antes de que empiece la sesión operativa o de que comiencen a cotizar los mercados de mayor liquidez, el primer paso consiste en trazar el Volume Profile. Marcamos el POC de la sesión anterior, el VAH, el VAL y los niveles de volumen históricos relevantes. Estos representan nuestras zonas de interés operativo. Una vez abierta la sesión, observamos la dinámica del CVD para entender...",
      "_meta": {
        "justificacion_visual": "Muestra un proceso cronológico lógico y estructurado para que el alumno aplique la estrategia paso a paso en su sesión diaria.",
        "animaciones_sugeridas": {
          "contenedor": "anim-fade-up",
          "elementos_internos": {
            "pasos": "stagger-4"
          }
        }
      }
    },
    {
      "id": 17,
      "tipo": "analysis-card",
      "titulo": "Síntesis del Aprendizaje",
      "subtitulo": "",
      "datos": {
        "titulo": "La Triple Confluencia del Flujo de Órdenes",
        "points": [
          "Volume Profile: Define la ubicación y la estructura donde operar.",
          "CVD: Evalúa la fuerza de agresión global y revela manipulaciones con divergencias.",
          "Footprint: Te provee el momento exacto y la zona de menor riesgo para la entrada."
        ],
        "quote": "Cuando dejas de mirar simples líneas de precios y empiezas a analizar transacciones ejecutadas, tu trading pasa de la adivinación a la estadística pura."
      },
      "guion_teleprompter": "Dominar el Order Flow y los gráficos Footprint no es algo que suceda de la noche a la mañana, pero es el camino definitivo si desean entender la verdadera realidad detrás del movimiento del precio. Al integrar el Volume Profile como su mapa, el Footprint como su microscopio de ejecución y el CVD como su brújula de confirmación de tendencia, estarán construyendo un sistema de trading basado en la oferta y la demanda real de los participantes que mueven el mercado. Dejarán de perseguir patrones de...",
      "_meta": {
        "justificacion_visual": "Sintetiza la sinergia de los tres pilares (Profile, CVD y Footprint) para que el trader asimile la combinación del sistema.",
        "animaciones_sugeridas": {
          "contenedor": "anim-scale-in",
          "elementos_internos": {
            "quote": "emphasis-glow"
          }
        }
      }
    },
    {
      "id": 18,
      "tipo": "cierre",
      "titulo": "Cierre y Plan de Acción",
      "subtitulo": "",
      "datos": {
        "puntos": [
          {
            "numero": "01",
            "titulo": "Entrena tu memoria visual",
            "detalle": "Revisa al menos 10 setups diarios de absorción o desequilibrios apilados al cierre de la sesión."
          },
          {
            "numero": "02",
            "titulo": "Mapea antes de operar",
            "detalle": "Nunca abras el footprint si no tienes perfectamente claras tus zonas del Volume Profile."
          },
          {
            "numero": "03",
            "titulo": "Gestiona con lógica estructural",
            "detalle": "Abandona los stop loss fijos y utilízalos sólo para protegerte detrás de desequilibrios reales."
          }
        ],
        "llamada": "Comienza tu práctica hoy: el flujo de órdenes real no deja rastro que no puedas descifrar."
      },
      "guion_teleprompter": "Dominar el Order Flow y los gráficos Footprint no es algo que suceda de la noche a la mañana, pero es el camino definitivo si desean entender la verdadera realidad detrás del movimiento del precio. Al integrar el Volume Profile como su mapa, el Footprint como su microscopio de ejecución y el CVD como su brújula de confirmación de tendencia, estarán construyendo un sistema de trading basado en la oferta y la demanda real de los participantes que mueven el mercado. Dejarán de perseguir patrones de...",
      "_meta": {
        "justificacion_visual": "Cierra el episodio de forma asertiva con una llamada a la acción enfocada en la práctica activa y el desarrollo de habilidades.",
        "animaciones_sugeridas": {
          "contenedor": "anim-fade-up",
          "elementos_internos": {
            "puntos": "stagger-3"
          }
        }
      }
    }
  ]
};
