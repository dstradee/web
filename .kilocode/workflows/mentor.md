---
name: mentor
description: Procesa exportaciones Discord/JSON de Adrianus y clasifica automáticamente en 03_TRADES_MENTOR/ y 02_BIAS_MENTOR/
trigger: "/mentor"
---

# Workflow: /mentor — Procesamiento de Contenido del Mentor (Adrianus)

## Qué hace
Cuando el usuario invoca `/mentor` (o pega exportaciones Discord, JSON, TXT, capturas de Adrianus), este workflow:
1. Detecta el tipo de contenido: **Trade del Mentor** vs **Bias/Análisis de Mercado**
2. Parsea y limpia el contenido (JSON Discord, texto plano, capturas OCR si aplica)
3. Guarda imágenes en `99_ASSETS/mentor/`
4. Estructura cada operación en `03_TRADES_MENTOR/<slug>.md`
5. Estructura cada bias/análisis en `02_BIAS_MENTOR/YYYY-MM-DD_Bias.md`
6. Enlaza a setups de la Wiki y niveles clave

## Detección automática de tipo

| Contenido | Tipo detectado | Destino |
|---|---|---|
| "Trade", "entrada", "salida", "SL", "TP", "R:", "contratos", captura con chart y niveles | **Trade del Mentor** | `03_TRADES_MENTOR/` |
| "Bias", "visión", "macro", "niveles clave", "escenarios", "VAH", "VAL", "POC", "VWAP", "composite", "overnight" | **Bias/Análisis** | `02_BIAS_MENTOR/` |

---

## A. Procesamiento: Trade del Mentor → `03_TRADES_MENTOR/`

### Input
- Exportación Discord (JSON/TXT) con mensaje de Adrianus
- O captura de pantalla del trade
- Contexto: fecha, activo, setup, entrada, SL, targets, gestión, lección

### Pasos
1. **Parsear JSON Discord** → extraer: `author`, `timestamp`, `content`, `attachments`
2. **Extraer datos trade** (regex/heurísticas):
   - Fecha/hora
   - Activo (NQ/ES/OTRO)
   - Setup (identificar por patrones: "VWAP reject", "IB breakout", "gap fill", etc.)
   - Entrada / Stop / Target(s)
   - R:R planificado vs real
   - Gestión: trailing, scaling, time stop
   - Lección clave / nota mental
   - Enlace al mensaje original Discord
3. **Optimizar imagen(es)** → `99_ASSETS/mentor/YYYY-MM-DD_<Setup>_<slug>.webp`
4. **Crear nota** en `03_TRADES_MENTOR/YYYY-MM-DD_<Setup>_<slug>.md`

### Plantilla nota Trade Mentor
```yaml
---
fecha: YYYY-MM-DD
activo: NQ
tipo: trade_mentor
setup: "VWAP Reject"
bias_dia: BEARISH
resultado_r: "+3.2R"
autor: "Mentor"
tags: ["mentor", "adrianus", "vwap-reject", "win"]
fuente: "https://discord.com/channels/.../mensaje-id"
imagen: "/99_ASSETS/mentor/YYYY-MM-DD_VWAP_Reject_<slug>.webp"
---
```

```markdown
# Trade Mentor: YYYY-MM-DD — VWAP Reject — WIN (+3.2R)

![Trade Adrianus](/99_ASSETS/mentor/YYYY-MM-DD_VWAP_Reject_<slug>.webp)

## Contexto
- **Fecha/Hora:** YYYY-MM-DD 15:45 NY
- **Activo:** NQ
- **Setup:** [[01_WIKI/Setups/Setup_VWAP_Reject_Reclaim|VWAP Reject]]
- **Bias del día:** [[02_BIAS_MENTOR/YYYY-MM-DD_Bias|Bias diario]] — BEARISH
- **Contexto macro:** FOMC minutes dovish, DXY cayendo, bonos subiendo

## Operación
### Entrada
- **Precio:** 4842.25
- **Trigger:** Precio rompe VWAP RTH con fuerza, retestea con absorción vendedora
- **Stop Loss:** 4848.0 (encima de agresión compradora absorbida)

### Gestión
- **Target 1 (R1):** 4830.0 (POC) — Parcial 50%
- **Target 2 (R2):** 4820.0 (VAL) — Runner
- **Trailing:** Activado tras R1, SL a BE + 2 ticks
- **Time stop:** No aplicado

### Salida
- **Precio final:** 4818.50
- **R:R Real:** +3.2R
- **Motivo salida:** Runner llegó a VAL, cierre manual en extensión

## Análisis Adrianus
> "La clave fue ver la absorción compradora en VWAP con CVD divergente. Los compradores quedaron atrapados y al entrar agresión vendedora fue limpio. Gestión impecable: parcial en POC, runner a VAL."

## Lección Clave
- **Paciencia:** Esperar el retesteo con absorción confirmada, no anticipar
- **Gestión:** Parcial en POC obligatorio en setups de reversión
- **Confluencia:** VWAP + CVD divergencia + Big Trades vendedores = A+ setup

## Enlaces
- [[01_WIKI/Setups/Setup_VWAP_Reject_Reclaim|Setup Wiki]]
- [[02_BIAS_MENTOR/YYYY-MM-DD_Bias|Bias del día]]
- [Mensaje original Discord](https://discord.com/channels/.../mensaje-id)
```

