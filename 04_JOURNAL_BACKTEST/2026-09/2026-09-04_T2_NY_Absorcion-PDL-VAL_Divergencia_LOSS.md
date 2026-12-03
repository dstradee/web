---
fecha: 2026-09-04
hora: "10:16"
sesion: NY
tipo: Backtest
activo: MES
contratos: 6
puntos_sl: 5.00
riesgo_usd: 150.00
resultado_r_num: -1.00
pnl_usd: -150.00
setup: "Absorción en PDL / VAL previo + Divergencia CVD + Rotura de acumulación (Contratendencia / Retroceso)"
bias_dia: NEUTRAL-BAJISTA
resultado: "-1.00R"
tags: ["absorcion", "PDL", "VAL", "divergencia_cvd", "contratendencia", "retroceso", "big_trade"]
cuenta: "General"
---

# Backtest: Absorción en PDL/VAL + Divergencia CVD → Long MES -1.00R

> **Long MES en retroceso a PDL/VAL del día anterior con absorción y divergencia CVD. Rotura de acumulación con Big Trades compradores. Stoppeado en 2 min. Neto día: +170 $.**

## Contexto y Zona
- Tras cerrar primer trade del día (Short +3.41R) en zona PDL/VAL
- Buscaba **retroceso agresivo** en mismo nivel (PDL / VAL día anterior)
- **Acumulación con absorción**: múltiples Big Trades vendedores no desplazan precio a la baja
- Nivel coincidente con cierre del Trade 1

## Confirmación y Ejecución
1. **Rotura al alza** de la acumulación con entrada de Big Trades compradores
2. **Divergencia CVD**: precio marca mínimos mientras CVD gira al alza (consolidación)
3. **Entrada (10:16)**: Long 6 contratos MES
4. **SL**: 5.00 pts (20 ticks) → **Riesgo: $150.00**

## Resultado
| Métrica | Valor |
|---------|-------|
| **Dirección** | Long |
| **Contratos** | 6 MES |
| **Entrada** | 10:16 |
| **Salida (SL)** | 10:18 |
| **Resultado** | **-1.00R** |
| **PnL** | **-$150.00** |
| **Neto día (T1+T2)** | **+$170.00** |

## Autocrítica
- **Lectura correcta**: absorción + divergencia CVD para retroceso
- **Error**: No consideré que **NQ seguía cayendo** con **Stacked Imbalances vendedores activos**
- **Debería haber esperado**: retest de Stacked Imbalances en NQ antes de entrar
- **Tamaño agresivo**: 6 contratos (en real solo con varias cuentas fondeadas)
- **SL quizás ajustado** demasiado

## Capturas
![Contexto y Niveles](/99_ASSETS/backtest/20261126_005025_784be9dc.webp)
![Ejecución y SL](/99_ASSETS/backtest/20261126_005028_113217cb.webp)