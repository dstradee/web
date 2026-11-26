---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["dom", "time-sales", "speed-of-tape", "order-book", "order-flow"]
---

# DOM, Time & Sales, Speed of Tape — Libro de Órdenes y Ejecuciones

## DOM (Depth of Market)
![DOM Visual](/99_ASSETS/curso/img_p0070_0098.png)

**El DOM** muestra las órdenes límite en el libro (Bid/Ask) y cómo se consumen en tiempo real.

### Qué Aporta
- ✅ Ver **contratos ejecutándose en tiempo real** → Volatilidad y volumen real
- ✅ Ver **precios clave** donde hay mucha liquidez → Zonas que instituciones quieren defender
- ❌ Adrianus: "No lo entiendo muy bien... creo que él ni siquiera lo usa mucho"

### Configuración DOM Pro (Bookmap)
![DOM Config](/99_ASSETS/curso/img_p0031_0042.png)
- Visible columns: Configurar según preferencia
- Ventana derecha, minimizable

---

## Time & Sales (T&S)
![Time & Sales](/99_ASSETS/curso/img_p0071_0100.png)

**Muestra órdenes ejecutadas** por: **Tiempo + Precio + Tamaño**

### Qué Aporta
- ✅ Ver **exactamente a qué precio** se ejecutó cada orden
- ✅ Forma de ver **Big Trades** con precisión de precio
- ❌ Adrianus: **No lo utiliza**

---

## Speed of Tape
![Speed of Tape](/99_ASSETS/curso/img_p0071_0099.png)

**Velocidad de la cinta** — Qué tan rápido se ejecutan las órdenes.

### Qué Aporta
- ✅ Medir **velocidad de flujo** (rápido = alta urgencia/volatilidad)
- ❌ Adrianus: **No lo utiliza**

---

## Resumen: Qué Usa Adrianus vs Qué No

| Herramienta | Usa Adrianus | Comentario |
|---|---|---|
| **Bookmap (Heatmap)** | ✅ **Principal** | Volumen ejecutado, absorción, spoofing |
| **Footprint Charts** | ✅ **Principal** | Esfuerzo vs resultado, Delta, Volumen |
| **CVD** | ✅ **Principal** | Divergencias, absorción acumulada |
| **Perfil Volumen** | ✅ **Principal** | VAH/VAL/POC, HVN/LVN, perfiles D/P/b/B |
| **Big Trades** | ✅ **Secundario** | Zona de reacción en niveles clave |
| **VWAP (RTH/ETH/Semanal)** | ✅ **Principal** | Referencia institucional |
| **Perfil Delta** | ✅ **Contextual** | Absorción por nivel en sesión |
| **DOM** | ❌ **No** | "No lo entiendo bien, no lo usa mucho" |
| **Time & Sales** | ❌ **No** | "Vuelve a lo mismo, no lo usa" |
| **Speed of Tape** | ❌ **No** | "Adrián no utiliza esto" |

> **Filosofía Adrianus**: **Menos herramientas, mejor dominio**. Enfocarse en lo que **realmente mueve el precio**: Agresión real (Big Trades, CVD, Footprint) + Contexto (Perfil Volumen, VWAP).

---

## Enlaces Relacionados
- [[01_WIKI/Order_Flow/Herramientas/Bookmap|Bookmap]] — Herramienta principal
- [[01_WIKI/Order_Flow/Herramientas/Footprint_Charts|Footprint Charts]] — Herramienta principal
- [[01_WIKI/Order_Flow/Perfiles_Metricas/CVD_Divergencias_Absorciones|CVD]] — Divergencias
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Big_Trades|Big Trades]] — Órdenes grandes
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Confirmación real