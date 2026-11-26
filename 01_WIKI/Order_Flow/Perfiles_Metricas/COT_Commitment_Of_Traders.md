---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["cot", "commitment-of-traders", "macro", "institucional", "contexto"]
---

# COT (Commitment of Traders) — Posicionamiento Institucional

## ¿Qué es?
**Commitment of Traders** — Informe que publica la **CFTC** los viernes con datos del martes previo. Muestra el **posicionamiento en tiempo real del dinero institucional** (hedge funds, grandes participantes).

> **Enfoque**: Contexto de medio/largo plazo. Herramienta muy buena en extremos (subidas/bajadas fuertes) para saber qué hacen las grandes instituciones.

---

## Estructura del Informe COT

### Participantes Clave
| Categoría | Quiénes Son | Relevancia |
|---|---|---|
| **NON-COMERCIAL** | Fondos de inversión, hedge funds, "grandes manos" | **Mueven el mercado** |
| **COMERCIAL** | Grandes instituciones, market makers, hedgers | **Mueven el mercado** |
| **Non-reportable** | Retail (gente como tú y yo) | Baja relevancia |

![Estructura COT](/99_ASSETS/curso/img_p0103_0144.png)

### Cómo Leer
1. Entrar en página CFTC → Buscar CME → **E-mini S&P 500** (el "padre de todos")
2. Ver formato corto (no consolidated)
3. Analizar **Long vs Short** de NON-COMERCIAL y COMERCIAL
4. Ver **cambios semanales** (aumentos/disminuciones)

![Ejemplo COT NQ](/99_ASSETS/curso/img_p0104_0146.png)

---

## Análisis Práctico

### Net Position
- **Net Long** = Long - Short > 0
- **Net Short** = Long - Short < 0

> **Ejemplo**: En máximos históricos, si hedge funds están **net-short**, es señal de divergencia (posible techo).

### Cambios Semanales
- Aumento de longs + aumento de shorts = **posicionamiento neutro/construcción**
- Reducción de posiciones = **deshacer posiciones**, posible cambio de tendencia

---

## Uso en Order Flow
- **Contexto macro**: Alinear bias diario con posicionamiento institucional
- **Extremos**: En subidas/bajadas fuertes, COT confirma si "smart money" está con o contra la tendencia
- **Divergencias**: Precio hace máximos, COT muestra net-short creciente → **cuidado con longs**

> **Regla**: COT es **herramienta de contexto**, no de timing. Combinar con [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles de Volumen]] y [[01_WIKI/Order_Flow/Perfiles_Metricas/VWAP|VWAP]].

---

## Enlaces Relacionados
- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Determinar_Bias_Diario|Cómo Determinar Bias Diario]] — Contexto macro
- [[01_WIKI/Macroeconomia/00_Indice_Macro|00_Indice_Macro]] — Análisis fundamental
- [[01_WIKI/Setups/Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Contexto en CZC

## Fuentes Oficiales
- **CME Group**: https://www.cmegroup.com/trading/price-limits.html
- **CFTC COT Reports**: https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm