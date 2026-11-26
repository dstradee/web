---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["price-limit", "cme", "limits", "riesgo", "order-flow"]
---

# Price Limit (Límites de Precio CME) — Protección de Mercados

## ¿Qué es?
El **Price Limit** es un mecanismo de protección que establece **CME (Chicago Mercantile Exchange)** para limitar hasta dónde puede subir o bajar el precio de determinados contratos de futuros.

> **Objetivo**: Evitar movimientos extremos sin control y dar tiempo al mercado para estabilizarse.

---

## Tipos de Límites en Nasdaq (NQ/MNQ)

### RTH — Sesión Regular (9:30 - 16:00 NY)
**Tres escalones de CAÍDA** (no hay límite simétrico de subida):

| Nivel | Caída | Qué Ocurre |
|---|---|---|
| **1er Límite** | -7% | 2 min vigilancia → si persiste, pausa 2 min → amplía a -13% |
| **2do Límite** | -13% | 2 min vigilancia → si persiste, pausa 2 min → amplía a -20% |
| **3er Límite** | -20% | Límite extremo. Si antes de 15:25 NY: no se negocia por debajo. No se amplía más. |

> **Importante**: Alcanzar -20% en NQ **NO significa** que todo el mercado US cierre. Distinguir de *circuit breakers* del S&P 500.

### ETH — Sesión Nocturna (18:00 - 9:30 NY)
**Límite fijo del ±7%** (simétrico, no hay escalones):
- +7% por arriba, -7% por abajo
- Si se alcanza: no se negocia más allá, pero sesión no cierra
- No se amplía durante la sesión

---

## Cálculo del Precio de Referencia

### RTH
- **VWAP** del contrato principal (lead month) en **últimos 30 segundos** de RTH (15:59:30 - 16:00 NY)
- Resultado = referencia para límites de la **siguiente sesión**

### ETH (Noche)
**Dos referencias** (¡no confundir!):
1. **Fixing del futuro NQ a las 16:00 NY** → Punto central del rango
2. **Valor del índice NDX a las 16:00 NY** → Para calcular amplitud del 7%

> **Ejemplo**: Fixing NQ 25,000 | NDX 24,900 → 7% NDX = 1,743 pts
> - Límite superior: 25,000 + 1,743 = 26,743
> - Límite inferior: 25,000 - 1,743 = 23,257

---

## Dynamic Circuit Breaker (Adicional)
- **Amplitud**: 3.5% en 1 hora
- **Funciona**: ETH + periodo post-cierre RTH (16:00-17:00)
- **Efecto**: Pausa 2 min si precio se mueve >3.5% en 1 hora
- **Independiente** del límite nocturno del 7%

---

## Horarios Clave (NY)
| Hora | Evento |
|---|---|
| 9:30 | Apertura RTH |
| 15:25 | Solo aplica límite -20% |
| 16:00 | Cierra bolsa acciones / Cálculo VWAP referencia |
| 16:00-17:00 | Futuros negocian con reglas 7% |
| 17:00-18:00 | Pausa diaria |
| 18:00 | Reapertura ETH |

---

## Order Flow en Price Limit

### Qué Observar al Acercarse al Límite
- **Absorción**: Compradores absorbiendo ventas agresivas
- **Delta**: Cambio de comportamiento del delta
- **Imbalances**: Desequilibrios compradores
- **Agresión Compradora**: Compras agresivas entrando
- **Reacción Precio**: Deja de avanzar, empieza a recuperar

> **Idea Principal**: Price Limit ≠ dinero gratis. Verificar si **aparece respuesta compradora real**.

---

## Resumen Final

| Concepto | RTH | ETH |
|---|---|---|
| Límite Caída | -7%, -13%, -20% | -7% |
| Límite Subida | No simétrico | +7% |
| Pausas | Según niveles | 3.5% Dynamic CB |
| ¿Negocia en límite? | Sí | Sí |
| ¿Supera límite? | No mientras vigente | No mientras vigente |

---

## Enlaces Relacionados
- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Determinar_Bias_Diario|Cómo Determinar Bias]] — Contexto de límites
- [[01_WIKI/Setups/Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Contexto en CZC

## Fuentes Oficiales
- **CME Price Limits**: https://www.cmegroup.com/trading/price-limits.html
- **CME Equity Index FAQ**: https://www.cmegroup.com/trading/equity-index/us-based-equity-index-futures-price-limits-faq.html
- **NYSE Circuit Breakers**: https://www.nyse.com/publicdocs/nyse/NYSE_MWCB_FAQ.pdf