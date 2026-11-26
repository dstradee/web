---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["footprint", "bid", "ask", "delta", "volumen", "order-flow"]
---

# Footprint Charts — Análisis de Flujo a Nivel de Tick

## Qué Es
**Una de las principales herramientas de Order Flow**. Muestra **qué ocurre en cada tick** dentro de una vela.

![Footprint Visual](/99_ASSETS/curso/img_p0040_0054.png)

---

## 4 Conceptos Clave
| Concepto | Definición |
|---|---|
| **BID** | Órdenes límite de **compra** (lado izquierdo) |
| **ASK** | Órdenes límite de **venta** (lado derecho) |
| **VOLUMEN** | Órdenes compra ejecutadas + órdenes venta ejecutadas |
| **DELTA** | Órdenes compra ejecutadas - órdenes venta ejecutadas |

---

## Configuración Clásica: Bid x Ask
![Bid x Ask Config](/99_ASSETS/curso/img_p0042_0056.png)

- **Izquierda (BID)**: Vendedores agresivos consumiendo órdenes de compra límite
- **Derecha (ASK)**: Compradores agresivos consumiendo órdenes de venta límite

> **Regla**: Izquierda = **Ventas agresivas** | Derecha = **Compras agresivas**

---

## Cálculo de Delta y Volumen
![Cálculo Delta Volumen](/99_ASSETS/curso/img_p0043_0057.png)

| Tick | BID (Ventas) | ASK (Compras) | DELTA (Ask-Bid) | VOLUMEN (Ask+BID) |
|---|---|---|---|---|
| Ejemplo | 104 | 123 | **+19** | 227 |

> **Delta +** = Más compradores | **Delta -** = Más vendedores

---

## Configuración Preferida de Adrianus: Delta + Volumen
![Delta Volumen Config](/99_ASSETS/curso/img_p0043_0058.png)

- **Bid x Ask** → Irrelevante (requiere cálculo manual)
- **Delta (izquierda) + Volumen (derecha)** → **Visual e inmediato**
  - Ver al instante: ¿Más compradores o vendedores? ¿Mucho o poco volumen?

---

## Qué Buscar: Esfuerzo vs Resultado
![Esfuerzo vs Resultado](/99_ASSETS/curso/img_p0044_0059.png)

> **Principio Fundamental**: **Siempre queremos ver esfuerzo contra resultado**

### Ejemplo: Compradores Atrapados
- Vela con **poco volumen en zona alta** (compras sin interés)
- Zona baja: **Volumen agresivo de ventas**
- **Resultado**: Compradores en zona alta sin recompensa → **Atrapados**
- Si entra agresión vendedora → **Precio se desploma**

---

## Patrones Clave

### 1. Ventas en Parte Inferior Atrapadas (Setup Largo)
![Ventas Atrapadas](/99_ASSETS/curso/img_p0046_0061.png)
- 3 velas mismo rango, **ventas en parte inferior** en todas
- Precio **no baja** (lateraliza)
- **Siguiente vela**: Compras agresivas entran → **Movimiento al alza**

### 2. Compradores Atrapados en High (Setup Corto)
![Compradores Atrapados](/99_ASSETS/curso/img_p0048_0064.png)
- High relativo: **Compras en parte superior**, vela termina **negativa**
- Volumen negociado **debajo de las compras** → Agresión sin interés
- **Siguiente vela**: Presión vendedora → Compradores *underwater* → **Desplome**

### 3. Absorción Clara (Múltiples Velas)
![Absorción Múltiple](/99_ASSETS/curso/img_p0049_0066.png)
- Compras masivas en parte superior, vela **termina negativa**
- **Absorción**: Compradores atrapados (esfuerzo sin recompensa) + agresión vendedora

---

## Entrada Basada en Footprint

### Zona de Máxima Agresión (Delta Máximo)
![Entrada Delta Max](/99_ASSETS/curso/img_p0050_0068.png)

> **Regla**: Entrada en **sitio de mayor Delta agresivo** | SL en **zona de mayor volumen**
> - Si vendedores quieren bajar precio → **Defienden esa posición** → No dejan subir más allá del mayor volumen

### Breakout con Volumen
![Breakout Volumen](/99_ASSETS/curso/img_p0051_0070.png)

| Escenario | Acción |
|---|---|
| Rompe VAH con **compras + volumen comprador + ventas absorbidas** | Retest zona valor → **Compras** |
| Rompe VAH con **poco volumen** (compras y ventas débiles) | Retorno a zona valor → **Ventas a precios justos** |

---

## Resumen: Qué Buscar en Footprint
| Buscamos... | Para... |
|---|---|
| **Compradores arriba sin resultado** (atrapados) | **Ventas** (al entrar agresión vendedora, cierran comprando) |
| **Vendedores abajo sin resultado** (atrapados) | **Compras** (al entrar agresión compradora, cierran vendiendo) |
| **Esfuerzo (Delta/Volumen) vs Resultado (Precio)** | **Absorción** = Reversal inminente |

---

## Enlaces Relacionados
- [[01_WIKI/Order_Flow/Herramientas/Bookmap|Bookmap]] — Visualización complementaria
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Delta|Delta]] — Delta por perfil
- [[01_WIKI/Order_Flow/Perfiles_Metricas/CVD|CVD]] — Delta acumulado
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Confirmación en CZC
- [[01_WIKI/Setups/Template_Setup|Template Setup]] — Aplicación operativa