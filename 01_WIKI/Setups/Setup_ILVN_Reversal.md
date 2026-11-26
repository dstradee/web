---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "ILVN Reversal"
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "ilvn", "reversal", "lvn", "inverse", "order-flow"]
---

# Setup ILVN Reversal (Inverse Low Volume Node)

> **Categoría**: Reversión
> **Setup Base**: [[Template_Setup|Template Setup]]
> **Contexto**: **Perfil B (Doble Distribución)** — LVN que no reacciona y se vuelve soporte/resistencia

---

## 1. Contexto Requerido (CZC - Pilar 1)

### Contexto de Mercado
- **Perfil**: B (Doble distribución) — Dos HVNs separados por LVN
- **Estructura**: Precio viene de un HVN, llega a LVN intermedio
- **Fase**: Transición entre zonas de valor

### Bias Macro
- **Bias Diario**: Contracorriente al movimiento hacia el LVN
- **Señal**: LVN que **no reacciona** → Se convierte en ILVN

---

## 2. Zona de Interés (CZC - Pilar 2)

### Niveles Clave
| Nivel | Acción |
|---|---|
| **LVN (se vuelve ILVN)** | Zona de reversión — Precio aceptó valor con agresión |
| **HVN Origen** | Target de continuación |
| **HVN Destino** | Target final |

---

## 3. Confirmación (CZC - Pilar 3)

### Mecánica del ILVN
![ILVN Reversal](/99_ASSETS/curso/img_p0095_0132.png)

> **Concepto**: Precio viene de abajo, llega a LVN, **no reacciona**, **acepta valor con agresividad y volumen** → Va hacia HVN donde había consolidación previa.

### Transformación LVN → ILVN
1. Precio en HVN bajo (consolidación)
2. Sube a LVN (zona de poco volumen)
3. **NO reacciona** (no hay rechazo inmediato esperado en LVN)
4. **Acepta valor** con **agresividad + volumen** → Continúa a HVN alto
5. Ese LVN se convierte en **ILVN (Inverse LVN)** = **Soporte futuro**
6. Si precio vuelve a ese LVN → **Esperar absorción → Entrar continuación**

### Evidencia Requerida
| Herramienta | Señal |
|---|---|
| **Big Trades** | Agresión direccional cruzando LVN sin pausa |
| **CVD** | Slope fuerte en dirección de movimiento |
| **Delta Perfil** | Agresión concentrada cruzando el LVN |
| **Footprint** | Trampa de contrapartes en LVN (absorben pero precio sigue) |

### Checklist
- [ ] Perfil B confirmado (2 HVNs + LVN central)
- [ ] Precio llega a LVN desde HVN
- [ ] **No hay rechazo** en LVN (precio acepta)
- [ ] **Agresión + Volumen** cruzando LVN
- [ ] LVN se valida como **ILVN** (soporte/resistencia futura)
- [ ] **Retesteo a ILVN** con absorción → Entrada

---

## 4. Ejecución

| Parámetro | Long (ILVN Soporte) | Short (ILVN Resistencia) |
|---|---|---|
| **Entrada** | Retesteo ILVN (ex-LVN) con absorción compradora | Retesteo ILVN (ex-LVN) con absorción vendedora |
| **Stop Loss** | Debajo del ILVN | Encima del ILVN |
| **Target 1 (R1)** | HVN origen | HVN origen |
| **Target 2 (R2)** | HVN destino (alto) | HVN destino (bajo) |
| **R:R Mínimo** | 1:2 | 1:2 |

---

## 5. Invalidación
- Precio rompe ILNV con volumen y no retorna
- CVD diverge agresivamente
- No hay absorción en retesteo

---

## Enlaces Relacionados
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles de Volumen]] — Perfil B y ILVN
- [[Template_Setup|Template Setup]] — Plantilla común