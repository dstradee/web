---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["tpo", "time-price-opportunity", "perfil", "single-prints", "order-flow"]
---

# Perfil TPO (Time Price Opportunity) — Perfil de Tiempo y Precio

## Definición
Es un **perfil de volumen pero basado en TIEMPO** (en lugar de volumen). Representa **cuánto tiempo** pasó el precio en cada nivel.

> **TPO** = **T**ime **P**rice **O**pportunity

![Perfil TPO Visual](/99_ASSETS/curso/img_p0115_0149.png)

---

## Diferencias vs Perfil de Volumen
| Aspecto | Perfil Volumen | Perfil TPO |
|---|---|---|
| Base | Contratos negociados | Tiempo en cada precio |
| Representación | Histograma horizontal | Letras (TPOs) |
| Sensibilidad | Volumen real | Duración de estancia |
| Uso Principal | Valor negociado | Estructura de mercado |

> **Generalmente** van bastante relacionados, pero el TPO añade la **dimensión temporal**.

---

## Representación Visual
- Cada **letra** = tiempo que el precio pasó en ese rango (ej: 30 min por letra)
- **Secuencia alfabética** = orden cronológico
- **Ancho del perfil** = número de letras = tiempo total en esa zona

---

## Single Prints (Lo Que Realmente Importa)

### Definición
**Single Prints** = Momentos donde el precio ha estado **muy muy muy poco tiempo** (1-2 letras = 30-60 min).

![Single Prints en TPO](/99_ASSETS/curso/img_p0115_0149.png)

### Significado
- **Ineficiencia temporal**: El precio pasó rápido, no hubo negociación suficiente
- **Zona de alta probabilidad de reacción**: El mercado volverá a "rellenar" esa ineficiencia
- **Similar a LVN** en perfil de volumen, pero en dimensión **tiempo**

---

## Uso Práctico (Adrianus)

### ¿Por qué no lo usa tanto Adrianus?
- Es un perfil **más dedicado al tiempo** (swing/position trading)
- Para **day trading/intradía**, el **perfil de volumen** es más relevante

### Lo Que SÍ Interesa: Single Prints
1. **Identificar single prints** en el TPO del día/semana
2. **Marcar como zonas de interés** (soporte/resistencia futuras)
3. **Combinar con perfil de volumen**: Si LVN (volumen) + Single Print (tiempo) = **Zona de muy alta calidad**

---

## Integración con Order Flow

| Herramienta | Qué Aporta |
|---|---|
| **Perfil Volumen** | Valor negociado (70% VAH/VAL/POC) |
| **Perfil TPO** | Estructura temporal (Single Prints = ineficiencias) |
| **Footprint/Delta** | Timing y confirmación de entrada |
| **CVD/Big Trades** | Fuerza institucional en la zona |

---

## Enlaces Relacionados
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles de Volumen]] — Complementario
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Imbalances|Imbalances]] — Desequilibrios de precio
- [[01_WIKI/Setups/Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Zona en CZC
- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Marcar_Zonas|Cómo Marcar Zonas]] — Aplicación práctica