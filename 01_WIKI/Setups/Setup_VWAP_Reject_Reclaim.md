---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "VWAP Reject / Reclaim"
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "vwap", "reject", "reclaim", "reversion", "order-flow"]
---

# Setup VWAP Reject / Reclaim (Rechazo / Recuperación de VWAP)

> **Categoría**: Reversión
> **Setup Base**: [[Template_Setup|Template Setup]]
> **Contexto**: **VWAP RTH** como referencia institucional — Modelo más simple que mejor le funciona a Adrianus

---

## 1. Contexto Requerido (CZC - Pilar 1)

### Contexto de Mercado
- **VWAP**: RTH (Sesión NY) — Principal, también ETH/Semanal
- **Estructura**: Precio visitando VWAP en pullback o ruptura
- **Fase**: Reacción en zona de valor institucional

### Bias Macro
- **Bias Diario**: Contracorriente (Reject) o Direccional (Reclaim)
- **Confirmación**: Absorción + Agresión en VWAP

---

## 2. Zona de Interés (CZC - Pilar 2)

### Niveles Clave
| Nivel | Acción |
|---|---|
| **VWAP RTH** | Zona principal de reacción |
| **VWAP ETH** | Referencia secundaria (si Londres expandió) |
| **VWAP Semanal** | Confluencia macro |

---

## 3. Confirmación (CZC - Pilar 3)

### A. VWAP REJECT (Reversión)
![VWAP Reject](/99_ASSETS/curso/img_p0093_0127.png)

> **Adrianus**: "Es el modelo más simple pero es el que mejor le funciona"

#### Mecánica Reject
- Precio se acerca a VWAP desde una dirección
- **Muchos compradores** (Big Trades compradores) + **Delta sin resultado** (precio no sube)
- **Absorción compradora** por vendedores pasivos
- Debería entrar **agresión vendedora** → **A+ Setup para VENTAS**
- **SL**: Encima de la agresión compradora absorbida

#### Evidencia Reject
| Herramienta | Señal |
|---|---|
| **Big Trades** | Compras grandes en VWAP absorbidas |
| **CVD** | Divergencia bajista en VWAP (sube, precio no) |
| **Delta Perfil** | Agresión compradora concentrada sin movimiento |
| **Footprint** | Compradores atrapados en VWAP (esfuerzo sin recompensa) |

---

### B. VWAP RECLAIM (Continuación / Recuperación)
![VWAP Reclaim](/99_ASSETS/curso/img_p0093_0129.png)

#### Mecánica Reclaim
- Precio **rompe VWAP** (falso breakout o pullback profundo)
- **Agresión compradora** que **SÍ está siendo recompensada** (precio sube)
- Posible ver **vendedores atrapados** (esfuerzo sin resultado)
- **Entrada** en dirección de recuperación (COMPRAS)
- **SL**: Debajo de VWAP / low de agresión

#### Evidencia Reclaim
| Herramienta | Señal |
|---|---|
| **Big Trades** | Compras agresivas recompensadas (precio sube) |
| **CVD** | Torciéndose alcista con fuerza |
| **Delta Perfil** | Agresión compradora con movimiento |
| **Footprint** | Vendedores atrapados (esfuerzo sin resultado) |

---

### Setup Favorito: VWAP + VAL + Absorción
![VWAP + VAL + Absorción](/99_ASSETS/curso/img_p0069_0096.png)
> **"Este setup es increíble... se junta el VWAP junto con VAL junto con una absorción... pedazo de setup"**

![VWAP Footprint](/99_ASSETS/curso/img_p0070_0097.png)
- Visto desde Footprint: **Clara absorción de ventas** en VWAP+VAL
- Vendedores atrapados sin recompensa

---

## 4. Ejecución

### Reject (Short en VWAP)
| Parámetro | Valor |
|---|---|
| **Entrada** | Retesteo VWAP tras absorción compradora |
| **Stop Loss** | Encima de agresión compradora absorbida |
| **Target 1 (R1)** | VAL / POC |
| **Target 2 (R2)** | VAL opuesto / Extensión |
| **R:R Mínimo** | 1:2 |

### Reclaim (Long en VWAP)
| Parámetro | Valor |
|---|---|
| **Entrada** | Pullback a VWAP tras reclaim + agresión compradora |
| **Stop Loss** | Debajo de VWAP / low de agresión |
| **Target 1 (R1)** | VAH / POC |
| **Target 2 (R2)** | VAH opuesto / Extensión |
| **R:R Mínimo** | 1:2 |

---

## 5. Invalidación
- **Reject**: Precio rompe VWAP con volumen y agresión direccional (se convierte en Reclaim)
- **Reclaim**: Precio vuelve a cruzar VWAP a la baja con volumen (falso reclaim)
- CVD diverge agresivamente contra la dirección

---

## Enlaces Relacionados
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Order_Flow/Perfiles_Metricas/VWAP|VWAP]] — Referencia institucional
- [[01_WIKI/Setups/Setup_Pullback_VWAP|Pullback VWAP]] — Setup continuación relacionado
- [[Template_Setup|Template Setup]] — Plantilla común