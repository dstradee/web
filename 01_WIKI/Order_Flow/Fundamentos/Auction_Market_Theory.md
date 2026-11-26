---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["auction-market-theory", "order-flow", "fundamentos", "profile-volume"]
---

# Auction Market Theory

El mercado es una **subasta continua**, no un algoritmo ni niveles estáticos. Adrianus la llama **Teoría del Precio Justo**: el precio se mueve hasta que compradores y vendedores acuerdan un valor justo.

> **CONCEPTO CLAVE**: El precio oscila entre **ACEPTACIÓN** (valida nuevo precio) y **RECHAZO** (vuelve al valor).

---

## Balance vs Imbalance — Los Dos Regímenes

```mermaid
graph LR
    A[PRECIO] -->|70-80% tiempo| B[BALANCE<br/>Consolidación<br/>Rango VAH-VAL]
    A -->|20-30% tiempo| C[IMBALANCE<br/>Expansión/Tendencia<br/>Rotura VAH/VAL]
    B -.->|Rotura con volumen| C
    C -.->|Agotamiento| B
```

| Régimen | Tiempo | Qué Ocurre | Operativa |
|---------|--------|------------|-----------|
| **BALANCE** | 70-80% | Precio rebota VAH ↔ VAL<br/>70% vol. en zona media | **Responsive**: Compra VAL, Vende VAH |
| **IMBALANCE** | 20-30% | Rotura VAH/VAL con volumen<br/>Aceptación de nuevos precios | **Initiative**: Sigue dirección con OF |

> **REGLA CLAVE**: El precio **busca constantemente el balance**. Capitaliza ambos regímenes.

---

## Perfil de Volumen — La Estructura del Balance

### Zona de Valor (70% del volumen)

```mermaid
graph TD
    VAH[VAH<br/>Value Area High] -->|Límite sup.| POC[POC<br/>Point of Control<br/>Máx. volumen]
    POC -->|Límite inf.| VAL[VAL<br/>Value Area Low]
    style VAH fill:#E06E47,color:#fff
    style VAL fill:#E06E47,color:#fff
    style POC fill:#fff,color:#151B26,stroke:#E06E47
```

| Nivel | Definición | Función |
|-------|------------|---------|
| **VAH** | Límite superior 70% vol. | Resistencia natural / Venta |
| **VAL** | Límite inferior 70% vol. | Soporte natural / Compra |
| **POC** | Precio con máx. volumen | Centro de gravedad / Magnet |

### Lógica de Reacción

| Escenario | Qué Ocurre | Acción |
|-----------|------------|--------|
| Precio en VAH/VAL | Rebota → **Rechazo** | Mean Reversion → Vuelve al POC |
| Rotura VAH/VAL + Volumen | Acepta nuevos precios → **Aceptación** | Continuación → Sigue dirección |

---

## Dos Escenarios al Salir de Valor

<div class="step-seq">

<div class="step-item">
<div class="step-num">1</div>
<div class="step-txt"><strong>RECHAZO (Mean Reversion)</strong> — El mercado considera injusto el nuevo precio. El precio vuelve a la zona de valor (VAH/VAL/POC).</div>
</div>

<div class="step-item">
<div class="step-num">2</div>
<div class="step-txt"><strong>ACEPTACIÓN (Continuación)</strong> — El mercado valida los nuevos precios. Fase de imbalance → tendencia direccional.</div>
</div>

</div>

---

## Tipos de Participantes

<table class="compare-table">
<tr><th>Responsive Traders</th><th>Initiative Traders</th></tr>
<tr><td class="bullish">Compran en VAL, Venden en VAH</td><td class="bearish">Entran agresivamente</td></tr>
<tr><td class="bullish">Capitalizan rangos</td><td class="bearish">Mueven el mercado realmente</td></tr>
<tr><td class="bullish">Reactivos</td><td class="bearish">Direccionales</td></tr>
</table>

---

## AMT + Order Flow = Sistema Completo

| Herramienta | Función |
|-------------|---------|
| **AMT / Perfil Volumen** | **CONTEXTO** — ¿Balance o Imbalance? ¿Dónde están VAH/VAL/POC? |
| **Order Flow (OF)** | **TIMING + EJECUCIÓN** — Absorción, CVD, Big Trades, Delta, Footprint |

---

## Enlaces Relacionados

- [[Que_Es_Liquidez]] — Base de liquidez del mercado
- [[Absorcion_Agotamiento]] — Mecánicas de reversión
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles de Volumen]] — Aplicación práctica
- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Determinar_Bias_Diario|Cómo Determinar Bias Diario]] — Uso de AMT para bias