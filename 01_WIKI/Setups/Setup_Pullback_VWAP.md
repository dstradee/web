---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "Pullback VWAP"
bias_dia: BULLISH
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "pullback", "vwap", "continuacion", "order-flow"]
---

# Setup Pullback VWAP (Retroceso al VWAP con Delta Favorable)

> **Categoría**: Continuación
> **Setup Base**: [[Template_Setup|Template Setup]]
> **Contexto**: Tendencia clara, VWAP como zona de valor dinámico

---

## 1. Contexto Requerido (CZC - Pilar 1)

### Contexto de Mercado
- **Perfil**: P (alcista) o b (bajista) — Imbalance direccional
- **Tendencia**: Establecida con volumen y Delta favorable
- **VWAP**: RTH (sesión NY) como referencia principal

### Bias Macro
- **Bias Diario**: Alineado con la tendencia (BULLISH en P, BEARISH en b)
- **Confirmación**: Volumen > promedio, Delta consistente con tendencia

---

## 2. Zona de Interés (CZC - Pilar 2)

### Niveles Clave
| Nivel | Acción |
|---|---|
| **VWAP RTH** | Zona principal de entrada — pullback a valor justo |
| **VWAP ETH** | Referencia secundaria si Londres expandió |
| **VWAP Semanal** | Confluencia adicional en días de tendencia fuerte |
| **VAL/VAH** | Zona opuesta como target |

### Zona de Ejecución
- **Entrada**: Retest del **VWAP** con **Delta favorable** y **CVD slope** a favor
- **Stop**: Debajo/encima del VWAP (zona de invalidación)

---

## 3. Confirmación (CZC - Pilar 3)

### Evidencia Requerida
| Herramienta | Señal |
|---|---|
| **Big Trades** | Agresión direccional en VWAP + absorción de contrapartes |
| **CVD** | Slope consistente con tendencia, sin divergencias |
| **Delta Perfil** | Agresión entrando en VWAP |
| **Footprint** | Trampa de contrapartes en VWAP (esfuerzo sin resultado) |

### Checklist
- [ ] Tendencia clara con **volumen y Delta consistentes**
- [ ] **Pullback al VWAP** (precio visita, no rompe agresivamente)
- [ ] **Absorción** en VWAP (contrapartes atrapadas)
- [ ] **Agresión direccional** entrando en el retest
- [ ] **CVD slope** favorable (no divergencia)

---

## 4. Ejecución

| Parámetro | Long (Perfil P) | Short (Perfil b) |
|---|---|---|
| **Entrada** | Retest VWAP RTH como soporte | Retest VWAP RTH como resistencia |
| **Stop Loss** | Debajo del VWAP (zona low del pullback) | Encima del VWAP (zona high del pullback) |
| **Target 1 (R1)** | VAH / high previo | VAL / low previo |
| **Target 2 (R2)** | VAH 3M / extensión | VAL 3M / extensión |
| **R:R Mínimo** | 1:2 | 1:2 |

---

## 5. Invalidación
- Precio rompe VWAP con volumen y agresión opuesta
- CVD diverge agresivamente
- No hay absorción en VWAP (precio atraviesa sin resistencia)

---

## 6. Ejemplo Visual
![Pullback VWAP Setup](/99_ASSETS/curso/img_p0069_0096.png)

> **Setup favorito de Adrianus**: VWAP + VAL + Absorción = "pedazo de setup". Funciona especialmente bien en SP500, menos en Nasdaq.

---

## Enlaces Relacionados
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Order_Flow/Perfiles_Metricas/VWAP|VWAP]] — Referencia institucional
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles de Volumen]] — Contexto de perfil
- [[01_WIKI/Setups/Setup_VWAP_Reject_Reclaim|VWAP Reject/Reclaim]] — Setup de reversión relacionado