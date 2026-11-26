---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "Template_Setup"
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["template", "setup", "operativa", "modelo"]
---

# Template Setup — Plantilla Maestra

> **Uso**: Copiar → Rellenar → Ejecutar. **Todos los setups derivan de esto**.

---

## Estructura CZC Obligatoria

```mermaid
graph LR
    A[1. CONTEXTO<br/>Perfil, Bias, Estructura] --> B[2. ZONA<br/>VAH/VAL/POC/VWAP/IB/LVN]
    B --> C[3. CONFIRMACIÓN<br/>Absorción + Agresión + CVD]
    C --> D[EJECUCIÓN<br/>SL + Targets + Gestión]
    
    style A fill:#1A2230,color:#fff
    style B fill:#1A2230,color:#fff
    style C fill:#E06E47,color:#fff
    style D fill:#2ECC71,color:#fff
```

---

## 1. IDENTIFICACIÓN

| Campo | Valor |
|-------|-------|
| **Nombre** | [Breakout POC / Reversal Exhaustion / Pullback VWAP / etc.] |
| **Categoría** | [Reversión / Continuación / Opening Play] |
| **Activo** | [NQ / ES / MNQ / MES] |
| **Sesión** | [Londres / NY / Overlap] |

---

## 2. CONTEXTO REQUERIDO (CZC - Pilar 1)

### Perfil de Mercado
- [ ] **D** (Balanceado) → Range / Mean Reversion
- [ ] **P** (Alcista) → Compras en VAL
- [ ] **b** (Bajista) → Ventas en VAH
- [ ] **B** (Doble Dist.) → Reacción en LVN

### Bias Macro
- **Bias Diario**: BULLISH / BEARISH / NEUTRAL / RANGE
- **Enlace**: [[02_BIAS_MENTOR/Template_Bias_Diario|Bias Diario]]

### Condiciones Previas
| Factor | Estado |
|--------|--------|
| Volumen | [Alto / Medio / Bajo] |
| Volatilidad | [Alta / Media / Baja] |
| DXY/Bonos | [Favorable / Neutral / Adversa] |

---

## 3. ZONA DE INTERÉS (CZC - Pilar 2)

### Niveles Clave de la Sesión

| Nivel | Precio | Tipo |
|-------|--------|------|
| VAH | | [Soporte/Resistencia] |
| VAL | | [Soporte/Resistencia] |
| POC | | [Soporte/Resistencia] |
| IBH | | [Soporte/Resistencia] |
| IBL | | [Soporte/Resistencia] |
| VWAP RTH | | [Soporte/Resistencia] |
| VWAP ETH | | [Soporte/Resistencia] |
| VWAP Semanal | | [Soporte/Resistencia] |

### Zona de Ejecución
- **Precio Objetivo**: [Rango específico]
- **Tipo de Zona**: [VAH/VAL / HVN/LVN / IB / VWAP / Delta Defensivo / PDH/PDL]

---

## 4. CONFIRMACIÓN REQUERIDA (CZC - Pilar 3)

### Evidencia Order Flow Requerida

| Herramienta | Señal Requerida | Observación |
|-------------|-----------------|-------------|
| **Big Trades** | [ej: Agresión vendedora en VAH] | |
| **CVD** | [ej: Divergencia bajista] | |
| **Delta Perfil** | [ej: Agresión concentrada] | |
| **Footprint** | [ej: Compradores atrapados] | |
| **Bookmap** | [ej: Absorción visible] | |

### Checklist Confirmación
- [ ] **Absorción visible** (esfuerzo sin resultado)
- [ ] **Agresión posterior** a absorción
- [ ] **Divergencia CVD/Delta**
- [ ] **Big Trades** en zona
- [ ] **Volumen > promedio**

---

## 5. EJECUCIÓN

### Parámetros

| Parámetro | Valor |
|-----------|-------|
| **Entrada** | [Precio exacto o condición] |
| **Stop Loss** | [Fuera de zona de valor] |
| **Target 1 (R1)** | [POC / zona opuesta] |
| **Target 2 (R2)** | [VAH/VAL opuesto] |
| **Target 3 (R3)** | [Dejar correr / Trailing] |
| **R:R Mínimo** | [1:2 / 1:3] |
| **Tamaño** | [% capital o # contratos] |

### Gestión de Posición
- [ ] **Parcial en R1**: [Sí/No, %]
- [ ] **Trailing Stop**: [Activación + Distancia]
- [ ] **Time Stop**: [Si no se mueve en X min → Cerrar]
- [ ] **Invalidación**: [Condición que anula setup]

---

## 6. NOTA MENTAL
> **Recordatorio**: [Lección clave / Error a evitar / Insight mentor]

---

## 7. VALIDACIÓN POST-TRADE

| Métrica | Planificado | Real | Diferencia |
|---------|-------------|------|------------|
| R:R | | | |
| Pips/USD | | | |
| Cumplimiento Plan | | | |

---

## Enlaces Relacionados

- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Setups/Setup_Breakout_POC|Setup Breakout POC]] — Ejemplo
- [[01_WIKI/Setups/Setup_Reversal_Exhaustion|Setup Reversal Exhaustion]] — Ejemplo
- [[02_BIAS_MENTOR/Template_Bias_Diario|Template Bias Diario]] — Contexto