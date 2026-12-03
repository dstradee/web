---
fecha: 2026-11-25
activo: NQ
tipo: resumen
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "DSTRADE"
---

# Resumen Backtest — Métricas Globales

> **Actualización automática:** 2026-11-30

---

## Backtesting por Cuentas (Evaluaciones 50k Flex)

> **Reglas 50k Flex:** Balance inicial $50,000 | Target +$3,000 | DLL -$1,200 | MLL $2,000 EOD con bloqueo en $52,000 al llegar a $52,000 | Consistencia 50%

| Cuenta | Balance Actual | Suelo Drawdown EOD | Distancia al Target (+$3,000) | Consistencia % | Estado |
|--------|----------------|--------------------|-------------------------------|----------------|--------|
| **Cuenta 1** | $50,000.00 | $48,800.00 | $3,000.00 | 0% | Activa |
| **Cuenta 2** | $50,000.00 | $48,800.00 | $3,000.00 | 0% | Activa |
| **Cuenta 3** | $50,000.00 | $48,800.00 | $3,000.00 | 0% | Activa |
| **Cuenta 4** | $50,000.00 | $48,800.00 | $3,000.00 | 0% | Activa |
| **Cuenta 5** | $50,000.00 | $48,800.00 | $3,000.00 | 0% | Activa |

> **Reglas de bloqueo:** Al llegar a $52,000 → MLL fijo en $50,000 (breakeven lock). DLL diario -$1,200 = suspensión inmediata. Consistencia 50%: ningún día >50% del beneficio total.

---

## Métricas Globales (Histórico General + Cuentas)

| Métrica | Valor |
|---------|-------|
| **Total Trades** | 7 |
| **Winrate** | 43% |
| **Break Even** | 14% |
| **R Acumulado** | +5.71R |
| **PnL Total** | $+428.50 |
| **Profit Factor** | 4.28 |
| **R:R Medio** | 0.82 |

---

## Desglose Mensual

| Mes | Trades | Winrate | R Mes | PnL ($) |
|-----|--------|---------|-------|---------|
| 2026-09 | 7 | 43% | +5.71R | $+428.50 |

---

## Registro Maestro (con Cuenta)

| Fecha | Cuenta | Activo | Setup | Puntos SL | R | PnL ($) |
|-------|--------|--------|-------|-----------|---|---------|
| [[04_JOURNAL_BACKTEST/2026-09/2026-09-02_VWAP_Absorcion_Composite_BE.md|2026-09-02]] | General | NQ | VWAP Absorción Composite | 15 | +0.0R | $+0 |
| [[04_JOURNAL_BACKTEST/2026-09/2026-09-02_VWAP_Absorcion_VAH_BE.md|2026-09-02]] | General | NQ | VWAP Absorción VAH | 15 | +0.0R | $+0 |
| [[04_JOURNAL_BACKTEST/2026-09/2026-09-02_T3_NY_VWAP-Absorcion_VAH_LOSS.md|2026-09-02]] | General | NQ | VWAP Absorción VAH | 15 | -1.0R | $-30 |
| [[04_JOURNAL_BACKTEST/2026-09/2026-09-04_T1_NY_Absorcion-PWH-VAH_WIN.md|2026-09-04]] | General | MES | Absorción PWH/VAH + Rotura ON VAL | 3.75 | +3.41R | $+320.00 |
| [[04_JOURNAL_BACKTEST/2026-09/2026-09-04_T2_NY_Absorcion-PDL-VAL_Divergencia_LOSS.md|2026-09-04]] | General | MES | Absorción PDL/VAL + Divergencia CVD | 5.00 | -1.00R | $-150.00 |
| [[04_JOURNAL_BACKTEST/2026-09/2026-09-04_T3_NY_Rotura-Acumulacion_LOSS.md|2026-09-04]] | General | MNQ | Rotura Acumulación + CVD | 18.5 | -0.81R | $-60.00 |
| [[04_JOURNAL_BACKTEST/2026-09/2026-09-09_T1_NY_Diver-VWAP-Stacked_WIN.md|2026-09-09]] | General | MNQ | Divergencia Intermercado + VWAP + Stacked | 12.50 | +5.11R | $+383.50 |

---

## Histórico General (Legado)

> **Trades anteriores al sistema de cuentas (etiquetados como `cuenta: "General"`)**

| Fecha | Activo | Setup | Puntos SL | R | PnL ($) |
|-------|--------|-------|-----------|---|---------|
| 2026-09-02 | NQ | VWAP Absorción Composite | 15 | +0.0R | $+0 |
| 2026-09-02 | NQ | VWAP Absorción VAH | 15 | +0.0R | $+0 |
| 2026-09-02 | NQ | VWAP Absorción VAH | 15 | -1.0R | $-30 |
| 2026-09-04 | MES | Absorción PWH/VAH + Rotura ON VAL | 3.75 | +3.41R | $+320.00 |
| 2026-09-04 | MES | Absorción PDL/VAL + Divergencia CVD | 5.00 | -1.00R | $-150.00 |
| 2026-09-04 | MNQ | Rotura Acumulación + CVD | 18.5 | -0.81R | $-60.00 |
| 2026-09-09 | MNQ | Divergencia Intermercado + VWAP + Stacked | 12.50 | +5.11R | $+383.50 |

---

> **Nota:** Este resumen se actualiza automáticamente tras cada nuevo trade registrado en `04_JOURNAL_BACKTEST/`. Al añadir un trade con `cuenta: "Cuenta X"`, se recalcula el estado de esa evaluación 50k Flex.