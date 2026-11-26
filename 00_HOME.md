# 🏛️ DSTRADE - Knowledge Base & Trading Journal

Bienvenido al centro de operaciones y base de conocimiento de **DSTRADE**. Este sistema centraliza la documentación técnica, los modelos de trading, el análisis institucional y el registro de operativa tanto histórica como en tiempo real.

> **Enlaces rápidos Wiki:** [[00_ROADMAP]] | [[ESTADO_PROYECTO]] | [[01_WIKI/Macroeconomia/00_Indice_Macro|00_Indice_Macro]] | [[01_WIKI/Order_Flow/Fundamentos/Auction_Market_Theory|Auction Market Theory]]

---

## 🧭 Navegación Rápida

| Directorio | Propósito | Estado / Enlace |
|---|---|---|
| **01_WIKI** | Base de conocimiento teórico y técnico | [Abrir Wiki](file:///X:/DSTRADE/01_WIKI) |
| ↳ `Macroeconomia/` | Análisis fundamental, tasas, CPI, FOMC, estacionalidad | **[📖 Índice Macro](file:///X:/DSTRADE/01_WIKI/Macroeconomia/00_Indice_Macro.md)** ✅ 15 notas |
| ↳ `Order_Flow/` | Delta, Footprint, CVD, Liquidez institucional, DOM | [Order Flow](file:///X:/DSTRADE/01_WIKI/Order_Flow) ✅ **28 notas completadas** |
| ↳ `Setups/` | Modelos de entrada parametrizados y reglas de invalidación | [Setups](file:///X:/DSTRADE/01_WIKI/Setups) ✅ **10 notas completadas** |
| ↳ `Psicologia_Gestion/` | Psicología de trading, reglas de riesgo y gestión de capital | [Psicología & Gestión](file:///X:/DSTRADE/01_WIKI/Psicologia_Gestion) ✅ **4 notas completadas** |
| **02_BIAS_MENTOR** | Sesgos de mercado, narrativa y planes diarios del mentor | [Bias Mentor](file:///X:/DSTRADE/02_BIAS_MENTOR) ✅ **1 template completado** |
| **03_TRADES_MENTOR** | Operaciones ejemplares y casos de estudio del mentor | [Trades Mentor](file:///X:/DSTRADE/03_TRADES_MENTOR) ✅ **1 template completado** |
| **04_JOURNAL_BACKTEST** | Registro y estadística de sesiones de backtesting | [Journal Backtest](file:///X:/DSTRADE/04_JOURNAL_BACKTEST) ✅ **1 template completado** |
| **05_JOURNAL_REAL** | Diario de trading en vivo con métricas de ejecución | [Journal Real](file:///X:/DSTRADE/05_JOURNAL_REAL) ✅ **1 template completado** |
| **99_ASSETS** | Capturas de pantalla, diagramas y recursos gráficos | [Assets](file:///X:/DSTRADE/99_ASSETS) |
| **_raw_json** | Bandeja de entrada única (PDFs, imágenes, MP4, JSON, TXT) | [Raw JSON](file:///X:/DSTRADE/_raw_json) |
| **_scripts** | Scripts auxiliares de análisis, reportes y métricas | [Scripts](file:///X:\DSTRADE\_scripts) |

---

## 🗂️ Estructura de la Wiki (01_WIKI) — **COMPLETADA FASE 2**

### 📈 Macroeconomía — **COMPLETADO** (15 notas atómicas)
- PIB, Inflación (IPC/CPI), Empleo (NFP), FED, Política Monetaria, Renta Fija, Expectativas CME (FedWatch/DotPlot), PMI/ISM, LEI, Consumo/Ventas Minoristas, DXY, Risk On/Off, Correlación NQ/ES, Petróleo (WTI/OPEC), Oro (XAUUSD)
- **Índice:** [[01_WIKI/Macroeconomia/00_Indice_Macro|00_Indice_Macro.md]]

### 📊 Order Flow — **COMPLETADO** (28 notas atómicas)

#### 🟢 Fundamentos (`Order_Flow/Fundamentos/`)
- [[01_WIKI/Order_Flow/Fundamentos/Auction_Market_Theory|Auction Market Theory]] — Teoría de subasta y conceptos base
- [[01_WIKI/Order_Flow/Fundamentos/Por_Que_Order_Flow|¿Por qué Order Flow?]] — Ventaja institucional y herramientas
- [[01_WIKI/Order_Flow/Fundamentos/Que_Es_Liquidez|¿Qué es la Liquidez?]] — Market makers, spread, libro de órdenes
- [[01_WIKI/Order_Flow/Fundamentos/Absorcion_Agotamiento|Absorción y Agotamiento]] — Reversal signals y detección

#### 🔵 Herramientas (`Order_Flow/Herramientas/`)
- [[01_WIKI/Order_Flow/Herramientas/Spoofing|Spoofing]] — Manipulación ilegal y detección
- [[01_WIKI/Order_Flow/Herramientas/Icebergs|Icebergs]] — Órdenes ocultas institucionales
- [[01_WIKI/Order_Flow/Herramientas/Bookmap|Bookmap]] — Heatmap, configuración Adrianus, ejemplos
- [[01_WIKI/Order_Flow/Herramientas/Deepcharts|Deepcharts]] — Plataforma profesional, range bars
- [[01_WIKI/Order_Flow/Herramientas/Footprint_Charts|Footprint Charts]] — Bid/Ask, Delta, Volumen, esfuerzo vs resultado

#### 🟣 Perfiles y Métricas (`Order_Flow/Perfiles_Metricas/`)
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfiles_Volumen|Perfiles de Volumen]] — VAH/VAL/POC, HVN/LVN, Perfiles D/P/b/B, ILVN
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfil_Delta|Perfil Delta]] — Delta por nivel de precio (sesión/rango)
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Big_Trades|Big Trades]] — Órdenes grandes, umbrales, absorción
- [[01_WIKI/Order_Flow/Perfiles_Metricas/CVD_Divergencias_Absorciones|CVD Divergencias y Absorciones]] — Divergencias CVD, regla torcerse
- [[01_WIKI/Order_Flow/Perfiles_Metricas/VWAP|VWAP]] — VWAP RTH/ETH/Semanal, setup favorito Adrianus
- [[01_WIKI/Order_Flow/Perfiles_Metricas/DOM_TS_Speed_of_Tape|DOM, Time & Sales, Speed of Tape]] — Libro de órdenes, Adrianus no usa
- [[01_WIKI/Order_Flow/Perfiles_Metricas/COT_Commitment_Of_Traders|COT (Commitment of Traders)]] — Posicionamiento institucional
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Price_Limit|Price Limit]] — Límites CME RTH/ETH, Dynamic Circuit Breaker
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Stacked_Imbalances|Stacked Imbalances]] — Imbalances apilados, Gap Quality, FVG
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Perfil_TPO|Perfil TPO]] — Time Price Opportunity, Single Prints

