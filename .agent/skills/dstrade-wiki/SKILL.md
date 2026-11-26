---
name: dstrade-wiki
description: "Motor de conocimiento y gestión de notas de trading para DSTRADE: captura, síntesis, wiki atómica y journal con frontmatter YAML estandarizado."
version: "1.0.0"
last_updated: "2026-11-25"
compatible_agents:
  tested:
    - antigravity
    - gemini
    - claude
    - cursor
categories:
  - trading
  - knowledge-management
  - research
author: "DSTRADE Team"
trigger: "/dstrade-wiki"
---

# /dstrade-wiki - Motor de Conocimiento DSTRADE

Este skill gestiona la base de conocimiento atómica, el journal de operaciones y los análisis diarios de **DSTRADE**. Se basa en el patrón de wiki Karpathy adaptado para trading profesional (Macroeconomía, Order Flow, Setups y Psicología de Trading).

---

## 1. Reglas Estrictas para Notas Atómicas y Entradas de Trading

Toda nota creada en el sistema (`01_WIKI`, `02_BIAS_MENTOR`, `03_TRADES_MENTOR`, `04_JOURNAL_BACKTEST`, `05_JOURNAL_REAL`) debe ser un archivo Markdown (`.md`) y **debe incluir obligatoriamente el siguiente bloque de propiedades YAML al inicio**:

```yaml
---
fecha: YYYY-MM-DD
activo: NQ | ES | EURUSD | BTC | OTRO
tipo: setup | concepto | bias | trade_mentor | backtest | real
setup: "Nombre del Setup (ej: Liquidity Sweep + FVG, Breaker Block, etc.)"
bias_dia: BULLISH | BEARISH | NEUTRAL | RANGE
resultado_r: "+3.5R"  # R-múltiplo obtenido o esperado (ej: +2.5R, -1.0R, 0.0R o N/A para conceptos)
autor: "Mentor | Alumno | DSTRADE"
tags: []
---
```

### Reglas de contenido:
1. **Atómica y enfocada**: Un concepto, setup, análisis o trade por documento.
2. **Citas y Enlaces Bidireccionales**: Usar enlaces wiki estilo `[[01_WIKI/Setups/MiSetup|Mi Setup]]` para conectar conceptos con trades reales o de mentor.
3. **Imágenes y Gráficos**: Todo asset visual debe ubicarse en `99_ASSETS/` e incluirse como `![Descripción](../99_ASSETS/nombre_captura.png)`.
4. **Datos crudos**: Cualquier exportación de trades en JSON debe almacenarse en `_raw_json/`.

---

## 2. Estructura de Directorios

- `01_WIKI/`
  - `Macroeconomia/`: Noticias de alto impacto (CPI, NFP, FOMC), correlaciones de bonos, DXY, estacionalidad.
  - `Order_Flow/`: Delta, Cumulative Volume Delta (CVD), Footprint, Imbalances, POC, Liquidez, Depth of Market (DOM).
  - `Setups/`: Modelos de ejecución detallados paso a paso con criterios de entrada, stop loss e invalidación.
  - `Psicologia_Gestion/`: Gestión de riesgo, dimensionamiento de posición, drawdown, sesgos cognitivos.
- `02_BIAS_MENTOR/`: Análisis pre-mercado y sesgos diarios compartidos por el mentor.
- `03_TRADES_MENTOR/`: Operaciones documentadas y explicadas por el mentor como referencia canónica.
- `04_JOURNAL_BACKTEST/`: Sesiones y operaciones simuladas para validación estadística de setups.
- `05_JOURNAL_REAL/`: Bitácora auditada de ejecuciones en mercado real.
- `99_ASSETS/`: Capturas de pantalla, gráficos y diagramas.
- `_raw_json/`: Archivos JSON sin procesar (datos de NinjaTrader, TradingView, Sierra Chart, etc.).
- `_scripts/`: Scripts de automatización, cálculo de métricas (Win Rate, Profit Factor, R acumulado).

---

## 3. Comandos Soportados

| Comando | Función |
|---|---|
| `/dstrade-wiki note <tipo> <título>` | Genera una nueva nota atómica con frontmatter YAML pre-rellenado. |
| `/dstrade-wiki trade <real|backtest>` | Crea una ficha de trade con validación de gestión de riesgo y métricas R. |
| `/dstrade-wiki bias <fecha>` | Crea o actualiza el bias de sesión para el activo indicado. |
| `/dstrade-wiki lint` | Comprueba que todos los archivos tengan el frontmatter YAML estricto y enlaces válidos. |
| `/dstrade-wiki index` | Actualiza `00_HOME.md` con los últimos trades y conceptos agregados. |

