---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "IB Reject + Absorption"
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "ib", "initial-balance", "rejection", "absorption", "ny-session"]
---

# Setup IB Reject + Absorption (Rechazo en Initial Balance)

> **Categoría**: Reversión
> **Setup Base**: [[Template_Setup|Template Setup]]
> **Contexto**: **Initial Balance (IB)** — Rango primera hora (60m/30m) — **Estrategia favorita de Adrianus para NY**

---

## 1. Contexto Requerido (CZC - Pilar 1)

### Contexto de Mercado
- **Sesión**: NY (9:30-10:30 o 9:30-10:00 IB 30m)
- **IB Definido**: IBH / IBL (máx/mín primera hora)
- **Tamaño IB**: Evaluar (Estrecho → Breakout | Amplio → Rejection)

### Bias Macro
- **Bias Diario**: Contracorriente al toque de IBH/IBL
- **Confirmación**: Rechazo visible en IBH/IBL

---

## 2. Zona de Interés (CZC - Pilar 2)

### Niveles Clave
| Nivel | Acción |
|---|---|
| **IBH** | Resistencia si rechazo → Short (Reject + Absorption) |
| **IBL** | Soporte si rechazo → Long (Reject + Absorption) |
| **IBH30 / IBL30** | Versión 30m más sensible |

---

## 3. Confirmación (CZC - Pilar 3)

### Mecánica del Rechazo
![IB Reject + Absorption](/99_ASSETS/curso/img_p0096_0134.png)

> **Adrianus**: Buscar **Rechazo** (no aceptación) en IBH/IBL

### Escenarios en IBH (Short)
| Escenario | Qué Buscar | Acción |
|---|---|---|
| **Rechazo** | Poco volumen + Compradores perdiendo fuerza + Delta + sin movimiento/desaceleración | **Ventas** (Rejection) |

### Escenarios en IBL (Long) — Espejo
| Escenario | Qué Buscar | Acción |
|---|---|---|
| **Rechazo** | Poco volumen + Vendedores perdiendo fuerza + Delta - sin movimiento | **Compras** (Rejection) |

### Evidencia Requerida (Rechazo)
| Herramienta | Señal |
|---|---|
| **Big Trades** | Agresión opuesta entrando en IBH/IBL |
| **CVD** | Torciéndose contra el toque (divergencia) |
| **Delta Perfil** | Agresión concentrada opuesta en IBH/IBL |
| **Footprint** | Contrapartes atrapadas en extremo IB |

### Checklist
- [ ] IB definido (60m o 30m) + Tamaño evaluado
- [ ] Precio en **IBH o IBL** (interacción clara)
- [ ] **Rechazo visible**: Precio vuelve dentro del IB rápido
- [ ] **Absorción** en extremo (agresión opuesta sin resultado)
- [ ] **Agresión opuesta** entrando posterior a absorción
- [ ] **Retesteo** a agresión → Entrada

---

## 4. Ejecución

| Parámetro | Long (Rechazo IBL) | Short (Rechazo IBH) |
|---|---|---|
| **Entrada** | Retesteo IBL tras absorción compradora | Retesteo IBH tras absorción vendedora |
| **Stop Loss** | Debajo del low de absorción | Encima del high de absorción |
| **Target 1 (R1)** | Centro del IB / POC | Centro del IB / POC |
| **Target 2 (R2)** | IBH opuesto / VAH | IBL opuesto / VAL |
| **R:R Mínimo** | 1:2 | 1:2 |

---

## 5. Invalidación
- Precio rompe IBH/IBL y **acepta** fuera con volumen + tiempo (5-10 min)
- CVD confirma dirección de ruptura
- No hay absorción en extremo IB

---

## Enlaces Relacionados
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Order_Flow/Bias_Zonas/Initial_Balance_IB|Initial Balance (IB)]] — Concepto base
- [[01_WIKI/Setups/Setup_IB_Breakout_Continuation|IB Breakout + Continuation]] — Setup opuesto
- [[Template_Setup|Template Setup]] — Plantilla común