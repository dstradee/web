---
fecha: 2026-09-02
hora: "15:17"
sesion: NY
tipo: backtest
activo: NQ
setup: "VWAP Absorción VAH"
bias_dia: NEUTRAL
resultado_r: "-1.0R"
resultado_tipo: LOSS
autor: "DSTRADE"
contratos: 1
puntos_sl: 15
riesgo_usd: 75
resultado_r_num: -1.0
pnl_usd: -30
tags: [backtest, "vwap", "absorcion"]
cuenta: "General"
imagenes:
  - "/99_ASSETS/backtest/2026-09-02_1517_01.webp"
  - "/99_ASSETS/backtest/2026-09-02_1517_02.webp"
  - "/99_ASSETS/backtest/2026-09-02_1517_03.webp"
---

# VWAP Absorción VAH: 2026-09-02 — LOSS

![Trade 1](/99_ASSETS/backtest/2026-09-02_1517_01.webp)
![Trade 2](/99_ASSETS/backtest/2026-09-02_1517_02.webp)
![Trade 3](/99_ASSETS/backtest/2026-09-02_1517_03.webp)

## Resumen
- **Fecha:** 2026-09-02
- **Hora:** 15:17
- **Sesión:** NY
- **Activo:** NQ
- **Setup:** [[01_WIKI/Setups/Setup_VWAP_Reject_Reclaim|VWAP Reject/Reclaim]] + [[01_WIKI/Setups/Setup_VAH_VAL_Reject_Absorption|VAH/VAL Reject + Absorption]]
- **Bias del día:** NEUTRAL (VAH semana/composite + POC semana anterior)
- **SL:** 15 pts ($75)
- **Resultado:** -1.0R ($-30)
- **Contratos:** 1

## Análisis (CZC)

**Contexto:** Perfil composite semana + VAH semana + POC semana anterior | Bias NEUTRAL | Zona rechazo VAH/POC

**Zona:** Entrada 2ª desviación VWAP (absorción compradores) | Zona VAH semana + VAH composite + POC semana anterior | Reacción en valor alto con absorción

**Confirmación:** Absorción compradores en 2ª desviación VWAP | VAH semana + composite + POC semana anterior | Rechazo confirmado → Short

## Ejecución
| Parámetro | Valor |
|-----------|-------|
| **Entrada** | Short absorción 2ª desviación VWAP |
| **Stop Loss** | Encima VAH semana/composite (15 pts) |
| **Target 1 (R1)** | 1ª desviación VWAP |
| **Target 2 (R2)** | 1:2 |
| **Target 3 (R3)** | 1:3 (runner SL en 1:2) |
| **R:R Mínimo** | 1:2 |

**Gestión:** Parcial en R1 (1ª desviación VWAP): +$30 (1 contrato) | Resto cerrado en BE por impulso alcista repentino | Resultado: BE (0R) — +$30 neto por parcial

## Nota del Trade

## Datos Objetivos
- **R Real:** -1.0R | **PnL Neto:** $-30 | **Win/Loss/BE:** LOSS | **Contratos:** 1 | **SL pts:** 15 | **Riesgo $:** $75

## Capturas
![Captura 1](/99_ASSETS/backtest/2026-09-02_1517_01.webp)
![Captura 2](/99_ASSETS/backtest/2026-09-02_1517_02.webp)
![Captura 3](/99_ASSETS/backtest/2026-09-02_1517_03.webp)