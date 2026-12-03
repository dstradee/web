---
fecha: 2026-09-04
hora: "11:00"
sesion: NY
tipo: Backtest
activo: MNQ
contratos: 2
puntos_sl: 18.5
riesgo_usd: 74.00
resultado_r_num: -0.81
pnl_usd: -60.00
setup: "Rotura de acumulación + Divergencia/Agresión en CVD + Confluencia 1ª Desviación VWAP en ES"
bias_dia: NEUTRAL-BAJISTA
resultado: "LOSS"
tags: ["sobreoperativa", "acumulacion", "MNQ", "divergencia_cvd", "vwap"]
cuenta: "General"
---

# Backtest: Rotura de Acumulación en MNQ (T3) — -0.81R (LOSS)

> **Short MNQ (2 contratos) en zona de acumulación de las 11:00 con divergencia en CVD y confluencia 1ª desviación VWAP en ES. SL de 18.5 pts. PnL: -$60.00. Neto del día: +$109.00.**

## Contexto y Zona
- Tercer trade del día (fuera del plan de riesgo habitual de 1-2 trades máximos en real)
- Franja horaria de las **11:00** (acumulación / chop típico)
- Nasdaq con lateralidad; CVD cayendo con fuerza mientras el precio subía
- ES tocando la 1ª desviación del VWAP esperando respeto

## Ejecución y Gestión
- **Dirección**: Short (Corto)
- **Activo**: MNQ (2 contratos)
- **Entrada**: Zona de acumulación / rechazo VWAP
- **Stop Loss**: 18.5 puntos (**Riesgo: $74.00**)
- **Resultado**: Stop Loss alcanzado (**-$60.00 / -0.81R**)
- **Neto acumulado del día (T1 + T2 + T3)**: **+$109.00**

## Autocrítica
- Sobreoperativa por práctica (en real no se opera tras acumulación tan grande ni se hacen 3 trades sin setup limpio)
- Operar Nasdaq sin dominarlo al mismo nivel que MES
- Falta de continuidad en el movimiento bajista tras romper temporalmente el Stacked Imbalance

## Capturas
![Ejecución MNQ T3](/99_ASSETS/backtest/20261126_010134_5732b43a.webp)
