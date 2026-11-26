---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["liquidez", "order-flow", "market-makers", "fundamentos"]
---

# Qué es la Liquidez — De Verdad

> **Liquidez ≠ Solo stops de retail.** Es **todo lugar donde hay compradores y vendedores dispuestos a operar**.

---

## Market Makers — Los Proveedores de Liquidez

> **Proveen liquidez ↔ Ganan el spread.**

```mermaid
graph LR
    A[Market Maker] -->|Órdenes límite<br/>BID / ASK| B[Libro de Órdenes]
    C[Trader Agresivo] -->|Orden a mercado<br/>Compra/Vende| B
    B -->|Ejecuta| D[Spread = Ganancia MM]
    
    style A fill:#1A2230,color:#fff
    style C fill:#E06E47,color:#fff
    style B fill:#151B26,color:#fff,stroke:#E06E47
```

### Cómo Funciona el Spread

| Acción | Qué Ocurre |
|--------|------------|
| Trader vende 16 contratos a mercado | Consume BIDs: 5+3+6+12 = 26 disponibles |
| Ejecución real | 5@6006 + 3@6005 + 6@6002 + 2@6000 = **precio medio 6001** |
| **Resultado** | Trader **paga el spread** (diferencia BID/ASK) |

| Nivel | Color | Qué Es |
|-------|-------|--------|
| **Mejor BID** | <span class="tag-bid">BID</span> | Mejor precio de compra (liquidez compradora) |
| **Mejor ASK** | <span class="tag-ask">ASK</span> | Mejor precio de venta (liquidez vendedora) |

---

## Cuando la Liquidez Desaparece

```mermaid
graph TD
    A[Noticia / Evento] --> B[MMs retiran órdenes<br/>para no perder]
    B --> C[Libro VACÍO<br/>Sin BIDs ni ASKs]
    C --> D[Agresión ALTA<br/>Muchos a mercado]
    D --> E[MOVIMIENTO<br/>EXPLOSIVO]
    
    style E fill:#E06E47,color:#fff
```

> **Fórmula explosiva**: `Libro vacío` + `Agresión masiva` = **Gap / Move violento**

---

## Los Stops Son Liquidez

> **SL = Orden a mercado** (no límite). Al activarse, **buscan liquidez en el libro actual**.

| Tipo Orden | Naturaleza | Busca Liquidez En |
|------------|------------|-------------------|
| Límite | Pasiva | Libro (espera) |
| **Mercado / SL** | **Agresiva** | **Libro actual (inmediato)** |

> Por eso el precio **siempre busca la liquidez más cercana**. Los stops activados = combustible para el siguiente movimiento.

---

## Resumen Visual

<table class="compare-table">
<tr><th>Concepto</th><th>Qué Es</th><th>Dónde Verlo</th></tr>
<tr><td>Liquidez</td><td>Compradores + Vendedores interesados</td><td>Bookmap Heatmap / DOM</td></tr>
<tr><td>Market Makers</td><td>Proveen liquidez / Ganan spread</td><td>Bookmap / DOM (órdenes pasivas)</td></tr>
<tr><td>Spread</td><td>Costo de entrada agresiva</td><td>BID-ASK en DOM</td></tr>
<tr><td>SL = Orden mercado</td><td>Combustible para siguiente move</td><td>Footprint / T&S</td></tr>
<tr><td>Libro vacío + Agresión</td><td>Move explosivo</td><td>Bookmap / Footprint</td></tr>
</table>

---

## Enlaces Relacionados

- [[Auction_Market_Theory]] — Contexto teórico
- [[Absorcion_Agotamiento]] — Cómo se consume la liquidez
- [[01_WIKI/Order_Flow/Herramientas/Bookmap|Bookmap]] — Visualización del libro
- [[01_WIKI/Order_Flow/Herramientas/Footprint_Charts|Footprint Charts]] — Liquidez tick a tick