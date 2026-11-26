---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["vwap", "institucional", "precio-justo", "referencia", "order-flow"]
---

# VWAP — La Única Referencia Institucional

> **Adrianus**: *"Poco sino el **único indicador que realmente usan las instituciones**."*

**VWAP = Precio medio ponderado por volumen.** Referencia de precio justo dinámico, ajustada a condiciones actuales.

---

## Tipos de VWAP (Jerarquía Adrianus)

| VWAP | Uso | Sesión | Peso |
|------|-----|--------|------|
| **VWAP RTH** | Principal | NY (9:30-16:00) | **Máximo** |
| **VWAP ETH** | Secundario | Extendida (18:00-9:30) | Medio |
| **VWAP Semanal** | Macro | Swing/Position | Contexto |

> **Para NY**: RTH es principal. Si Londres expandió fuerte → **ETH gana peso**.

---

## Los 3 Modelos Operativos

### 1. Reacción a Favor de Tendencia (Pullback)
```mermaid
graph LR
    A[Tendencia clara] --> B[Pullback a VWAP]
    B --> C[Absorción contrapartes<br/>Esfuerzo sin resultado]
    C --> D[Agresión direccional entra]
    D --> E[ENTRADA dirección tendencia]
    
    style E fill:#E06E47,color:#fff
```

### 2. Ruptura VWAP = Cambio de Bias
```mermaid
graph LR
    A[Precio visita VWAP] --> B[Rompe con FUERZA<br/>Volumen + Tiempo]
    B --> C[CAMBIO BIAS direccional]
    C --> D[Buscar continuación<br/>dirección ruptura]
    
    style C fill:#E06E47,color:#fff
```

### 3. Pullback VWAP (Continuación Pura)
- Tendencia clara + Pullback ordenado a VWAP
- **Delta favorable + CVD slope** a favor
- Entrada en retest

---

## Setup Favorito: VWAP + VAL + Absorción

> **"Se junta VWAP + VAL + Absorción... pedazo de setup"** — Adrianus

| Confluencia | Probabilidad |
|-------------|--------------|
| VWAP + VAL + Absorción | **MUY ALTA** (Favorito Adrianus) |
| VWAP + VAH + Absorción | Muy Alta |
| VWAP + POC + Delta favorable | Alta |
| VWAP + LVN + Stacked Imbalance | Alta |

---

## Zonas de Reacción VWAP

| Escenario | Qué Buscar | Acción |
|-----------|------------|--------|
| **Precio → VWAP** | Absorción contrapartes | Entrada dirección tendencia |
| **Precio rompe VWAP** | Volumen + Tiempo | **Cambio Bias** → Continúa dirección |
| **Precio rechaza VWAP** | Agresión opuesta | Reversal → Target POC/VAH/VAL |

---

## Enlaces Relacionados

- [[01_WIKI/Setups/Setup_Pullback_VWAP|Setup Pullback VWAP]] — Continuación
- [[01_WIKI/Setups/Setup_VWAP_Reject_Reclaim|VWAP Reject/Reclaim]] — Reversión
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles de Volumen]] — Contexto VAH/VAL
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Zona en CZC