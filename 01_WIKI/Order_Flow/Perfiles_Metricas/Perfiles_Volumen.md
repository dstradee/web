---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["perfil-volumen", "vah", "val", "poc", "hvn", "lvn", "order-flow"]
---

# Perfiles de Volumen — La Estructura del Mercado

> **Sin perfil de volumen no hay Order Flow.** Es el mapa del terreno: dónde hay valor, dónde no.

---

## Value Area — El 70% que Importa

```mermaid
graph TD
    VAH[VAH<br/>Value Area High] -->|70% Vol| POC[POC<br/>Point of Control]
    POC -->|70% Vol| VAL[VAL<br/>Value Area Low]
    
    style VAH fill:#E06E47,color:#fff
    style VAL fill:#E06E47,color:#fff
    style POC fill:#fff,color:#151B26,stroke:#E06E47,stroke-width:2px
```

| Nivel | Definición | Función Operativa |
|-------|------------|-------------------|
| **VAH** | Límite sup. 70% vol. | Resistencia / Venta / Target Short |
| **VAL** | Límite inf. 70% vol. | Soporte / Compra / Target Long |
| **POC** | Precio con **máx. volumen** | Centro de gravedad / Magnet / Parcial |

> **POC = ÁREA**, no línea exacta. Es donde el mercado pasó más tiempo.

---

## HVN vs LVN — Nodos de Volumen

| Tipo | Volumen | Comportamiento | Operativa |
|------|---------|----------------|-----------|
| **HVN** (High Volume Node) | Alto | **S/R Débil** — Precio acepta, consolida | Evitar entradas / Target intermedio |
| **LVN** (Low Volume Node) | Bajo | **S/R Fuerte** — Precio evita, reacciona | **Entradas ideales** / Reacciones fuertes |

> **Lógica**: Precio consolida en HVN → crea volumen → LVN = "huecos" entre HVNs = ineficiencias.

---

## Tipología de Perfiles — Los 4 Regímenes

### 1. PERFIL D — Balanceado (Range)
**Bias: NEUTRAL**

| | |
|---|---|
| **Entrada** | Compra VAL / Venta VAH |
| **SL** | POC (parcial obligatorio) |
| **Target** | VAH/VAL opuesto |
| **Contexto** | 70-80% del tiempo |

### 2. PERFIL P — Alcista (Imbalance Comprador)
**Bias: ALCISTA**

| | |
|---|---|
| **Entrada** | Retest VAL + **Absorción + Agresión compradora** |
| **SL** | Debajo vendedores atrapados en VAL |
| **Target** | **> VAH** (extensión tendencia) |
| **Clave** | No compres ruptura → espera retest + absorción |

### 3. PERFIL b — Bajista (Imbalance Vendedor)
**Bias: BAJISTA**

| | |
|---|---|
| **Entrada** | Retest VAH + **Absorción + Agresión vendedora** |
| **SL** | Encima compradores atrapados en VAH |
| **Target** | **< VAL** (extensión tendencia) |
| **Clave** | No vendas ruptura → espera retest + absorción |

### 4. PERFIL B — Doble Distribución
**Bias: INDEFINIDO**

| Escenario | Operativa |
|-----------|-----------|
| Precio abajo → Sube a LVN | **Cortos** → Rellena ineficiencia → Vuelve a HVN bajo |
| Precio arriba → Baja a LVN | **Largos** → Rellena ineficiencia → Vuelve a HVN alto |

> **ILVN (Inverse LVN)**: Precio cruza LVN **sin reaccionar** + **acepta con agresión+volumen** → Ese LVN se vuelve **soporte/resistencia futura**.

---

## Resumen Operativo por Perfil

<table class="compare-table">
<tr><th>Perfil</th><th>Bias</th><th>Entrada</th><th>SL</th><th>Target</th></tr>
<tr><td class="neutral">D</td><td class="neutral">Neutral/Range</td><td>VAL compra / VAH venta</td><td>POC (parcial)</td><td>VAH/VAL opuesto</td></tr>
<tr><td class="bullish">P</td><td class="bullish">Alcista</td><td>Retest VAL + absorción</td><td>Debajo vendedores atrapados</td><td>> VAH</td></tr>
<tr><td class="bearish">b</td><td class="bearish">Bajista</td><td>Retest VAH + absorción</td><td>Encima compradores atrapados</td><td>< VAL</td></tr>
<tr><td class="neutral">B</td><td class="neutral">Indefinido</td><td>Reacción LVN / ILVN</td><td>Extremo LVN</td><td>HVN opuesto</td></tr>
</table>

---

## ILVN — Inverse Low Volume Node

```mermaid
graph LR
    A[Precio en HVN bajo] --> B[Sube a LVN]
    B -->|NO reacciona| C[Acepta con agresión+volumen]
    C --> D[Va a HVN alto]
    D --> E[LVN = ILVN<br/>Soporte futuro]
    
    style E fill:#E06E47,color:#fff
```

> **ILVN = LVN que no reacciona + acepta con agresión**. Si precio vuelve → espera absorción → continuación.

---

## Enlaces Relacionados

- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Determinar_Bias_Diario|Cómo Determinar Bias Diario]]
- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Marcar_Zonas|Cómo Marcar Zonas]]
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]]
- [[01_WIKI/Setups/Setup_Breakout_POC|Setup Breakout POC]]
- [[01_WIKI/Setups/Setup_ILVN_Reversal|ILVN Reversal]]