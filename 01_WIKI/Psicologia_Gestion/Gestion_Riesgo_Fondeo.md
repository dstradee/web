---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["gestion-riesgo", "fondeo", "lucid", "funded-next", "capital"]
---

# Gestión de Riesgo para Cuentas Fondeadas (Lucid / Funded Next)

## Riesgo por Trade

### Capital Propio
| Perfil | Riesgo | Descripción |
|---|---|---|
| **Medio Agresivo** | **1/10** (10%) | 10 balas = 10 trades perdedores seguidos = pérdida cuenta |
| **Conservador** | **1/25** (4%) | 25 balas = mayor margen de error |

### Cuenta Fondeada (Lucid / Funded Next)
| Perfil | Riesgo | Descripción |
|---|---|---|
| **Agresivo** | **1/5** (20%) | 5 trades perdedores seguidos = pérdida cuenta |

> **Nota**: Adrianus tiene otra cuenta donde hace 1/25. Para fondeadas usa 1/5.

---

## Reglas Específicas por Firma

### Lucid
- **Max Drawdown**: Según plan contratado (típico 6-10%)
- **Daily Loss Limit**: Según plan (típico 3-5%)
- **Consistency Rule**: No ganar más del X% en un solo día vs total
- **Scaling**: Plan de escalado de tamaño según performance

### Funded Next
- **Max Drawdown**: 6-10% según plan
- **Daily Loss**: 3-5% según plan
- **Consistency**: Regla de consistencia estricta
- **Profit Split**: 80/20 o 90/10 según plan
- **Fase 1 / Fase 2**: Objetivos de beneficio y drawdown

---

## Límites Operativos Diarios

| Límite | Valor Recomendado |
|---|---|
| **Máx. Trades/Día** | 3-4 operaciones (realmente 1-2) |
| **Máx. Pérdida Diaria** | Según tu bankroll y plan de riesgo |
| **Racha Perdedora** | Parar tras 2-3 pérdidas consecutivas |

> **Adrianus**: "No suele hacer 3-4 operaciones, realmente suele hacer entre 1 y 2."

---

## Gestión de Posición

### Entrada
- **Tamaño fijo** por trade (no martingala)
- **Riesgo fijo** en % de capital (1/10, 1/5, 1/25)

### Salida
- **Stop Loss**: Siempre puesto al entrar (nunca mental)
- **Targets**: R:R mínimo 1:2, ideal 1:3
- **Trailing**: Activar tras R1 (mover SL a BE + comisión)

### Escalado (Scaling)
- **Entrada escalonada**: Solo si setup lo permite (pullback a zona)
- **Salida escalonada**: Parcial en R1, dejar correr resto

---

## Psicología del Riesgo
- **Aceptar la pérdida** como costo de hacer negocio
- **No recuperar** pérdidas en mismo día (revenge trading)
- **Registro obligatorio** en [[05_JOURNAL_REAL/Template_Journal_Real|Journal Real]]
- **Revisión semanal**: Win rate, profit factor, expectancy

---

## Enlaces Relacionados
- [[01_WIKI/Psicologia_Gestion/Control_Emocional_Tilt|Control Emocional & Tilt]] — Psicología
- [[01_WIKI/Psicologia_Gestion/Plan_Trading_Diario|Plan Trading Diario]] — Rutina
- [[05_JOURNAL_REAL/Template_Journal_Real|Template Journal Real]] — Registro
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Confirmación antes de entrar