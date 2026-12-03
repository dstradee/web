---
fecha: 2026-09-04
hora: "09:45"
sesion: NY
tipo: Backtest
activo: MES
contratos: 7
puntos_sl: 3.75
riesgo_usd: 93.75
resultado_r_num: 3.41
pnl_usd: 320.00
setup: "Absorción en PWH / VAH semanal + Rotura ON VAL a LVN + Retest Big Trade y 2ª Desv. VWAP (con piramidación)"
bias_dia: NEUTRAL-BAJISTA
resultado: "+3.41R"
tags: ["absorcion", "PWH", "VAH", "ON_VAL", "LVN", "VWAP", "piramidacion", "big_trade", "delta"]
cuenta: "General"
---

# Backtest: Absorción en PWH/VAH Semanal → Short MES +3.41R

> **Short MES en zona de valor semanal alta (PWH/VAH) con absorción compradora, rotura de ON VAL a LVN, retest de Big Trade vendedor y 2ª desviación VWAP. Entrada escalonada con piramidación. Gestión en parciales + runner.**

## Contexto (HTF)
- Tres semanas en rango rotando VAL ↔ VAH
- Bias general alcista (más NQ que ES) pero apertura **dentro del valor previo** y en **PWH / VAH semanal** ambos activos
- Ubicación en parte alta del rango → bias **neutro-bajista** buscando ventas

## Zona y Pre-Open (Order Flow)
| Activo | Observación |
|--------|-------------|
| **ES** | Acumulación con Big Trade comprador 428 cts, Footprint muy verde, CVD máximos sin desplazamiento alcista |
| **NQ** | Opuesto: CVD en mínimos, presión bajista sin desplazamiento |
| **Pre-Open** | Stacked Imbalances vendedores agresivos, precio cede pese a fuerza compradora previa → **absorción en máximos** |

## Confirmación y Ejecución
1. **Apertura RTH** → precio balancea, rompe a la baja **balance + ONL/VAL**
2. Entra en **LVN de 1H** coincidente con día anterior
3. **Big Trade vendedor en PWL** → CVD cae drásticamente
4. **2º Big Trade en 2ª desviación VWAP** confirma debilidad
5. **Entrada**: Short tras rotura + retest VWAP + retest al tick del 1er Big Trade

## Gestión de la Operación

### Entrada Inicial (09:45)
- **5 contratos MES @ 7726.75**
- SL: 3.75 pts (15 ticks) sobre ON VAL (7730.50)
- Riesgo inicial: **93.75 $** (5 × 3.75 × $5)

| Acción | Contratos | Precio | Ticks | $ | R |
|--------|-----------|--------|-------|----|----|
| Parcial 1 (09:54) | 2 | 7719.00 | +31 | +77.50 | +2.07R |
| Parcial 2 | 3 | 7715.50 | +45 | +168.75 | +3.00R |

### Piramidación (09:50)
- **2 contratos MES @ 7721.75** (tras retest VWAP y 2ª desv. con nuevo Big Trade vendedor absorbiendo)
- SL: 3.00 pts (12 ticks) → 7724.75 (cubierto con recorrido inicial +0.53R)

| Acción | Contratos | Precio | Ticks | $ | R |
|--------|-----------|--------|-------|----|----|
| Parcial piramidación (10:00) | 1 | 7715.50 | +25 | +31.25 | +2.08R |
| Runner (10:02) | 1 | 7713.25 | +34 | +42.50 | +2.83R (zona PDL) |

## Resultado Consolidado
| Métrica | Valor |
|---------|-------|
| **R ponderado** | **+3.41R** |
| **Recorrido total** | +3.60R |
| **PnL neto** | **+320.00 $** |
| Win/Loss | **WIN** |

## Capturas
![HTF Contexto](/99_ASSETS/backtest/20261126_004045_784be9dc.webp)
![Pre-Open Order Flow](/99_ASSETS/backtest/20261126_004049_113217cb.webp)
![Ejecución y Retests](/99_ASSETS/backtest/20261126_004052_a178d667.webp)
![Gestión Completa](/99_ASSETS/backtest/20261126_004055_7c1731ac.webp)
![Captura Adicional](/99_ASSETS/backtest/20261126_004120_c90e1328.webp)

## Observaciones
- En real habría cerrado el día tras cumplir objetivo
- Piramidación bien ejecutada: SL ajustado a breakeven +0.53R tras recorrido inicial
- Runner llevado a zona clave (PDL) con margen hacia POC semanal / VAH compuesto