---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "VAH/VAL Reject + Absorption"
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "vah", "val", "rejection", "absorcion", "balanceado"]
---

# Setup VAH/VAL Reject + Absorption (Mercados Balanceados)

> **Categoría**: Reversión
> **Setup Base**: [[Template_Setup|Template Setup]]
> **Contexto**: **Perfil D (Balanceado)** — Modelo ideal para mercados en rango

---

## 1. Contexto Requerido (CZC - Pilar 1)

### Contexto de Mercado
- **Perfil**: D (Balanceado) — Consolidación clara
- **Bias**: NEUTRAL / RANGE
- **Estructura**: Precio oscilando entre VAH y VAL

### Bias Macro
- **Bias Diario**: NEUTRAL (rango)
- **Confirmación**: Volumen en zona, no tendencia

---

## 2. Zona de Interés (CZC - Pilar 2)

### Niveles Clave
| Nivel | Acción |
|---|---|
| **VAH** | Resistencia en mercado balanceado → Buscar **Reject + Absorption** para SHORT |
| **VAL** | Soporte en mercado balanceado → Buscar **Reject + Absorption** para LONG |
| **POC** | Centro del rango → Target parcial |

---

## 3. Confirmación (CZC - Pilar 3)

### Patrón: Reject + Absorption
![VAH/VAL Reject + Absorption](/99_ASSETS/curso/img_p0094_0131.png)

> **Adrianus**: "Este es el modelo de entrada ideal para mercados balanceados"

### Evidencia Requerida
| Herramienta | Señal en VAH (Short) | Señal en VAL (Long) |
|---|---|---|
| **Big Trades** | Ventas agresivas en VAH + absorción | Compras agresivas en VAL + absorción |
| **CVD** | Torciéndose bajista en VAH | Torciéndose alcista en VAL |
| **Delta Perfil** | Agresión vendedora concentrada en VAH | Agresión compradora concentrada en VAL |
| **Footprint** | Compradores atrapados en VAH (esfuerzo sin resultado) | Vendedores atrapados en VAL (esfuerzo sin resultado) |

### Checklist
- [ ] Perfil D confirmado (VAH/VAL claros, POC central)
- [ ] Precio en **VAH o VAL** (zona de valor extremo)
- [ ] **Reject**: Precio toca y rechaza (mecha/pinbar)
- [ ] **Absorción**: Agresión opuesta SIN movimiento de precio
- [ ] **Agresión direccional** entrando posterior a absorción
- [ ] **Entrada** en retesteo de agresión

---

## 4. Ejecución

| Parámetro | Short (VAH) | Long (VAL) |
|---|---|---|
| **Entrada** | Retesteo VAH tras absorción vendedora | Retesteo VAL tras absorción compradora |
| **Stop Loss** | Encima del high de rechazo/absorción | Debajo del low de rechazo/absorción |
| **Target 1 (R1)** | POC (parcial obligatorio) | POC (parcial obligatorio) |
| **Target 2 (R2)** | VAL | VAH |
| **R:R Mínimo** | 1:2 | 1:2 |

---

## 5. Invalidación
- Precio rompe y **acepta** fuera de VAH/VAL con volumen y tiempo
- CVD confirma dirección de ruptura
- No hay absorción en extremo (precio atraviesa sin resistencia)

---

## Enlaces Relacionados
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles de Volumen]] — Identificar Perfil D
- [[01_WIKI/Order_Flow/Bias_Zonas/Operar_Rangos|Operar Rangos]] — Setup base para rangos
- [[Template_Setup|Template Setup]] — Plantilla común