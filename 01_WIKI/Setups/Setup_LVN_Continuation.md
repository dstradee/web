---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "LVN Continuation"
bias_dia: BULLISH
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "lvn", "continuation", "low-volume-node", "order-flow"]
---

# Setup LVN Continuation (Continuación en Low Volume Node)

> **Categoría**: Continuación
> **Setup Base**: [[Template_Setup|Template Setup]]
> **Contexto**: Tendencia clara, LVN como zona de paso (no reacción)

---

## 1. Contexto Requerido (CZC - Pilar 1)

### Contexto de Mercado
- **Perfil**: P (alcista) o b (bajista) — Tendencia definida
- **Estructura**: Precio moviéndose entre HVNs, cruzando LVNs
- **LVN**: No reacciona (precio lo cruza con agresión + volumen)

### Bias Macro
- **Bias Diario**: Direccional (alineado con tendencia)
- **Confirmación**: LVN "ineficiente" que precio acepta

---

## 2. Zona de Interés (CZC - Pilar 2)

### Niveles Clave
| Nivel | Acción |
|---|---|
| **LVN Cruzado** | Zona de continuación (no soporte/resistencia) |
| **HVN Destino** | Target principal (próximo HVN) |
| **HVN Origen** | Stop loss reference |

---

## 3. Confirmación (CZC - Pilar 3)

### Mecánica
![LVN Continuation](/99_ASSETS/curso/img_p0097_0136.png)

> **Lógica**: En tendencia, los LVN son **zonas de paso**, no de reacción. Precio los cruza con **agresión + volumen** hacia el siguiente HVN.

### Evidencia Requerida
| Herramienta | Señal |
|---|---|
| **Big Trades** | Agresión direccional cruzando LVN sin pausa |
| **CVD** | Slope fuerte consistente con tendencia |
| **Delta Perfil** | Agresión concentrada cruzando LVN |
| **Footprint** | Contrapartes atrapadas en LVN (absorben pero precio sigue) |

### Checklist
- [ ] Tendencia clara (Perfil P/b confirmado)
- [ ] Precio llega a **LVN** entre HVNs
- [ ] **No hay reacción** en LVN (precio acepta + cruza)
- [ ] **Agresión + Volumen** cruzando LVN
- [ ] **Retesteo** a LVN (opcional) con absorción → Entrada
- [ ] Entrada directa en pullback a LVN si hay absorción

---

## 4. Ejecución

| Parámetro | Long (Tendencia Alcista) | Short (Tendencia Bajista) |
|---|---|---|
| **Entrada** | Pullback a LVN cruzado con absorción | Pullback a LVN cruzado con absorción |
| **Stop Loss** | Debajo del LVN | Encima del LVN |
| **Target 1 (R1)** | HVN Destino (siguiente) | HVN Destino (siguiente) |
| **Target 2 (R2)** | Extensión perfil | Extensión perfil |
| **R:R Mínimo** | 1:2 | 1:2 |

---

## 5. Invalidación
- Precio rechaza en LVN (vuelve a HVN origen con fuerza)
- CVD diverge agresivamente
- Volumen se seca en LVN (no hay continuación)

---

## Enlaces Relacionados
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles de Volumen]] — HVN/LVN
- [[01_WIKI/Setups/Setup_ILVN_Reversal|ILVN Reversal]] — Setup opuesto (LVN reacciona)
- [[Template_Setup|Template Setup]] — Plantilla común