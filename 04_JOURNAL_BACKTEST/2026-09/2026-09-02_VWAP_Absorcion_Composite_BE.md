---
fecha: 2026-09-02
activo: NQ
tipo: backtest
sesión: NY
setup: "VWAP Absorción Composite"
bias_dia: NEUTRAL
resultado_r: "0R (BE)"
resultado_tipo: "BE"
autor: "DSTRADE"
tags: ["backtest", "vwap", "absorcion", "composite", "break-even"]
cuenta: "General"
imagen: "/99_ASSETS/backtest/20261125_115115_c8125d03.webp"
imagen_footprint: "/99_ASSETS/backtest/20261125_115123_a5a8ab31.webp"
contratos: 1
puntos_sl: 15
riesgo_usd: 75
resultado_r_num: 0
pnl_usd: 0
---

# Backtest: 2026-09-02 — VWAP Absorción Composite — BE

![Trade 2](/99_ASSETS/backtest/20261125_115115_c8125d03.webp)
![Footprint Trade 2](/99_ASSETS/backtest/20261125_115123_a5a8ab31.webp)

## Resumen
- **Fecha:** 2026-09-02 | **Sesión:** NY | **Activo:** NQ | **Contratos:** 1
- **Setup:** [[01_WIKI/Setups/Setup_VWAP_Reject_Reclaim|VWAP Reject/Reclaim]] + [[01_WIKI/Setups/Setup_VAH_VAL_Reject_Absorption|VAH/VAL Reject + Absorption]] (composite)
- **Bias:** NEUTRAL (VAH composite + POC semana anterior)
- **SL:** 15 pts ($75) | **R:** 0R (BE) | **PnL:** $0

## Análisis (CZC)

**Contexto:** Composite + VAH composite + POC semana anterior | Bias NEUTRAL | Zona rechazo VAH composite

**Zona:** Entrada 2ª desviación VWAP (misma zona Trade 1) + **absorción composite** | VAH composite + POC semana anterior | Misma zona Trade 1 + confirmación extra

**Confirmación:** Absorción 1: compradores absorbidos en 2ª desviación VWAP | Absorción 2 (extra): absorción composite perfil composite — filtro extra calidad | Doble absorción → Short reforzado

## Ejecución
| Parámetro | Valor |
|-----------|-------|
| **Entrada** | Short absorción 2ª desviación VWAP + absorción composite |
| **Stop Loss** | Encima VAH composite / POC semana (15 pts) |
| **Target 1 (R1)** | 1ª desviación VWAP |
| **Target 2 (R2)** | 1:2 |
| **Target 3 (R3)** | 1:3 (runner SL en 1:2) |
| **R:R Mínimo** | 1:2 |

**Gestión:** Parcial en R1 (1ª desviación VWAP): Big Trade comprador detectado → parcial | Resto cerrado en BE por impulso alcista repentino | Resultado: BE (0R)

## Datos Objetivos
- **R Real:** 0R (BE) | **PnL Neto:** $0 | **Win/Loss/BE:** BE | **Contratos:** 1 | **SL pts:** 15 | **Riesgo $:** $75