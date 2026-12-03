---
fecha: 2026-09-02
activo: NQ
tipo: backtest
sesión: NY
setup: "VWAP Absorción VAH"
bias_dia: NEUTRAL
resultado_r: "0R (BE)"
resultado_tipo: "BE"
autor: "DSTRADE"
tags: ["backtest", "vwap", "absorcion", "vah", "break-even"]
cuenta: "General"
imagen: "/99_ASSETS/backtest/20261125_115053_24f7b8be.webp"
imagen_footprint: "/99_ASSETS/backtest/20261125_115100_563750a5.webp"
contratos: 1
puntos_sl: 15
riesgo_usd: 75
resultado_r_num: 0
pnl_usd: 30
---

# Backtest: 2026-09-02 — VWAP Absorción VAH — BE

![Trade 1](/99_ASSETS/backtest/20261125_115053_24f7b8be.webp)
![Footprint Trade 1](/99_ASSETS/backtest/20261125_115100_563750a5.webp)

## Resumen
- **Fecha:** 2026-09-02 | **Sesión:** NY | **Activo:** NQ | **Contratos:** 1
- **Setup:** [[01_WIKI/Setups/Setup_VWAP_Reject_Reclaim|VWAP Reject/Reclaim]] + [[01_WIKI/Setups/Setup_VAH_VAL_Reject_Absorption|VAH/VAL Reject + Absorption]]
- **Bias:** NEUTRAL (VAH semana/composite + POC semana anterior)
- **SL:** 15 pts ($75) | **R:** 0R (BE) | **PnL:** +$30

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

## Datos Objetivos
- **R Real:** 0R (BE) | **PnL Neto:** +$30 | **Win/Loss/BE:** BE | **Contratos:** 1 | **SL pts:** 15 | **Riesgo $:** $75