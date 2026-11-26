---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["spoofing", "manipulacion", "mercado", "order-flow", "ilegal"]
---

# Spoofing — Manipulación de Mercado

## Definición
El **spoofing** es una práctica de **manipulación de mercado ilegal** donde grandes participantes colocan órdenes que **nunca tienen intención de ejecutar** para crear una **falsa expectativa** de lo que va a pasar.

![Spoofing Visual](/99_ASSETS/curso/img_p0014_0018.png)

---

## Cómo Funciona
1. Colocan orden grande en Ask (o Bid) → Crea **falsa resistencia/soporte**
2. Mercado reacciona a esa "pared" → Precio se mueve en dirección opuesta
3. **Retiran la orden** antes de que se ejecute → La resistencia/soporte desaparece
4. Precio hace movimiento explosivo en dirección real

![Spoofing Retirada](/99_ASSETS/curso/img_p0015_0019.png)

---

## Qué Hacer Como Trader Retail
> **Adrianus**: "No me fijo muchísimo en eso, me fijo más en **órdenes agresivas a mercado** que son órdenes que **no pueden ser mentira**, son órdenes ejecutadas que no se pueden echar para atrás."

### Enfoque Práctico
- **Ignorar** las órdenes pasivas grandes que pueden ser spoofing
- **Focalizarse** en:
  - **Agresión real** (Big Trades, CVD, Delta)
  - **Absorción** (esfuerzo sin resultado)
  - **Ejecuciones confirmadas** (Time & Sales, Footprint)

---

## Detección con Order Flow
| Herramienta | Señal de Spoofing |
|---|---|
| **Bookmap** | Órdenes que aparecen y desaparecen rápido sin ejecuciones |
| **DOM** | Paredes que se retiran antes de ser consumidas |
| **Footprint** | Ausencia de volumen en nivel donde había "pared" |

> **Regla**: Si no hay **volumen ejecutado** (agresión), no es real.

---

## Implicaciones Legales
- **Práctica ILEGAL** (regulada por CFTC, SEC)
- Sigue ocurriendo pese a regulación
- **Única defensa**: Saber que existe y operar solo con **flujo real ejecutado**

---

## Enlaces Relacionados
- [[Icebergs]] — Otra forma de ocultar órdenes (legal, institucional)
- [[01_WIKI/Order_Flow/Herramientas/Bookmap|Bookmap]] — Detección visual
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Big_Trades|Big Trades]] — Órdenes reales
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Confirmación real vs falsa