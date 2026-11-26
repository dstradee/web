---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["absorcion", "agotamiento", "order-flow", "reversal"]
---

# Absorción y Agotamiento — Core del Order Flow

> **Entender esto = Entender Order Flow.** Esfuerzo sin resultado = Reversal inminente.

---

## Absorción — Esfuerzo Sin Resultado

### Absorción de Compradores (Vendedores Pasivos Absorben)

```mermaid
graph LR
    A[Agresión COMPRADORA<br/>Muchos market buys] --> B[Precio NO SUBE]
    C[Vendedores PASIVOS<br/>(Market Makers)] -.->|Absorben todo| B
    B --> D[Señal: REVERSAL BAJISTA<br/>al entrar agresión vendedora]
    
    style A fill:#E06E47,color:#fff
    style C fill:#2ECC71,color:#fff
    style D fill:#E06E47,color:#fff
```

| Señal Visual | Qué Significa |
|--------------|---------------|
| **Muchas compras** (Delta +, Big Trades verdes) | Agresión compradora |
| **Precio NO sube** (plano/baja) | **Absorción** por vendedores pasivos |
| **Resultado** | Compradores atrapados → Reversal bajista inminente |

### Absorción de Vendedores (Compradores Pasivos Absorben)

```mermaid
graph LR
    A[Agresión VENDEDORA<br/>Muchos market sells] --> B[Precio NO BAJA]
    C[Compradores PASIVOS<br/>(Market Makers)] -.->|Absorben todo| B
    B --> D[Señal: REVERSAL ALCISTA<br/>al entrar agresión compradora]
    
    style A fill:#3B82F6,color:#fff
    style C fill:#E06E47,color:#fff
    style D fill:#3B82F6,color:#fff
```

| Qué Ver en Bookmap/Footprint | Interpretación |
|------------------------------|----------------|
| Big Trades rojos (ventas) masivos | Agresión vendedora |
| Precio plano / rebota | **Absorción** por compradores pasivos |
| Agresión compradora entra luego | **Confirmación** → Long |

---

## Regla de Oro

> **Esfuerzo (Delta/Volumen) vs Resultado (Precio)**  
> **Mucho esfuerzo + Poco resultado = ABSORCIÓN = REVERSAL**

<div class="key-rule">
Marca puntos de interés. Solo opera cuando **precio + señal OF coinciden** en tu zona.
</div>

---

## Agotamiento — Tendencia Perdiendo Fuerza

> El agotamiento aparece en **tendencias definidas** que empiezan a debilitarse.

### Señales de Agotamiento

| Señal | Qué Ver en Order Flow |
|-------|----------------------|
| **Volumen decreciente** | Precio avanza pero volumen cae |
| **Delta perdiendo fuerza** | Delta + pero precio no acelera |
| **Divergencia CVD** | CVD hace máximos, precio no |
| **Big Trades absorción** | Esfuerzo sin resultado en extremos |

```mermaid
graph TD
    A[Tendencia clara<br/>Impulso fuerte] --> B[Volumen/Delta<br/>empiezan a caer]
    B --> C[Precio sigue pero<br/>sin convicción]
    C --> D[Agotamiento<br/>confirmado]
    D --> E[Buscar ABSORCIÓN<br/>para reversal]
    
    style E fill:#E06E47,color:#fff
```

### Flujo de Detección → Entrada

<div class="step-seq">

<div class="step-item">
<div class="step-num">1</div>
<div class="step-txt"><strong>Detecta agotamiento</strong> — Volumen/Delta débiles en tendencia madura</div>
</div>

<div class="step-item">
<div class="step-num">2</div>
<div class="step-txt"><strong>Busca absorción</strong> — Esfuerzo contrario sin resultado en extremo</div>
</div>

<div class="step-item">
<div class="step-num">3</div>
<div class="step-txt"><strong>Entra en reversal</strong> — Agresión opuesta confirma + SL fuera de zona</div>
</div>

</div>

---

## Resumen Comparativo

<table class="compare-table">
<tr><th>Absorción</th><th>Agotamiento</th></tr>
<tr><td>Esfuerzo opuesto al precio <strong>en zona clave</strong></td><td>Esfuerzo <strong>en dirección de tendencia</strong> se debilita</td></tr>
<tr><td>Contrapartes pasivas absorben agresión</td><td>Iniciativa se agota, contrapartes toman control</td></tr>
<tr><td>Setup: Reversal en VAH/VAL/POC/VWAP</td><td>Setup: Reversal Exhaustion en extremos</td></tr>
<tr><td>Confirmación: Agresión opuesta entra</td><td>Confirmación: Absorción + agresión opuesta</td></tr>
</table>

---

## Enlaces Relacionados

- [[Auction_Market_Theory]] — Contexto teórico
- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Marcar_Zonas|Cómo Marcar Zonas]] — Zonas de interés
- [[01_WIKI/Order_Flow/Perfiles_Metricas/CVD_Divergencias_Absorciones|CVD Divergencias]] — Confirmación CVD
- [[01_WIKI/Setups/Setup_Reversal_Exhaustion|Setup Reversal Exhaustion]] — Implementación operativa