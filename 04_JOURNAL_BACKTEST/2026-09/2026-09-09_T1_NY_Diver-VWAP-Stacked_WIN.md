---
fecha: 2026-09-09
hora: "10:05"
sesion: NY
tipo: Backtest
activo: MNQ
contratos: 3
puntos_sl: 12.50
riesgo_usd: 75.00
resultado_r_num: 5.11
pnl_usd: 383.50
setup: "Divergencia intermercado (ES vs NQ) + Rechazo VWAP Semanal/Diario + Retest Stacked Imbalance (con piramidación)"
bias_dia: BEARISH
resultado: "+5.11R"
tags: ["divergencia", "intermercado", "MNQ", "VWAP", "Stacked_Imbalance", "piramide", "short"]
cuenta: "General"
---

# Backtest: Divergencia intermercado ES vs NQ + VWAP + Stacked Imbalance → Short MNQ +5.11R

> **Short MNQ en divergencia intermercado (ES bajista/NQ alcista), rechazo VWAP semanal/diario y retest Stacked Imbalance con piramidación exitosa.**

## Contexto y Zona
- **Activo habitual:** ES, hoy operado **MNQ**
- **ES:** Bias diario bajista dentro de balance semanal, rebotando desde LVN intradía, acumulando con fuerte absorción hasta 10:00 NY (posible noticia)
- **ES:** Presión hacia mínimos del mes con muchos Big Trades compradores absorbidos (CVD en máximos sin desplazamiento)
- **MNQ:** Muy alcista sobre su VWAP semanal, ofreciendo mucho más recorrido bajista que el ES
- A partir de 10:00: **ES rompió a la baja con fuerza** y caída en picado del CVD
- **Cambio rápido a MNQ:** Precio venía de rechazar VWAP semanal y VWAP diario, generando **Stacked Imbalance vendedor**

## Ejecución y Gestión

### Entrada Inicial (10:05)
- **3 contratos MNQ @ 29,499.50**
- **SL:** 12.50 pts (50 ticks) → **Riesgo: $75.00**

| Acción | Contratos | Precio | Ticks | $ | R |
|--------|-----------|--------|-------|----|----|
| Parcial 1 (10:06) | 1 | 29,470.00 | +118 | +59.00 | +2.36R |
| Parcial 2 (10:06-10:11) | 1 | 29,462.00 | +150 | +75.00 | +3.00R |
| Runner (10:11) | 1 | 29,398.50 | +404 | +202.00 | +8.08R |

### Piramidación (10:10)
- **2 contratos MNQ @ 29,444.25** (tras retest Stacked Imbalance con piramidación)
- **SL:** 17.75 pts (71 ticks) → 29,462.00 (cubierto por parcial anterior)

| Acción | Contratos | Precio | Ticks | $ | R |
|--------|-----------|--------|-------|----|----|
| Parcial piramidación (10:10/11) | 1 | 29,432.25 | +48 | +24.00 | — |
| Cierre final (10:17:58) | 1 | 29,432.50 | +47 | +23.50 | — (trailing bajo 1.ª desv. VWAP) |

## Resultado Consolidado
| Métrica | Valor |
|---------|-------|
| **Dirección** | Short |
| **Contratos** | 5 total (3 iniciales + 2 piramidación) |
| **Entrada** | 10:05 |
| **Salida final (10:17:58)** | 29,432.50 |
| **Resultado** | **+5.11R** |
| **PnL neto** | **+$383.50** |
| **Riesgo inicial** | $75.00 (12.50 pts × 3 contratos × $5 tick size) |
| **Win/Loss** | **WIN** |

## Autocrítica
- **Éxito:** Detección oportuna de divergencia intermercado ES vs NQ
- **Éxito:** Cambio rápido de ES a MNQ tras ruptura bajista
- **Éxito:** Piramidación bien gestionada con SL ajustado a casi BE
- **Éxito:** Cierre bajo 1.ª desviación VWAP tras rebote en POC overnight
- **Punto clave:** Gestión de runner y parciales permitió capturar +8.08R

## Capturas
![Contexto y Niveles](/99_ASSETS/backtest/20261126_185029_0bd6d50b.webp)
![Ejecución y Footprint](/99_ASSETS/backtest/20261126_185029_0bd6d50b.webp)

## Observaciones
- En real, el tamaño de 5 contratos en MNQ sería agresivo; en backtest sirve para practicar la gestión
- La pirámide bajo 1.ª desviación VWAP protegió la mayor parte del gain
- El rebote en POC overnight fue el gatillo final para cerrar a casi BE el último contrato