---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["perfil-delta", "delta", "absorcion", "order-flow"]
---

# Perfil Delta — Delta por Nivel de Precio

## Qué Es
El **Perfil Delta** muestra el **Delta acumulado en toda la sesión (o rango personalizado) por cada nivel de precio**.

![Perfil Delta Visual](/99_ASSETS/curso/img_p0062_0087.png)
![Perfil Delta Detalle](/99_ASSETS/curso/img_p0063_0088.png)

> **Diferencia vs Footprint**: Footprint = Delta por vela/tick | Perfil Delta = Delta **acumulado en rango/sesión** por nivel de precio.

---

## Qué Buscar

### 1. Absorción a Nivel de Sesión
- **Mucho Delta positivo** en un nivel → **Muchas compras agresivas** en ese precio
- **Precio no subió** → **Absorción de compradores** por vendedores pasivos
- **Señal**: Al mínima debilidad → **Reversal bajista**

### 2. Agresión Iniciada
- **Delta volviéndose negativo** en zona donde había absorción compradora
- **Confirmación**: Vendedores entrando agresivamente

---

## Cómo Usarlo

| Situación | Interpretación |
|---|---|
| **Delta + extremo, precio plano** | Absorción compradora → Buscar shorts en retest |
| **Delta - extremo, precio plano** | Absorción vendedora → Buscar longs en retest |
| **Delta cambiando signo** | Inicio de agresión opuesta → Confirmar entrada |

> **Adrianus**: "Está bien para **tener contexto de lo que pasó**, pero hay que **combinarlo con diferentes herramientas**."

---

## Configuración
- **Rango**: Sesión completa (RTH), ETH, o rango personalizado
- **Anclaje**: Apertura NY (9:30), apertura sesión, o manual
- **Visualización**: Histograma horizontal por nivel de precio

---

## Integración con CZC (Confirmación)
| Pilar CZC | Aporte del Perfil Delta |
|---|---|
| **Contexto** | Muestra dónde hubo absorción previa en la sesión |
| **Zona** | Niveles con Delta extremo = Zonas de interés |
| **Confirmación** | Cambio de Delta + Agresión = Entrada |

---

## Enlaces Relacionados
- [[01_WIKI/Order_Flow/Herramientas/Footprint_Charts|Footprint Charts]] — Delta a nivel tick
- [[01_WIKI/Order_Flow/Perfiles_Metricas/CVD|CVD]] — Delta acumulado temporal
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Big_Trades|Big Trades]] — Órdenes grandes en zona
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Confirmación en CZC