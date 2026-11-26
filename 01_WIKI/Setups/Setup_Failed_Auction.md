---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "Failed Auction"
bias_dia: BEARISH
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "failed-auction", "reversión", "liquidez", "order-flow"]
---

# Setup Failed Auction (Subasta Fallida / Exceso en IB High/Low)

> **Categoría**: Reversión
> **Setup Base**: [[Template_Setup|Template Setup]]
> **Contexto**: Initial Balance (IB) — Rango primera hora (60m/30m)

---

## 1. Contexto Requerido (CZC - Pilar 1)

### Contexto de Mercado
- **Sesión**: NY (9:30-10:30 / 9:30-10:00 IB 30m)
- **IB Definido**: IBH (máximo) / IBL (mínimo) del rango
- **Tamaño IB**: Estrecho → Alta probabilidad de expansión / Amplio → Baja probabilidad

### Bias Macro
- **Bias Diario**: Contracorriente al breakout fallido
- **Confirmación**: Volumen y Delta en zona de rechazo

---

## 2. Zona de Interés (CZC - Pilar 2)

### Niveles Clave
| Nivel | Acción |
|---|---|
| **IBH (IB High)** | Resistencia si falla breakout alcista |
| **IBL (IB Low)** | Soporte si falla breakout bajista |
| **IBH30 / IBL30** | Versión 30m del IB (más sensible) |
| **VWAP RTH** | Confluencia adicional |

### Zona de Ejecución
- **Entrada**: Retest de **IBH/IBL** tras rechazo (failed auction)
- **Stop**: Debajo/encima del extremo de IB rechazado

---

## 3. Confirmación (CZC - Pilar 3)

### Tipos de Failed Auction
| Tipo | Descripción |
|---|---|
| **IB Breakout + Rejection** | Precio rompe IBH/IBL, no acepta, vuelve dentro rápido |
| **Exceso (Excess)** | Venta/Compra agresiva en extremo sin continuación |

### Evidencia Requerida
| Herramienta | Señal |
|---|---|
| **Big Trades** | Agresión opuesta entrando en extremo de IB |
| **CVD** | Divergencia en zona de IB (torciéndose) |
| **Delta Perfil** | Agresión concentrada contra breakout |
| **Footprint** | Contrapartes atrapadas en breakout fallido |

### Checklist
- [ ] **IB estrecho** (mayor probabilidad de expansión/failed auction)
- [ ] Precio interactúa con **IBH/IBL** (aceptación o rechazo)
- [ ] **Rechazo visible**: Precio vuelve dentro del IB en <5-10 min
- [ ] **Absorción** en extremo (agresión opuesta sin resultado)
- [ ] **Agresión opuesta** entrando posterior a rechazo

---

## 4. Ejecución

| Parámetro | Long (Failed Auction IBL) | Short (Failed Auction IBH) |
|---|---|---|
| **Entrada** | Retest IBL tras rechazo bajista | Retest IBH tras rechazo alcista |
| **Stop Loss** | Debajo del low de rechazo (IBL) | Encima del high de rechazo (IBH) |
| **Target 1 (R1)** | Centro del IB / POC | Centro del IB / POC |
| **Target 2 (R2)** | IBH opuesto / VAH | IBL opuesto / VAL |
| **R:R Mínimo** | 1:2 | 1:2 |

---

## 5. Invalidación
- Precio rompe y **acepta** fuera del IB con volumen y tiempo
- CVD confirma dirección del breakout
- No hay absorción en extremo de IB

---

## 6. Ejemplo Visual
![Failed Auction Setup](/99_ASSETS/curso/img_p0096_0134.png)

> **Estrategia favorita de Adrianus para NY**. Buscar **aceptación** (agresión + big trades + delta favorable + compras en footprint + ventas absorbidas) vs **rechazo** (poco volumen, compradores perdiendo fuerza, delta sin movimiento).

---

## Enlaces Relacionados
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Order_Flow/Bias_Zonas/Initial_Balance_IB|Initial Balance (IB)]] — Concepto base
- [[01_WIKI/Setups/Setup_IB_Breakout_Continuation|IB Breakout + Continuation]] — Setup opuesto
- [[01_WIKI/Order_Flow/Perfiles_Metricas/|Perfiles y Métricas]] — Confirmación técnica