#### 🟠 Bias y Zonas (`Order_Flow/Bias_Zonas/`)
- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Determinar_Bias_Diario|Cómo Determinar Bias Diario]] — Perfil día anterior + compuesto
- [[01_WIKI/Order_Flow/Bias_Zonas/Como_Marcar_Zonas|Cómo Marcar Zonas]] — VAH/VAL/POC, HVN/LVN, Single Prints
- [[01_WIKI/Order_Flow/Bias_Zonas/Operar_Rangos|Operar Rangos]] — Perfil D, parcial en POC, SL a BE
- [[01_WIKI/Order_Flow/Bias_Zonas/Operar_Rupturas|Operar Rupturas]] — Fakeout vs Aceptación, VA Break & Retest, Momentum
- [[01_WIKI/Order_Flow/Bias_Zonas/Initial_Balance_IB|Initial Balance (IB)]] — IB 60m/30m, Breakout/Rejection, tamaño IB

### 🎯 Setups Operativos — **COMPLETADO** (18 notas atómicas)
- [[01_WIKI/Setups/Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Contexto, Zona, Confirmación (marco obligatorio)
- [[01_WIKI/Setups/Template_Setup|Template Setup]] — Plantilla común: Contexto, Trigger, Stop, Targets, Invalidación, R:R, Nota mental
- [[01_WIKI/Setups/Setup_Breakout_POC|Setup Breakout POC]] — Ruptura POC + retesteo + absorción
- [[01_WIKI/Setups/Setup_Reversal_Exhaustion|Setup Reversal Exhaustion]] — Agotamiento + absorción + agresión opuesta
- [[01_WIKI/Setups/Setup_Pullback_VWAP|Setup Pullback VWAP]] — Retest VWAP + Delta favorable + CVD slope
- [[01_WIKI/Setups/Setup_Failed_Auction|Setup Failed Auction]] — IB Reject + absorción (estrategia favorita NY)
- [[01_WIKI/Setups/Setup_VAH_VAL_Reject_Absorption|VAH/VAL Reject + Absorption]] — Ideal mercados balanceados
- [[01_WIKI/Setups/Setup_ILVN_Reversal|ILVN Reversal]] — Inverse LVN, aceptación con agresión
- [[01_WIKI/Setups/Setup_HL_Sweep_Absorption|H/L Sweep + Absorption]] — Toma liquidez ICT + Failed Auction
- [[01_WIKI/Setups/Setup_IB_Reject_Absorption|IB Reject + Absorption]] — Rechazo en IBH/IBL + absorción
- [[01_WIKI/Setups/Setup_IB_Breakout_Continuation|IB Breakout + Continuation]] — Ruptura IB + continuación
- [[01_WIKI/Setups/Setup_VAH_VAL_Breakout_Continuation|VAH/VAL Breakout + Continuación]] — Ruptura VA + continuación
- [[01_WIKI/Setups/Setup_LVN_Continuation|LVN Continuation]] — Continuación en LVN
- [[01_WIKI/Setups/Setup_Protective_Delta_Continuation|Protective Delta Continuation]] — Delta defensivo + continuación
- [[01_WIKI/Setups/Setup_Momentum_Continuation|Momentum Continuation]] — Apertura NY, momentum puro
- [[01_WIKI/Setups/Setup_Gap_Fill|Gap Fill]] — Opening play: relleno de gap
- [[01_WIKI/Setups/Setup_Gap_and_Go|Gap and Go]] — Opening play: gap y continuación
- [[01_WIKI/Setups/Setup_VWAP_Reject_Reclaim|VWAP Reject/Reclaim]] — Modelo favorito Adrianus (reversión en VWAP)

### 🧠 Psicología & Gestión — **COMPLETADO** (4 notas atómicas)
- [[01_WIKI/Psicologia_Gestion/Gestion_Riesgo_Fondeo|Gestión Riesgo Fondeo]] — Lucid/Funded Next: 1/10 propio, 1/5 fondeada, max 3-4 trades/día
- [[01_WIKI/Psicologia_Gestion/Control_Emocional_Tilt|Control Emocional & Tilt]] — Detección temprana, protocolo parada 3 niveles, re-entrada
- [[01_WIKI/Psicologia_Gestion/Plan_Trading_Diario|Plan Trading Diario]] — Rutina pre-market, checklist ejecución, revisión post-sesión
- [[01_WIKI/Psicologia_Gestion/Journaling_Estructurado|Journaling Estructurado]] — Métricas cuantitativas, por setup/sesión, conductuales, dashboard semanal

### 📚 Apuntes Curso — **COMPLETADO** (1 nota completa + índice)
- [[01_WIKI/Apuntes_Curso/Apuntes_Completos_Curso|Apuntes Completos del Curso]] — 116 páginas, 149 imágenes, extraídos de trading.pdf
- [[01_WIKI/Apuntes_Curso/00_Indice_Apuntes|Índice de Apuntes]] — Navegación y organización

---

## 📋 Estándar de Metadatos YAML (Obligatorio en Notas Atómicas)

Cada nota atómica o entrada de journal creada en este repositorio debe mantener la cabecera estándar:

```yaml
---
fecha: YYYY-MM-DD
activo: NQ
tipo: setup # concepto | bias | trade_mentor | backtest | real
setup: "Nombre del Setup"
bias_dia: BULLISH # BULLISH | BEARISH | NEUTRAL | RANGE
resultado_r: "+2.5R"  # o N/A para notas conceptuales
autor: "Mentor | Alumno | DSTRADE"
tags: []
---
```

---

## ⚡ Motor de Conocimiento (.agent/skills/dstrade-wiki)

El repositorio cuenta con la skill adaptada en [`.agent/skills/dstrade-wiki/SKILL.md`](file:///X:/DSTRADE/.agent/skills/dstrade-wiki/SKILL.md) para automatizar la captura, mantenimiento, indexación y validación de las notas.

## 🗺️ Roadmap & Planificación

- **Roadmap Kanban:** [[00_ROADMAP]] — Fases 1-5 con tarjetas atómicas, dependencias y handoffs
- **Estado de sesión:** [[ESTADO_PROYECTO]] — Registro vivo de continuidad
- **Reglas obligatorias:** [[.kilocoderules]] — Lectura inicial, formato Wiki, roadmap sync, actualización triple

---

## 📋 Plantillas de Journal (COMPLETADAS)

### 02_BIAS_MENTOR/ — Pre-Market Bias Diario
- [[02_BIAS_MENTOR/Template_Bias_Diario|Template_Bias_Diario.md]]: fecha, sesión (Asia/Europe/US), contexto macro (link Wiki), niveles clave (VAH/VAL/POC/VWAP/IB), escenarios A/B/C, bias direccional, confianza (1-5), setups candidatos (links `01_WIKI/Setups/`) + ejemplo real

### 03_TRADES_MENTOR/ — Análisis Trades Mentor
- [[03_TRADES_MENTOR/Template_Trade_Mentor|Template_Trade_Mentor.md]]: fecha, activo, setup (link Wiki), contexto macro (link Bias), entrada/stop/targets reales, R:R real, gestión (trailing, scaling), lección clave, enlace a video/nota mentor
- `00_Indice_Trades_Mentor.md`: Tabla cronológica con filtros por setup/resultado

### 04_JOURNAL_BACKTEST/ — Sesiones de Práctica
- [[04_JOURNAL_BACKTEST/Template_Journal_Backtest|Template_Journal_Backtest.md]]: frontmatter YAML estandarizado (activo NQ/MNQ/ES/MES, sesión, setup, R:R planificado vs real, resultado ticks/USD, cumplimiento plan, estado emocional, ref. `99_ASSETS/`)
- `00_Indice_Backtest.md`: Tabla resumen por fecha, setup, resultado

### 05_JOURNAL_REAL/ — Diario de Trading en Vivo
- [[05_JOURNAL_REAL/Template_Journal_Real|Template_Journal_Real.md]]: misma estructura que backtest + campos ejecución real (slippage, comisión, latencia)
- `00_Indice_Real.md`: Tabla resumen por fecha, activo, sesión, setup, resultado

---

## 🔧 Automatización (`_scripts/`)
- `_scripts/ingest_trades.py`: Lee exportaciones JSON/CSV de ATAS desde `_raw_json/`, genera notas atómicas en `04_JOURNAL_BACKTEST/` y `05_JOURNAL_REAL/` con frontmatter YAML
- `_scripts/server.py`: Servidor HTTP ligero para la web local (puerto 8765)
- `_scripts/extraer_pdf.py`: Extracción de 116 páginas y 149 imágenes de `trading.pdf` → `_raw_json/apuntes_extraidos.md`
- `_scripts/optimize_image.py`: Optimizador de imágenes CLI (WebP quality 80, max 1920px, batch mode, auto-categoría backtest/real/mentor/curso, genera ruta web `/99_ASSETS/<cat>/<archivo>`)

## ⚡ Sistema Autónomo (SIN COMANDOS `/`)
Ya no se usan comandos `/`. El sistema actúa solo detectando lenguaje natural y archivos en `_raw_json/`:

**Disparadores automáticos (lenguaje natural):**
- "te he subido esto a raw json", "mira lo nuevo", "procesa esto", "aquí tienes las capturas" → **Procesa `_raw_json/`** (clasifica 6 tipos, optimiza imágenes, transcribe .mp4, auto-expande Wiki, **elimina original**)
- "analiza mis trades", "revisa mi backtest", "qué fallos estoy cometiendo", "audita mi journal", "qué errores tengo" → **Auditoría cruzada automática** (lee journals, inspecciona capturas, cruza contra Wiki + Bias Mentor, entrega winrate/R:R, errores, incumplimientos, 3 ajustes; guarda en `06_AUDITORIAS/`)

**Workflows internos (se disparan solos, ya no con `/`):**
- Procesar `_raw_json/` → 6 tipos (Backtest, Real, Análisis Semanal, Bias Diario, Operaciones Mentor, Apuntes Teóricos) + auto-expansión Wiki + transcripción .mp4 + **elimina original**
- Auditoría cruzada Journal vs Wiki → winrate/R:R por setup, errores en capturas, incumplimientos plan mentor, 3 ajustes; guarda en `06_AUDITORIAS/`
- Transcribir `.mp4` → `faster_whisper` → clasifica y procesa → **elimina original**
- Auto-expandir Wiki → crea subcarpetas en `01_WIKI/`, actualiza `00_HOME.md` y tabla enrutamiento

---

## 📊 Métricas y Analítica (Pendientes Fase 5)
- Winrate, profit factor, expectancy por setup/sesión/activo
- Dashboards por fecha, racha, drawdown, ratio riesgo-beneficio
- Integración con Dataview en la web local

---

## ⚡ Herramientas
- **Web Local**: `http://127.0.0.1:8765` — Buscador tiempo real, render Markdown, enlaces `[[...]]`, vista visual progreso roadmap
- **Lanzador**: `ABRIR_DSTRADE.bat` — Inicia servidor y abre navegador automáticamente
- **Agent Manager**: `agent_manager` para sesiones de trabajo colaborativo

---

*Última actualización: 2026-11-25 — Fase 1 y 2 completadas (58 notas atómicas + 4 templates + optimize_image.py). **Sistema 100% autónomo v5.0**: bandeja única `_raw_json/`, lenguaje natural (sin comandos `/`), 6 tipos auto-clasificación, auto-expansión Wiki, .mp4 transcripción, auditoría cruzada automática, **limpieza obligatoria = borrar original**. Fase 3-5 pendientes.*