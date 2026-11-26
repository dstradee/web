---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "Reversal Exhaustion"
bias_dia: BEARISH
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "reversal", "exhaustion", "absorcion", "order-flow"]
---

# Setup Reversal Exhaustion — Agotamiento + Absorción en Extremos

> **Categoría**: Reversión  
> **Base**: [[Template_Setup|Template Setup]]  
> **Contexto**: Tendencia (imbalance) con signos de agotamiento  
> **Modelo favorito Adrianus** — "El más simple que mejor funciona"

---

## CZC en un Vistazo

| Pilar | Requisito |
|-------|-----------|
| **Contexto** | Tendencia madura (P/b extendido) + Volumen/Delta decrecientes |
| **Zona** | Extremo tendencia (High/Low) + VWAP/HVN/LVN/FVG |
| **Confirmación** | Agotamiento + Absorción + Agresión opuesta |

---

## Flujo del Setup

```mermaid
graph TD
    A[Tendencia clara<br/>Impulso maduro] --> B[Volumen/Delta<br/>EMPIEZAN A CAER]
    B --> C[Precio hace HH/LL<br/>PERO CVD Diverge]
    C --> D[Extremo tendencia<br/>Agotamiento confirmado]
    D --> E[Absorción en extremo<br/>Agresión opuesta SIN resultado]
    E --> F[Agresión OPUESTA entra<br/>→ ENTRADA REVERSAL]
    F --> G[Target: VWAP/POC/VA<br/>Extensión contracorriente]
    
    style B fill:#F39C12,color:#fff
    style D fill:#E06E47,color:#fff
    style F fill:#E06E47,color:#fff
    style G fill:#2ECC71,color:#fff
```

---

## Señales de Agotamiento (Todas Requeridas)

| Señal | Qué Ver en Order Flow |
|-------|----------------------|
| **Volumen decreciente** | Precio avanza, volumen cae |
| **Delta perdiendo fuerza** | Delta + pero precio no acelera |
| **Divergencia CVD** | CVD hace HH/LL, precio NO |
| **Absorción en extremo** | Agresión opuesta SIN movimiento |

---

## Checklist de Entrada (Todos Obligatorios)

- [ ] **Tendencia clara** con volumen decreciente
- [ ] **Divergencia CVD** (Precio HH → CVD LH / Precio LL → CVD HL)
- [ ] **Absorción** en extremo (agresión opuesta sin movimiento)
- [ ] **Agresión opuesta** entra POST absorción
- [ ] **Confluencia** con VWAP / HVN / LVN / FVG

> **Modelo Adrianus**: "Muchos compradores (Big Trades) + Delta sin resultado → Agresión vendedora entra → A+ para shorts"

---

## Parámetros de Ejecución

| Parámetro | **Long (Exhaustión Bajista)** | **Short (Exhaustión Alcista)** |
|-----------|-------------------------------|--------------------------------|
| **Entrada** | Retest low + absorción compradora | Retest high + absorción vendedora |
| **Stop Loss** | Debajo low agotamiento | Encima high agotamiento |
| **Target 1 (R1)** | VWAP / POC / Zona valor | VWAP / POC / Zona valor |
| **Target 2 (R2)** | VAH / Zona opuesta | VAL / Zona opuesta |
| **R:R Mínimo** | 1:2 | 1:2 |

---

## Invalidación (Salida Inmediata)

- Precio rompe extremo agotamiento **con volumen**
- CVD confirma continuación tendencia
- No hay absorción en zona de agotamiento

---

## Ejemplo Visual
![Reversal Exhaustion Setup](/99_ASSETS/curso/img_p0093_0127.png)

> **Setup favorito Adrianus**: "Muchos compradores + Delta sin resultado → Agresión vendedora entra → A+ para ventas."

---

## Enlaces Relacionados

- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Order_Flow/Fundamentos/Absorcion_Agotamiento|Absorción y Agotamiento]] — Concepto base
- [[01_WIKI/Order_Flow/Perfiles_Metricas/CVD_Divergencias_Absorciones|CVD Divergencias]] — Confirmación
- [[01_WIKI/Setups/Setup_VWAP_Reject_Reclaim|VWAP Reject/Reclaim]] — Setup relacionado