---

## 4. Estándares Visuales y Didácticos — DARK PREMIUM (v6.0)

**Identidad visual obligatoria para toda la Wiki (`01_WIKI/`) y la web (`index.html`).**

### Paleta Cromática Estricta
| Uso | Color | Código |
|-----|-------|--------|
| Fondo principal | Negro azulado profundo | `#151B26` |
| Titulares / Conceptos clave | Blanco puro | `#FFFFFF` |
| Acento funcional | Naranja quemado | `#E06E47` |
| Texto secundario / Explicaciones | Gris claro | `#A0AAB8` / `#CBD5E1` |
| Bid (compras) | Azul funcional | `#3B82F6` |
| Verde (absorción/long) | Verde esmeralda | `#2ECC71` |
| Rojo (agresión/short) | Naranja quemado | `#E06E47` |
| Bordes / Divisores | Blanco 6% opacidad | `rgba(255,255,255,0.06)` |

**Prohibido**: Fondos claros, degradados, texturas, glassmorphism, transparencias, sombras exageradas, iconos decorativos.

### Tipografía Editorial
| Elemento | Fuente | Estilo |
|----------|--------|--------|
| Titulares principales (H1) | Montserrat | 800 weight, uppercase, letter-spacing -0.02em |
| Subtítulos (H2/H3) | Montserrat | 700/600 weight |
| Texto corrido | Inter | 400/500 weight, line-height 1.7-1.8 |
| Código / Datos técnicos | JetBrains Mono | 400/500/600 weight |
| Métricas / Etiquetas | JetBrains Mono | 600/700 weight |

### Principios de Redacción Didáctica (OBLIGATORIO)

| Principio | Regla |
|-----------|-------|
| **Cero muros de texto** | Máx. 2-3 líneas por párrafo. Sintetiza al grano. |
| **Titulares editoriales** | Comunican la idea clave (no "Introducción a...", usa conceptos directos). |
| **Prioridad visual** | Sustituye texto largo por: diagramas Mermaid, tablas comparativas, secuencias paso a paso, listas con **negrita** inicial, bloques de resumen (`> REGLA CLAVE`). |
| **Diagramas Mermaid** | Obligatorios para flujos, causa-efecto, secuencias. Tema dark (`#151B26`, nodos `#FFFFFF`/`#E06E47`). |
| **Tablas compactas** | Comparativas (Alcista vs Bajista), resúmenes de parámetros, checklists. |
| **Secuencias paso a paso** | Formato `1 → 2 → 3` con `<div class="step-seq">`. |
| **Bloques clave** | `<div class="key-rule">` para reglas operativas en 1-2 frases. |
| **Tags visuales** | `<span class="tag-bid">BID</span>`, `<span class="tag-ask">ASK</span>`, `<span class="tag-absorption">ABSORCIÓN</span>`. |

### Estructura de Nota Tipo (Template)

```markdown
---
fecha: YYYY-MM-DD
activo: NQ
tipo: concepto|setup|bias|trade_mentor|backtest|real
setup: "Nombre Setup"
bias_dia: BULLISH|BEARISH|NEUTRAL|RANGE
resultado_r: "+2.5R" o "N/A"
autor: "Mentor|Alumno|DSTRADE"
tags: ["tag1", "tag2"]
---

# Título Directo (Concepto Clave)

> **Resumen en 1 frase** — La idea central en negrita.

## Sección Visual (Mermaid / Tabla / Step-seq)

```mermaid
graph LR
    A[Concepto] --> B[Resultado]
```

| Columna A | Columna B |
|-----------|-----------|
| Dato | Dato |

<div class="step-seq">
<div class="step-item"><div class="step-num">1</div><div class="step-txt"><strong>Acción</strong> — Descripción breve.</div></div>
</div>

> **REGLA CLAVE** — Resumen operativo en 1-2 frases.

---

## Enlaces Relacionados
- [[Nota_Relacionada]] — Descripción breve
```

---

**FIN DE SKILL v6.0 — DARK PREMIUM + AUTONOMÍA TOTAL**