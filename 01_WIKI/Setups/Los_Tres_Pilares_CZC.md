---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["czc", "contexto", "zona", "confirmacion", "setups"]
---

# CZC — Los 3 Pilares Obligatorios

> **REGLA DE ORO**: **Contexto + Zona + Confirmación = Trade A+**  
> Sin los 3 → **NO OPERES**.

---

## CZC en un Vistazo

```mermaid
graph TD
    A[CONTEXTO<br/>¿Qué hace el mercado?] --> B[ZONA<br/>¿Dónde espero reacción?]
    B --> C[CONFIRMACIÓN<br/>¿Evidencia OF valida?]
    C --> D[TRADE A+<br/>Ejecutar con disciplina]
    
    style A fill:#1A2230,color:#fff
    style B fill:#1A2230,color:#fff
    style C fill:#E06E47,color:#fff
    style D fill:#2ECC71,color:#fff
```

---

## 1. CONTEXTO — ¿Qué Hace el Mercado?

| Contexto | Perfil | Bias | Operativa |
|----------|--------|------|-----------|
| **Balanceado** | D | NEUTRAL / RANGE | Range: Compra VAL, Venta VAH |
| **Alcista** | P | ALCISTA | Compras en retest VAL |
| **Bajista** | b | BAJISTA | Ventas en retest VAH |
| **Doble Dist.** | B | INDEFINIDO | Reacción en LVN / ILVN |

### Checklist Contexto
- [ ] Perfil día anterior (D / P / b / B)
- [ ] Perfil compuesto 3M-10D
- [ ] Estructura precio (HH/HL/LH/LL)
- [ ] Correlaciones macro (DXY, Bonos, Commodities)

> **Pregunta clave**: ¿Balance o Imbalance? ¿Bias macro alineado?

---

## 2. ZONA — Dónde Espero Reacción

### Jerarquía de Zonas (Orden de Importancia)

| Prioridad | Zona | Tipo |
|-----------|------|------|
| **1** | **VAH / VAL** | Límites 70% valor |
| **2** | **HVN / LVN** | Nodos volumen |
| **3** | **IB** (60m/30m) | Rango primera hora |
| **4** | **VWAP** | RTH / ETH / Semanal |
| **5** | **Delta Defensivo** | Nivel absorción previa |
| **6** | **PDH / PDL** | High/Low día anterior |
| **7** | **PWH / PWL** | High/Low semana anterior |
| **8** | **ONH / ONL** | Overnight High/Low |

> **Regla**: POC/VAH/VAL son **ZONAS**, no líneas exactas.

---

## 3. CONFIRMACIÓN — Evidencia Order Flow

### Herramientas por Prioridad

| Herramienta | Qué Valida |
|-------------|------------|
| **Big Trades** | Órdenes grandes en zona |
| **CVD** | Divergencias / Absorciones |
| **Delta Perfil** | Agresión por nivel (sesión) |
| **Footprint** | Bid/Ask/Delta/Vol tick a tick |
| **Bookmap** | Heatmap absorción tiempo real |

### Qué Buscar — Tabla de Confirmación

<table class="compare-table">
<tr><th>Confirmación</th><th>Señal Visual</th></tr>
<tr><td><strong>Absorción</strong></td><td>Esfuerzo sin resultado (Delta opuesto a precio)</td></tr>
<tr><td><strong>Agresión</strong></td><td>Big Trades entrando POST absorción</td></tr>
<tr><td><strong>Divergencia CVD</strong></td><td>CVD sube, precio baja (o viceversa)</td></tr>
<tr><td><strong>Delta Perfil</strong></td><td>Agresión concentrada en nivel específico</td></tr>
</table>

---

## Fórmula CZC Aplicada — Ejemplo

**Setup**: VAH Reject + Absorption (Mercado Balanceado)

| Pilar | Aplicación |
|-------|------------|
| **Contexto** | Perfil D (balanceado), bias NEUTRAL/RANGE |
| **Zona** | VAH perfil volumen día anterior |
| **Confirmación** | Agresión vendedora absorbida en VAH + CVD divergencia bajista + Big Trades vendiendo |

---

## Checklist Rápido Pre-Entrada

- [ ] **Contexto**: ¿Balance/Imbalance? ¿Bias alineado?
- [ ] **Zona**: ¿Precio en VAH/VAL/POC/VWAP/IB/LVN/HVN?
- [ ] **Confirmación**: ¿Absorción + Agresión? ¿Big Trades? ¿CVD? ¿Footprint?
- [ ] **SL**: ¿Fuera de zona de valor?
- [ ] **R:R**: ¿Mínimo 1:2?

> **Si falta 1 pilar → NO OPERES.**

---

## Enlaces Relacionados

- [[01_WIKI/Setups/Template_Setup|Template Setup]] — Plantilla operativa
- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Determinar_Bias_Diario|Cómo Determinar Bias]] — Contexto
- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Marcar_Zonas|Cómo Marcar Zonas]] — Zonas
- [[01_WIKI/Order_Flow/Perfiles_Metricas/|Perfiles y Métricas]] — Confirmación