---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["cvd", "divergencias", "absorciones", "delta-acumulado", "order-flow"]
---

# CVD — Divergencias y Absorciones

> **CVD = Delta Acumulado** (presión neta compradores vs vendedores a lo largo del tiempo).

> **Config clave**: Anclar a **apertura NY 9:30 ET** (reset diario). Volumen NY distorsiona CVD si no se ancla.

---

## Las 3 Divergencias Principales

### 1. CVD Bajista + Precio NO Baja = Absorción Vendedora

```mermaid
graph LR
    A[CVD: Nuevos mínimos<br/>Presión vendedora EXTREMA] --> B[Precio: NO hace mínimos<br/>Se mantiene / Sube]
    B --> C[Significado: MUCHAS VENTAS<br/>SIN RESULTADO]
    C --> D[Acción: Esperar debilidad<br/>→ ENTRAR COMPRAS]
    
    style A fill:#E06E47,color:#fff
    style D fill:#3B82F6,color:#fff
```

> **Muchísimas ventas sin resultado = Absorción compradora.** Los vendedores se quedan atrapados.

---

### 2. CVD Alcista + Precio NO Sube = Absorción Compradora

```mermaid
graph LR
    A[CVD: Sube con FUERZA<br/>Presión compradora EXTREMA] --> B[Precio: Consolida / Baja]
    B --> C[Significado: MUCHAS COMPRAS<br/>SIN EFECTO]
    C --> D[Acción: Esperar agresión vendedora<br/>→ ENTRAR VENTAS]
    
    style A fill:#3B82F6,color:#fff
    style D fill:#E06E47,color:#fff
```

> **Muchísimas compras sin efecto = Absorción vendedora.** Los compradores atrapados.

---

### 3. CVD Bajista + Precio Sube = Absorción Vendedora Extrema

```mermaid
graph LR
    A[CVD: Bajando] --> B[Precio: SUBIENDO]
    B --> C[Presión vendedora SIN EFECTO<br/>Vendedores atrapados]
    C --> D[Al cesar presión → Cierran shorts<br/>(compras) → PRECIO DISPARA AL ALZA]
    
    style D fill:#3B82F6,color:#fff
```

---

## Regla de Oro — Ejecutar al Torcerse

> **Adrianus**: *"Ejecutar cuando el CVD está **empezando a torcerse**."*

<div class="step-seq">

<div class="step-item">
<div class="step-num">1</div>
<div class="step-txt"><strong>OBSERVAR</strong> — CVD en extremo (divergencia máxima). Solo zona de interés. NO entrar.</div>
</div>

<div class="step-item">
<div class="step-num">2</div>
<div class="step-txt"><strong>ENTRAR</strong> — CVD **empieza a torcerse** (cambio pendiente). Confirmación de absorción.</div>
</div>

<div class="step-item">
<div class="step-num">3</div>
<div class="step-txt"><strong>GESTIONAR</strong> — CVD confirmado nueva dirección. Trailing / targets.</div>
</div>

</div>

---

## CVD + Herramientas = Confirmación Total

<table class="compare-table">
<tr><th>Herramienta</th><th>Qué Aporta</th></tr>
<tr><td><strong>CVD</strong></td><td>Presión neta acumulada, divergencias macro</td></tr>
<tr><td>Footprint</td><td>Esfuerzo vs resultado a nivel tick</td></tr>
<tr><td>Bookmap</td><td>Heatmap absorción tiempo real</td></tr>
<tr><td>Perfil Delta</td><td>Absorción por nivel de precio (sesión)</td></tr>
</table>

---

## Enlaces Relacionados

- [[01_WIKI/Order_Flow/Herramientas/Footprint_Charts|Footprint Charts]] — Esfuerzo vs resultado
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfil_Delta|Perfil Delta]] — Delta por nivel de precio
- [[01_WIKI/Order_Flow/Herramientas/Bookmap|Bookmap]] — Visualización heatmap
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Confirmación en CZC