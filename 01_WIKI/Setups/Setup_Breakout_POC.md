---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "Breakout POC"
bias_dia: BULLISH
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "breakout", "poc", "continuacion", "order-flow"]
---

# Setup Breakout POC — Ruptura POC + Retest + Absorción

> **Categoría**: Continuación  
> **Base**: [[Template_Setup|Template Setup]]  
> **Contexto**: Perfil **P** (longs) / **b** (shorts) — Imbalance direccional claro

---

## CZC en un Vistazo

| Pilar | Requisito |
|-------|-----------|
| **Contexto** | Perfil P (long) / b (short) — Bias direccional |
| **Zona** | POC roto → Retest como S/R |
| **Confirmación** | Absorción en retest + Agresión direccional |

---

## Flujo del Setup

```mermaid
graph TD
    A[Perfil P/b confirmado] --> B[Precio rompe POC<br/>con VOLUMEN + TIEMPO]
    B --> C[Aceptación nuevos precios<br/>5-10 min con volumen]
    C --> D[Retest POC roto<br/>como S/R]
    D --> E[Absorción en retest<br/>Agresión opuesta SIN resultado]
    E --> F[Agresión direccional entra<br/>→ ENTRADA]
    F --> G[Target: VAH/VAL opuesto<br/>Extension perfil]
    
    style B fill:#E06E47,color:#fff
    style E fill:#E06E47,color:#fff
    style G fill:#2ECC71,color:#fff
```

---

## Parámetros de Ejecución

| Parámetro | **Long (Perfil P)** | **Short (Perfil b)** |
|-----------|---------------------|----------------------|
| **Entrada** | Retest POC roto = soporte | Retest POC roto = resistencia |
| **Stop Loss** | Debajo POC roto | Encima POC roto |
| **Target 1 (R1)** | VAH / zona opuesta | VAL / zona opuesta |
| **Target 2 (R2)** | VAH 3M / Extensión | VAL 3M / Extensión |
| **R:R Mínimo** | 1:2 | 1:2 |

---

## Checklist de Entrada (Todos Obligatorios)

- [ ] **Perfil P/b** confirmado (bias direccional)
- [ ] **Ruptura POC** con volumen + tiempo (5-10 min)
- [ ] **Aceptación** → Volumen en nuevos precios
- [ ] **Retest** al POC roto (ahora S/R)
- [ ] **Absorción** en retest (agresión opuesta sin movimiento)
- [ ] **Agresión direccional** entra en retest

> **Si falta 1 → NO ENTRAR**

---

## Invalidación (Salida Inmediata)

- Precio cruza de nuevo POC roto **con volumen**
- CVD se invierte agresivamente
- No hay absorción en retest (precio atraviesa)

---

## Ejemplo Visual
![Breakout POC Setup](/99_ASSETS/curso/img_p0096_0135.png)

> **Funciona mejor**: Mercado viene de perfil P/b claro + aceptación de nuevos precios con volumen.

---

## Enlaces Relacionados

- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[Template_Setup|Template Setup]] — Plantilla base
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles de Volumen]] — Identificar P/b
- [[01_WIKI/Order_Flow/Perfiles_Metricas/CVD_Divergencias_Absorciones|CVD Divergencias]] — Confirmación