---

## B. Procesamiento: Bias/Análisis del Mentor → `02_BIAS_MENTOR/`

### Input
- Exportación Discord con visión diaria/semanal de Adrianus
- Texto: "Hoy bias bajista, niveles clave VAH 4850, VAL 4820, POC 4835, VWAP RTH 4838..."
- O captura de su análisis pre-market

### Pasos
1. **Parsear contenido** → extraer: fecha, sesión, niveles, escenarios, bias, confianza
2. **Estructurar** en formato `Template_Bias_Diario.md`
3. **Crear/actualizar** nota en `02_BIAS_MENTOR/YYYY-MM-DD_Bias.md`

### Plantilla nota Bias Mentor
```yaml
---
fecha: YYYY-MM-DD
activo: NQ
tipo: bias
bias_dia: BEARISH
confianza: 4
autor: "Mentor"
tags: ["bias", "mentor", "adrianus", "pre-market"]
fuente: "https://discord.com/channels/.../mensaje-id"
---
```

```markdown
# Bias Mentor: YYYY-MM-DD — BEARISH (Confianza: 4/5)

## Contexto Macro
- FOMC minutes: tono dovish inesperado → DXY -0.4%, bonos +15bps
- Risk-off ligero: SPX -0.3%, NDX -0.5%
- Petróleo +1.2%, Oro +0.8%

## Niveles Clave (Order Flow)
| Nivel | Valor | Tipo | Nota |
|---|---|---|---|
| VAH (D-1) | 4850.0 | Resistencia | High volume node |
| VAL (D-1) | 4820.0 | Soporte | Low volume node |
| POC (D-1) | 4835.0 | Magnet | Point of Control |
| VWAP RTH | 4838.0 | Referencia | Ancla institucional |
| IBH (proj) | 4845.0 | Resistencia | Initial Balance High |
| IBL (proj) | 4825.0 | Soporte | Initial Balance Low |
| ONH | 4855.0 | Resistencia | Overnight High |
| ONL | 4815.0 | Soporte | Overnight Low |

## Escenarios
| Escenario | Probabilidad | Descripción | Setups Candidatos |
|---|---|---|---|
| **A: Continuación bajista** | 50% | Precio rechaza VAH/IBH, busca VAL/IBL | [[Setup_VAH_VAL_Reject_Absorption]], [[Setup_IB_Reject_Absorption]] |
| **B: Reversal alcista** | 20% | Absorción en VAL/IBL + agresión compradora | [[Setup_Pullback_VWAP]], [[Setup_Reversal_Exhaustion]] |
| **C: Rango lateral** | 30% | Precio atrapado VAH-VAL, chop | Scalping POC, evitar direccional |

## Bias Final
**BEARISH** — Confluencia: VAH/IBH como resistencia, VWAP RTH por encima de precio, macro risk-off, perfil compuesto 3M bajista.

## Setups Candidatos (en orden)
1. [[Setup_VAH_VAL_Reject_Absorption|VAH/VAL Reject + Absorption]] — Si precio toca VAH 4850
2. [[Setup_IB_Reject_Absorption|IB Reject + Absorption]] — Si precio toca IBH 4845 en primeros 60 min
3. [[Setup_Reversal_Exhaustion|Reversal Exhaustion]] — Si hay agotamiento en lows previos

## Notas Adrianus
> "Hoy no me gustan los longs desde tan abajo. El perfil compuesto 3M sigue bajista y el VWAP RTH actúa como gravedad. Si toca VAH con absorción vendo, si no, me quedo fuera. Máx 2 trades."

## Enlaces
- [[01_WIKI/Macroeconomia/00_Indice_Macro|Contexto Macro]]
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles Volumen D-1]]
- [[03_TRADES_MENTOR/|Trades Mentor históricos]]
```

---

## C. Actualización de Índice Trades Mentor
Actualizar `03_TRADES_MENTOR/00_Indice_Trades_Mentor.md`:
```markdown
| Fecha | Activo | Setup | Bias | R Plan | R Real | Resultado | Sesión | Enlace |
|---|---|---|---|---|---|---|---|---|
| 2026-11-25 | NQ | [[Setup_VWAP_Reject_Reclaim|VWAP Reject]] | BEARISH | +2.0R | +3.2R | WIN | NY | [Nota](03_TRADES_MENTOR/2026-11-25_VWAP_Reject_<slug>.md) |
```

---

## Invocación
El usuario escribe: `/mentor` y pega el JSON/TXT Discord o la captura. El agente detecta automáticamente si es trade o bias y procesa según corresponda.