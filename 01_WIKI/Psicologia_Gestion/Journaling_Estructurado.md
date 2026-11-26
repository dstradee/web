---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["journaling", "metricas", "estadisticas", "mejora-continua"]
---

# Journaling Estructurado — Métricas Conductuales y de Performance

## Propósito
Transformar el journal en **herramienta de mejora continua** mediante métricas objetivas, no solo registro narrativo.

---

## Métricas Cuantitativas (Por Sesión)

### Performance Básica
| Métrica | Fórmula | Objetivo |
|---|---|---|
| **Win Rate** | Wins / Total Trades | > 50% (con R:R > 1:2) |
| **Profit Factor** | Gross Profit / Gross Loss | > 1.5 |
| **Expectancy** | (Win% × Avg Win) - (Loss% × Avg Loss) | > 0 |
| **R Acumulado** | Σ R por trade | Positivo y creciente |
| **Max Drawdown** | Peak to Valley (R o $) | < 5% capital/sesión |

### Distribución de Resultados
| Métrica | Qué Mide |
|---|---|
| **Avg Win (R)** | Promedio R en trades ganadores |
| **Avg Loss (R)** | Promedio R en trades perdedores |
| **Max Win / Max Loss** | Extremos de distribución |
| **R:R Real vs Planificado** | Calidad de gestión vs teoría |

---

## Métricas por Setup (Para Identificar Edge)

| Setup | Trades | Wins | Win% | Avg R | Profit Factor | Expectancy |
|---|---|---|---|---|---|---|
| Breakout POC | | | | | | |
| Reversal Exhaustion | | | | | | |
| Pullback VWAP | | | | | | |
| Failed Auction | | | | | | |
| VWAP Reject/Reclaim | | | | | | |
| VAH/VAL Reject | | | | | | |
| ILVN Reversal | | | | | | |
| H/L Sweep | | | | | | |
| IB Reject | | | | | | |
| Continuaciones | | | | | | |
| Opening Plays | | | | | | |

> **Regla**: Mínimo **20-30 trades por setup** para significancia estadística.

---

## Métricas por Sesión/Horario

| Sesión | Trades | Win% | Net R | Mejor Setup | Peor Setup |
|---|---|---|---|---|---|
| **Londres** (9-11 ESP) | | | | | |
| **NY Open** (15:30-16:30 ESP) | | | | | |
| **NY Mid** (16:30-17:30 ESP) | | | | | |

---

## Métricas Conductuales (Psicología)

| Métrica | Escala | Qué Detecta |
|---|---|---|
| **Estado Emocional Pre** | 1-10 | Baseline mental |
| **Estado Emocional Post** | 1-10 | Impacto sesión |
| **Calidad Ejecución** | 1-10 | Adherencia al plan |
| **Momentos Tilt** | Cuenta / hora | Triggers emocionales |
| **Trades Fuera de Plan** | Cuenta / % | Disciplina |
| **SL Movidos en Contra** | Cuenta | Gestión reactiva |
| **Revenge Trades** | Cuenta | Control emocional |

---

## Dashboard Semanal (Domingo - 30 min)

### 1. Estadísticas Agregadas
- Net R semanal / mensual
- Win Rate / Profit Factor / Expectancy
- Max Drawdown semanal
- Racha actual (wins/losses consecutivos)

### 2. Análisis por Setup
- Top 3 setups por Expectancy
- Bottom 3 setups (candidatos a eliminar)
- Setups sin datos suficientes → Practicar en backtest

### 3. Análisis por Sesión/Horario
- Sesión más rentable
- Horario con peor performance
- Ajuste de ventana operativa

### 4. Psicología
- Promedio estado emocional pre/post
- Frecuencia tilt / near-tilt
- Triggers identificados → Plan de mitigación

### 5. Plan de Acción (Máx 3 items)
1. ________________________________________
2. ________________________________________
3. ________________________________________

---

## Integración con Templates

| Template | Métricas que Alimenta |
|---|---|
| [[04_JOURNAL_BACKTEST/Template_Journal_Backtest|Journal Backtest]] | Setup stats, expectancy, win rate |
| [[05_JOURNAL_REAL/Template_Journal_Real|Journal Real]] | Todas las métricas + conductuales |
| [[02_BIAS_MENTOR/Template_Bias_Diario|Bias Diario]] | Bias accuracy vs resultado |
| [[03_TRADES_MENTOR/Template_Trade_Mentor|Trades Mentor]] | Calibración vs mentor |

---

## Automatización (Futuro - Fase 5)
- **Script Python** (`_scripts/ingest_trades.py`): Lee ATAS/CSV → Calcula métricas → Actualiza dashboard
- **Dataview en Web Local**: Tablas dinámicas filtradas por setup/sesión/fecha
- **Alertas**: Drawdown > límite, racha perdedora > 3, tilt detectado

---

## Enlaces Relacionados
- [[04_JOURNAL_BACKTEST/Template_Journal_Backtest|Template Journal Backtest]] — Práctica
- [[05_JOURNAL_REAL/Template_Journal_Real|Template Journal Real]] — Real
- [[01_WIKI/Psicologia_Gestion/Control_Emocional_Tilt|Control Emocional]] — Métricas tilt
- [[01_WIKI/Psicologia_Gestion/Plan_Trading_Diario|Plan Trading Diario]] — Rutina con métricas
- [[00_ROADMAP|Roadmap Fase 5]] — Automatización