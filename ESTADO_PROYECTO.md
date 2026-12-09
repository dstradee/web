## 📁 Bloque 1 Completado — Fundamentos Order Flow ✅
## 🎯 Estado de la Sesión (2026-11-26)

### Trades Añadidos Hoy
- **Backtest 2026-09-04_T1_T2_T3:** 3 operaciones MES/MNQ del 4 sep 2026 (Absorción PWH/VAH, Absorción PDL/VAL, Rotura Acumulación)
- **Total trades backtest:** 5 (2 BE + 2 WIN + 1 LOSS)

### Radar Automático de Descuentos de Fondeo v7.20 (2026-12-09)
- Creada plantilla [`_scripts/plantilla_descuento.html`](file:///X:/DSTRADE/_scripts/plantilla_descuento.html) (1200×630, `#151B26`, `#E06E47`, Montserrat/Inter/JetBrains Mono).
- Creados [`_scripts/radar_props_config.json`](file:///X:/DSTRADE/_scripts/radar_props_config.json) (5 prop firms, mínimo 35%), [`_scripts/radar_hashes.json`](file:///X:/DSTRADE/_scripts/radar_hashes.json) y [`_scripts/descuentos_vistos.json`](file:///X:/DSTRADE/_scripts/descuentos_vistos.json).
- Creado [`_scripts/radar_descuentos.py`](file:///X:/DSTRADE/_scripts/radar_descuentos.py) (Playwright + NVIDIA NIM / Groq fallback + PNG + Discord webhook + seguimiento ofertas activas/expiradas con [`_scripts/plantilla_descuento_expirado.html`](file:///X:/DSTRADE/_scripts/plantilla_descuento_expirado.html)) y workflow [`.github/workflows/radar_descuentos.yml`](file:///X:/DSTRADE/.github/workflows/radar_descuentos.yml) (cron cada 30 min `*/30 * * * *`).
- Documentado v7.20 en `.agent/rules/dstrade-core.md`, `.kilocoderules` y `GEMINI.md`.
- **Siguiente paso:** Configurar los secrets `NVIDIA_API_KEY` y `DISCORD_WEBHOOK_DESCUENTOS` en GitHub → Settings → Secrets and variables → Actions y lanzar un `workflow_dispatch` de prueba.

### Calendario Semanal Macro (2026-12-05)
- Creado generador reutilizable [`_scripts/render_calendario_semanal.py`](file:///X:/DSTRADE/_scripts/render_calendario_semanal.py) (HTML/CSS fijo + Chrome headless 1920×1080, Montserrat).
- Generada imagen [`99_ASSETS/2026-12-07_calendario-semanal.png`](file:///X:/DSTRADE/99_ASSETS/2026-12-07_calendario-semanal.png) (7-11 dic 2026) e incrustada en [`06_ANALISIS_MACRO/01_CALENDARIO_ECONOMICO.md`](file:///X:/DSTRADE/06_ANALISIS_MACRO/01_CALENDARIO_ECONOMICO.md).
- **Siguiente paso:** Ejecutar `render_calendario_semanal.py` cada domingo pasando el JSON de la nueva semana.

### Widget Móvil PhoneBox (2026-11-26)
- Creado [`journal_widget.html`](file:///X:/DSTRADE/journal_widget.html) (modo oscuro `#151B26`, acento `#E06E47`, tabs Real/Backtest, auto-refresco 15s, datos híbridos `/api/tree` + `./manifest.json`).
- Añadido flag `--no-browser` a [`_scripts/server.py`](file:///X:/DSTRADE/_scripts/server.py) y creado `DSTRADE_Widget_8080.vbs` en `shell:startup` sirviendo en `0.0.0.0:8080` (`http://192.168.0.143:8080/journal_widget.html`).
- **Verificado 18:09:** Puerto `0.0.0.0:8080` en estado `LISTENING` (PID 12420) y HTTP 200 confirmado en `127.0.0.1:8080` y `192.168.0.143:8080`.
- **Siguiente paso:** Ejecutar regla de Firewall TCP 8080 como Administrador si PhoneBox no alcanza la IP local.

### Web Local (v7.4)
- Puerto actualizado: **8765 → 8766** (cambio por `build_web.py`)
- URL local: `http://127.0.0.1:8766`
- **Post-requisito v7.4:** Después de cada journal update → `python _scripts/build_web.py` + `git push` para Vercel

---

## 📁 Bloque 1 Completado — Fundamentos Order Flow ✅
- 4 notas atómicas creadas en `01_WIKI/Order_Flow/Fundamentos/`
  - Auction Market Theory (teoría de subasta)
  - ¿Por qué Order Flow? (ventaja institucional)
  - ¿Qué es la Liquidez? (market makers, spread)
  - Absorción y Agotamiento (reversal signals)
- Todas las imágenes de `/99_ASSETS/curso/` preservadas e integradas
- Enlaces wiki `[[...]]` implementados entre notas relacionadas

## 📁 Bloque 2 Completado — Herramientas Order Flow ✅
- 5 notas atómicas creadas en `01_WIKI/Order_Flow/Herramientas/`
  - Spoofing (manipulación ilegal)
  - Icebergs (órdenes ocultas institucionales)
  - Bookmap (configuración completa Adrianus + 15 imágenes)
  - Deepcharts (plataforma profesional, range bars)
  - Footprint Charts (Bid/Ask, Delta, Volumen, esfuerzo vs resultado)
- 149 imágenes del curso integradas y enlazadas

## 📁 Bloque 3 Completado — Perfiles y Métricas ✅
- 10 notas atómicas creadas en `01_WIKI/Order_Flow/Perfiles_Metricas/`
  - Perfiles de Volumen (VAH/VAL/POC, HVN/LVN, Perfiles D/P/b/B, ILVN)
  - Perfil Delta (delta por nivel de precio)
  - Big Trades (umbrales, absorción, zonas de reacción)
  - CVD Divergencias y Absorciones (divergencias, regla torcerse)
  - VWAP (RTH/ETH/Semanal, setup favorito Adrianus)
  - DOM, Time & Sales, Speed of Tape (Adrianus no usa)
  - COT (Commitment of Traders) — posicionamiento institucional
  - Price Limit (límites CME RTH/ETH, Dynamic Circuit Breaker)
  - Stacked Imbalances (imbalances apilados, Gap Quality, FVG)
  - Perfil TPO (Time Price Opportunity, Single Prints)

## 📁 Bloque 4 Completado — Bias y Zonas ✅
- 5 notas atómicas creadas en `01_WIKI/Order_Flow/Bias_Zonas/`
  - Cómo Determinar Bias Diario (perfil día anterior + compuesto)
  - Cómo Marcar Zonas (VAH/VAL/POC, HVN/LVN, Single Prints)
  - Operar Rangos (Perfil D, parcial en POC, SL a BE)
  - Operar Rupturas (Fakeout vs Aceptación, VA Break & Retest, Momentum)
  - Initial Balance IB (IB 60m/30m, Breakout/Rejection, tamaño IB)

## 📁 Bloque 5 Completado — Setups y Gestión ✅
- **Setups** (18 notas en `01_WIKI/Setups/`)
  - Los Tres Pilares CZC (Contexto, Zona, Confirmación — marco obligatorio)
  - Template Setup (plantilla común operativa)
  - Setup Breakout POC (ruptura POC + retesteo + absorción)
  - Setup Reversal Exhaustion (agotamiento + absorción)
  - Setup Pullback VWAP (retest VWAP + Delta + CVD)
  - Setup Failed Auction (IB Reject + absorción)
  - Setup VAH/VAL Reject + Absorption (mercados balanceados)
  - Setup ILVN Reversal (Inverse LVN)
  - Setup H/L Sweep + Absorption (ICT liquidez + Failed Auction)
  - Setup IB Reject + Absorption (rechazo IBH/IBL)
  - Setup IB Breakout + Continuation (ruptura IB)
  - Setup VAH/VAL Breakout + Continuation (ruptura VA)
  - Setup LVN Continuation (continuación en LVN)
  - Setup Protective Delta Continuation (Delta defensivo)
  - Setup Momentum Continuation (apertura NY)
  - Setup Gap Fill / Gap and Go (Opening Plays)
  - Setup VWAP Reject/Reclaim (modelo favorito Adrianus)
- **Psicología y Gestión** (4 notas en `01_WIKI/Psicologia_Gestion/`)
  - Gestión Riesgo Fondeo (Lucid/Funded Next: 1/10 propio, 1/5 fondeada)
  - Control Emocional & Tilt (detección, protocolo 3 niveles, re-entrada)
  - Plan Trading Diario (rutina pre-market, checklist, revisión post)
  - Journaling Estructurado (métricas cuantitativas, por setup/sesión, conductuales)

## 📁 Bloque 6 Completado — COT, Price Limit, Stacked Imbalances, TPO ✅
- Incluidos en Bloque 3 (Perfiles y Métricas) — 10 notas totales

## 📋 Templates Completados
- `02_BIAS_MENTOR/Template_Bias_Diario.md` — Bias pre-market diario
- `03_TRADES_MENTOR/Template_Trade_Mentor.md` — Análisis trades mentor
- `04_JOURNAL_BACKTEST/Template_Journal_Backtest.md` — Journal backtest
- `05_JOURNAL_REAL/Template_Journal_Real.md` — Journal real

## 📁 06_ANALISIS_MACRO/ — Directorio Oficial Macro (v7.8)
- `01_CALENDARIO_ECONOMICO.md` — Eventos económicos, volatilidad, datos clave semanales
- `02_ANALISIS_SEMANAL.md` — Sesgo semanal, niveles clave, escenarios A/B/C, catalizadores macro
- `03_RESULTADOS_COT.md` — Posicionamiento institucional, flujo smart money, extremos COT
- `04_EARNINGS.md` — Resultados trimestrales, empresas clave, impacto en índices

**Protocolo Semanal (v7.8):**
- **Fase 1 (Kilo / Recolección — Domingos):** Volcar datos de la semana en los 4 `.md` de `06_ANALISIS_MACRO/`
- **Fase 2 (Antigravity / Visuales):** Generar imágenes/calendarios visuales a partir de los `.md` (pendiente programar)

**Formato imágenes:** `YYYY-MM-DD_calendario-semanal.png` o `.webp` en `99_ASSETS/`

## 🛠️ Trabajo de Hoy (2026-11-25) — TAREAS 1-6 COMPLETADAS

### TAREA 1: Auditoría Bloques 1-6 ✅
- **Estado**: Todos los 6 bloques volcados completamente en `01_WIKI/`
- **Total notas creadas**: 58 notas atómicas nuevas + 4 templates
- **Imágenes**: 149 imágenes de `/99_ASSETS/curso/` integradas
- **Enlaces**: Wiki links `[[...]]` entre todas las notas relacionadas

### TAREA 2: Reglas de Sincronización y Enrutamiento v3.0 → v5.0 ✅
Archivos actualizados con reglas obligatorias v5.0 (bandeja única `_raw_json/`, limpieza obligatoria):
1. **`.agent/rules/dstrade-core.md`** — Reglas completas v5.0: Sincronización bidireccional, Optimización imágenes, **Protocolo autónomo `_raw_json/` (bandeja única) + 6 tipos + auto-expansión + .mp4 + limpieza obligatoria (borrar original)**, **Disparadores lenguaje natural**, **Auditoría cruzada automática**
2. **`.kilocoderules`** — Versión Kilo Code con 10 reglas numeradas v5.0 (bandeja única `_raw_json/`, limpieza obligatoria borrar original)
3. **`GEMINI.md`** — Versión Antigravity con mismas reglas v5.0

### TAREA 3: Procesamiento 4 PDFs Análisis Semanal Mentor ✅
- **Entrada**: 4 PDFs en `_raw_json/` (semanas 26-30 oct, 9 nov, 16 nov, 23 nov)
- **Salida**: 4 notas atómicas en `02_BIAS_MENTOR/Analisis_Semanales/` (2026-10-30, 2026-11-09, 2026-11-16, 2026-11-23)
- **Imágenes**: 34 imágenes extraídas y optimizadas en `99_ASSETS/mentor/` (formato WebP)
- **Estructura**: Cada nota con frontmatter YAML, texto extraído por páginas, imágenes embebidas con rutas absolutas

### TAREA 4: Reorganización Apuntes Curso ✅
- `apuntes_extraidos.md` (82 KB, 116 páginas, 149 imágenes) movido a `01_WIKI/Apuntes_Curso/Apuntes_Completos_Curso.md`
- Creado índice `01_WIKI/Apuntes_Curso/00_Indice_Apuntes.md` con enlace a nota completa
- Carpeta `01_WIKI/Apuntes_Curso/` creada para futuros apuntes

### TAREA 5: Limpieza Bandeja Entrada `_raw_json/` ✅
- Eliminados 5 archivos procesados:
  - `Trading.pdf` (46 MB, ya extraído anteriormente)
  - `La Mina - Preparacion semanal 26-30 oct (v3).pdf`
  - `La-Mina-semana-2026-11-09.pdf`
  - `La-Mina-semana-2026-11-16.pdf`
  - `La-Mina-semana-2026-11-23.pdf`
- **`_raw_json/` ahora vacío** — cumple regla de limpieza obligatoria

### TAREA 6: Actualización Reglas v5.0 — Bandeja Única `_raw_json/` + Limpieza Obligatoria ✅
**Archivos actualizados v5.0 (3 archivos sincronizados):**
1. **`.agent/rules/dstrade-core.md`** — Reglas completas v5.0: **Bandeja única `_raw_json/`** (eliminado `_raw_assets/`), 6 tipos auto-clasificación, auto-expansión Wiki, soporte `.mp4` con transcripción `faster_whisper`, **limpieza obligatoria BORRAR ORIGINAL** (no mover a `_procesados/`, eliminar inmediatamente)
2. **`.kilocoderules`** — Versión Kilo Code con 10 reglas v5.0 (bandeja única `_raw_json/`, limpieza = borrar original)
3. **`GEMINI.md`** — Versión Antigravity con mismas reglas v5.0

**Cambios clave v5.0:**
- **Bandeja única**: `_raw_json/` (se elimina `_raw_assets/`, todo entra aquí)
- **Limpieza = ELIMINAR**: Procesado → borra archivo original de `_raw_json/` (no mover, no copiar)
- **Disparadores lenguaje natural**: "analiza mis trades" → auditoría auto; "te he subido esto a raw json" → procesa bandeja auto
- **Auto-clasificación 6 tipos**: Backtest, Real, Análisis Semanal, Bias Diario, Operaciones Mentor, Apuntes Teóricos
- **Auto-expansión Wiki**: Si no encaja → crea subcarpeta en `01_WIKI/`, actualiza `00_HOME.md` y tabla enrutamiento
- **Soporte `.mp4`**: Transcripción `faster_whisper` → clasifica y procesa → elimina original

## 🎯 Próximos Pasos (Fase 3-5)
1. **Fase 3** — Flujo Operativo Diario: Usar templates en operativa real, crear índices (`00_Indice_Bias.md`, `00_Indice_Trades_Mentor.md`)
2. **Fase 4** — Journal Profesional: Backtest sistemático con plantillas, estadísticas por setup/sesión
3. **Fase 5** — Automatización: `_scripts/ingest_trades.py` para ATAS/CSV, métricas automáticas (winrate, PF, expectancy)
4. **Web Local**: Mejoras UX, Dataview integration, alertas de riesgo

---

## 🎨 TAREA 7: Rediseño DARK PREMIUM + Refactor Visual Wiki ✅ (2026-11-25)

### 7.1 Interfaz Web `index.html` — Identidad DARK PREMIUM
- **Paleta estricta**: `#151B26` (fondo), `#FFFFFF` (titulares), `#E06E47` (acento), `#A0AAB8`/`#CBD5E1` (texto secundario)
- **Tipografía editorial**: Montserrat 800 (H1 uppercase), Inter (texto), JetBrains Mono (código/datos)
- **Sidebar limpio**: Divisor mínimo `rgba(255,255,255,0.06)`, nota activa con marcador `#E06E47`
- **Mermaid.js nativo**: Tema dark configurado (`#151B26`, nodos `#FFFFFF`/`#E06E47`)
- **Sin glassmorphism/degradados/sombras** — Solo espacio, jerarquía tipográfica y bordes `rgba(255,255,255,0.06)`

### 7.2 Refactor Visual Wiki (`01_WIKI/`) — Formato Didáctico Escaneable
**Notas refactorizadas (visuales, sin muros de texto):**
- **Fundamentos (4)**: Auction Market Theory, Por Qué Order Flow, Qué es Liquidez, Absorción y Agotamiento
- **Perfiles y Métricas (3)**: Perfiles de Volumen, CVD Divergencias, VWAP
- **Setups (3)**: Los Tres Pilares CZC, Template Setup, Setup Breakout POC, Setup Reversal Exhaustion

**Estándares aplicados por nota:**
- **Cero muros de texto**: Máx. 2-3 líneas/párrafo
- **Titulares editoriales**: Conceptos directos ("Auction Market Theory" vs "Introducción a...")
- **Mermaid obligatorio**: Flujos, causa-efecto, secuencias (tema dark)
- **Tablas compactas**: Comparativas, checklists, resúmenes parámetros
- **Secuencias paso a paso**: `1 → 2 → 3` con `<div class="step-seq">`
- **Bloques clave**: `<div class="key-rule">` para reglas en 1-2 frases
- **Tags visuales**: `<span class="tag-bid">BID</span>`, `<span class="tag-ask">ASK</span>`, `<span class="tag-absorption">ABSORCIÓN</span>`
- **Template nota tipo**: Frontmatter YAML + Resumen 1 frase + Visual (Mermaid/Tabla/Step-seq) + REGLA CLAVE + Enlaces

### 7.3 Reglas v6.0 — DARK PREMIUM en 4 Archivos
| Archivo | Sección Nueva |
|---------|---------------|
| `.agent/rules/dstrade-core.md` | **Sección 8**: Estándares Visuales/Didácticos (paleta, tipografía, principios, template) |
| `.kilocoderules` | **Sección 11**: Estándares DARK PREMIUM (paleta, tipografía, principios, template) |
| `GEMINI.md` | **Sección 8**: Estándares DARK PREMIUM (paleta, tipografía, principios, template) |
| `.agent/skills/dstrade-wiki/SKILL.md` | **Sección 4**: Estándares DARK PREMIUM (paleta, tipografía, principios, template nota) |

**Reglas nuevas obligatorias:**
- **Cero muros de texto**: Máx. 2-3 líneas/párrafo
- **Mermaid obligatorio**: Flujos, causa-efecto, secuencias
- **Tags visuales**: `tag-bid`, `tag-ask`, `tag-absorption`
- **Bloques clave**: `key-rule` para reglas en 1-2 frases
- **Template nota**: Frontmatter + Resumen 1 frase + Visual (Mermaid/Tabla/Step-seq) + REGLA CLAVE + Enlaces

---

## 🛠️ TAREA 16: Automatización Macro Semanal v1.0 ✅ (2026-12-07)

### 16.1 Refactor de Scripts de Procesamiento
- **`_scripts/procesar_datos_semanales.py`**:
  - Detecta automáticamente fecha `YYYY-MM-DD` del nombre del archivo en `_raw_json/`.
  - Split robusto por bloques `## CONTEXTO`, `## CALENDARIO`, `## EARNINGS`, `## COT`.
  - Limpieza automática de términos "institucional/es" (Regla Suprema).
  - Actualización inteligente en `06_ANALISIS_MACRO/`: reemplaza sección si existe o añade al final bajo el encabezado exacto `## Semana del YYYY-MM-DD`.
  - Cumple protocolo v5.0: limpieza de bandeja (borrar original), commit y push automático.
- **`_scripts/generar_pdf_semanal.py`**:
  - Búsqueda exacta por encabezado `## Semana del YYYY-MM-DD` en los 4 archivos macro.
  - Renderizado HTML con estética **DARK PREMIUM** (Montserrat, Inter, JetBrains Mono).
  - Generación de PDF profesional `99_ASSETS/YYYY-MM-DD_Analisis-Semanal-DSTRADE.pdf` mediante Playwright.
  - Soporte para detección automática de la fecha más reciente si no se pasa por argumento.

### 16.2 Archivos Macro Vinculados
- `01_CALENDARIO_ECONOMICO.md`
- `02_EARNINGS.md`
- `03_CONTEXTO_SEMANAL.md`
- `04_COT.md`

---

## 🎯 Próximos Pasos (Fase 3-5)
1. **Fase 3** — Flujo Operativo Diario: Usar templates en operativa real, crear índices (`00_Indice_Bias.md`, `00_Indice_Trades_Mentor.md`)
2. **Fase 4** — Journal Profesional: Backtest sistemático con plantillas, estadísticas por setup/sesión
3. **Fase 5** — Automatización: `_scripts/ingest_trades.py` para ATAS/CSV, métricas automáticas (winrate, PF, expectancy)
4. **Web Local**: Dataview integration, alertas de riesgo, métricas en tiempo real

---

## 🛠️ TAREA 8: Instalación Skills Ahorro Tokens ✅ (2026-11-25)

### 8.1 Skills Instaladas Globalmente (Kilo Code + Antigravity)

| Skill | Repositorio | Sub-skills | Función Principal |
|-------|-------------|------------|-------------------|
| **caveman** | `JuliusBrussee/caveman` | 22 sub-skills | Ahorro tokens: compresión, exploración, evidencia, review, stats, safe-refactor, surgical-patch, ultracave, megacave, lean-build, investigate-first, verify-and-stop |
| **ponytail** | `DietrichGebert/ponytail` | 6 sub-skills | Ahorro tokens: audit, debt, gain, help, review |

### 8.2 Instalación Verificada

**Kilo Code** (`X:\DSTRADE\.agents\skills\`):
- 28 skills copiadas (caveman: 14 + cavecrew + investigate-first + lean-build + migration + megacave + safe-refactor + surgical-patch + ultracave + verify-and-stop + ponytail: 6)

**Antigravity** (`C:\Users\Samsung\AppData\Roaming\antigravity\.agents\skills\`):
- 28 skills copiadas (misma estructura, sincronizada desde Kilo Code)

### 8.3 Beneficios Esperados
- **Compresión de contexto**: caveman-compress, caveman-optimize
- **Exploración eficiente**: caveman-explore, caveman-discover, investigate-first
- **Evidencia y review**: caveman-evidence-review, caveman-review, ponytail-audit, ponytail-review
- **Stats y tracking**: caveman-stats, ponytail-gain, ponytail-debt
- **Refactoring seguro**: safe-refactor, surgical-patch
- **Modos ultra**: ultracave, megacave, lean-build

---

## 🛠️ TAREA 9: Regla Eficiencia Tokens (CAVEMAN + PONYTAIL) ✅ (2026-11-25)

### 9.1 Nueva Regla Permanente Añadida a 3 Archivos Core

**Archivos actualizados:**
1. **`.agent/rules/dstrade-core.md`** — Sección 9: Regla Eficiencia Tokens
2. **`.kilocoderules`** — Sección 12: Regla Eficiencia Tokens
3. **`GEMINI.md`** — Sección 9: Regla Eficiencia Tokens

### 9.2 Contenido de la Regla (v6.0 + Token Efficiency)

| Comportamiento | Skill | Regla |
|----------------|-------|-------|
| **Cero relleno conversacional** | Caveman | Prohibido saludar, narrar pasos, repetir al final. Responde ultra-conciso, frases cortas, listas densas, símbolos (`→`, `+`, `-`). |
| **Mínimo código / cero sobreingeniería** | Ponytail | Reutiliza lo existente, cambio mínimo necesario, sin funciones/wrappers/archivos extra. |
| **Excepción de claridad** | Ambos | Rutas, comandos exactos, datos Order Flow y explicaciones completas **solo si el usuario lo pide explícitamente** (auditoría/explicación detallada). |

### 9.3 Versión Actualizada
- **Archivos core**: v6.0 + Token Efficiency
- **Sincronización**: 3 archivos idénticos en regla de tokens
- **Aplicación**: Automática en **cada interacción** (sin invocación manual)

---

## 🎯 Próximos Pasos (Fase 3-5)
1. **Fase 3** — Flujo Operativo Diario: Usar templates en operativa real, crear índices (`00_Indice_Bias.md`, `00_Indice_Trades_Mentor.md`)
2. **Fase 4** — Journal Profesional: Backtest sistemático con plantillas, estadísticas por setup/sesión
3. **Fase 5** — Automatización: `_scripts/ingest_trades.py` para ATAS/CSV, métricas automáticas (winrate, PF, expectancy)
4. **Web Local**: Dataview integration, alertas de riesgo, métricas en tiempo real---

## 🛠️ TAREA 10: Journal v2.0 — Silent Registry + Monthly Folders + Summaries ✅ (2026-11-25)

### 10.1 Regla v7.0 — Registro Silencioso y Objetivo (3 archivos core)
**Archivos actualizados v7.0:**
1. **`.agent/rules/dstrade-core.md`** — Sección 10: Registro Silencioso y Objetivo
2. **`.kilocoderules`** — Sección 13: Registro Silencioso y Objetivo
3. **`GEMINI.md`** — Sección 10: Registro Silencioso y Objetivo

**Contenido:** Prohibido diagnosticar al registrar trades. Solo: optimizar imágenes, estructurar lo explicado (CZC + gestión), calcular datos objetivos (Activo, Contratos, SL pts, Riesgo $, R, PnL $), responder en 3-4 líneas con números. Auditoría solo bajo demanda explícita.

### 10.2 Estructura Journal v2.0 — Carpetas Mensuales + Resúmenes
**Nueva organización:**
- `04_JOURNAL_BACKTEST/YYYY-MM/` + `00_RESUMEN_BACKTEST.md`
- `05_JOURNAL_REAL/YYYY-MM/` + `00_RESUMEN_REAL.md`

**Trades migrados a `2026-09/`:**
- `2026-09-02_VWAP_Absorcion_VAH_BE.md` (BE, +$30 parcial)
- `2026-09-02_VWAP_Absorcion_Composite_BE.md` (BE, $0)

**Resúmenes creados:**
- `00_RESUMEN_BACKTEST.md`: 2 trades, 0% WR, 0R, +$30 PnL, tabla mensual 2026-09, registro maestro con enlaces Wiki
- `00_RESUMEN_REAL.md`: Preparado a cero, listo para trades reales

### 10.3 Web Soporta Carpetas Anidadas
- `server.py` y `index.html` ya renderizan recursivamente carpetas anidadas (`04_JOURNAL_BACKTEST` → `2026-09` → trades)

---

## 🎯 Próximos Pasos (Fase 3-5)
1. **Fase 3** — Flujo Operativo Diario: Usar templates en operativa real, crear índices (`00_Indice_Bias.md`, `00_Indice_Trades_Mentor.md`)
2. **Fase 4** — Journal Profesional: Backtest sistemático con plantillas, estadísticas por setup/sesión
3. **Fase 5** — Automatización: `_scripts/ingest_trades.py` para ATAS/CSV, métricas automáticas (winrate, PF, expectancy)
4. **Web Local**: Dataview integration, alertas de riesgo, métricas en tiempo real
---

## 🛠️ TAREA 11: Puente Telegram Bot → `_raw_json/` ✅ (2026-11-25)

### 11.1 Script Principal: `_scripts/telegram_bridge.py`
- **Polling** cada 3 segundos (sin webhooks, sin librerías pesadas, solo `requests`)
- **Usuario autorizado**: `ALLOWED_USER_ID = 6519651464` (bloquea a cualquiera más)
- **Guarda en `_raw_json/`** con prefijo timestamp `YYYYMMDD_HHMMSS_`:
  - **Imágenes** (photo + document): mantiene extensión original (`.png`/`.jpg`) → `YYYYMMDD_HHMMSS_img.jpg` / `YYYYMMDD_HHMMSS_doc.png`
  - **Texto / Caption**: `YYYYMMDD_HHMMSS_nota.txt` (mismo prefijo que la imagen para vincular explicación)
  - **Notas de voz / Audio**: `YYYYMMDD_HHMMSS_audio.ogg` / `.mp3`
  - **Video**: `YYYYMMDD_HHMMSS_video.mp4`
- **Confirmación en chat**: Responde `"✅ Guardado en _raw_json"` con lista de archivos
- **Limpieza automática**: No acumula basura, solo guarda y confirma

### 11.2 Autoarranque Invisible (Windows)
- **`_scripts/iniciar_bridge.vbs`**: Ejecuta `telegram_bridge.py` con `pythonw.exe` (sin ventana negra/consola)
- Busca `pythonw.exe` en rutas comunes + PATH
- **Acceso directo en `shell:startup`**: `DSTRADE Telegram Bridge.lnk` → `wscript.exe "X:\DSTRADE\_scripts\iniciar_bridge.vbs"`
- **Script de creación**: `_scripts/crear_acceso_inicio.ps1` (ejecutado y verificado)

### 11.3 Archivos Creados
| Archivo | Función |
|---------|---------|
| `_scripts/telegram_bridge.py` | Bot principal (polling, descarga, guardado) |
| `_scripts/iniciar_bridge.vbs` | Launcher invisible (pythonw.exe) |
| `_scripts/crear_acceso_inicio.ps1` | Crea acceso directo en shell:startup |
| `shell:startup\DSTRADE Telegram Bridge.lnk` | Auto-arranque al encender Windows |

---

## 🎯 Próximos Pasos (Fase 3-5)
1. **Fase 3** — Flujo Operativo Diario: Usar templates en operativa real, crear índices (`00_Indice_Bias.md`, `00_Indice_Trades_Mentor.md`)
2. **Fase 4** — Journal Profesional: Backtest sistemático con plantillas, estadísticas por setup/sesión
3. **Fase 5** — Automatización: `_scripts/ingest_trades.py` para ATAS/CSV, métricas automáticas (winrate, PF, expectancy)
4. **Web Local**: Dataview integration, alertas de riesgo, métricas en tiempo real
---

## 🛠️ TAREA 12: Journal v2.1 — Paquetes Telegram + v7.1 Rules + Resúmenes ✅ (2026-11-25)

### 12.1 Reglas v7.1 — Procesamiento Paquetes Telegram (3 archivos core)
**Archivos actualizados v7.1:**
1. **`.agent/rules/dstrade-core.md`** — Sección 11: Reglas de Procesamiento de Paquetes Telegram
2. **`.kilocoderules`** — Sección 14: Reglas de Procesamiento de Paquetes Telegram
3. **`GEMINI.md`** — Sección 11: Reglas de Procesamiento de Paquetes Telegram

**Nuevas reglas v7.1:**
- **Agrupación por prefijo**: Archivos con mismo `YYYYMMDD_HHMMSS_` se agrupan (álbumes/media groups)
- **Transcripción audio**: `.ogg`/`.mp3` → transcripción automática con `faster_whisper` antes de redactar ficha
- **Registro silencioso**: Prohibido diagnosticar al registrar. Solo optimizar, estructurar (CZC+gestión), calcular métricas objetivas, responder 3-4 líneas con números
- **Auditoría bajo demanda**: Solo se ejecuta cuando el usuario lo pide explícitamente (ej. "analiza mis 50 trades")

### 12.2 Estructura Journal v2.1 — Carpetas Mensuales + Resúmenes (Verificada)
**Organización confirmada:**
- `04_JOURNAL_BACKTEST/2026-09/` → 2 trades (2026-09-02) con métricas objetivas completas
- `05_JOURNAL_REAL/2026-09/` → Preparado para trades reales
- **Resúmenes operativos:**
  - `00_RESUMEN_BACKTEST.md`: 2 trades, 0% WR, 0R, +$30 PnL, tabla mensual 2026-09, registro maestro con enlaces Wiki
  - `00_RESUMEN_REAL.md`: Preparado a cero, listo para trades reales
- **Métricas objetivas en frontmatter**: `contratos`, `puntos_sl`, `riesgo_usd`, `resultado_r_num`, `pnl_usd`

### 12.3 Reglas v7.1 en 3 Archivos Core
| Archivo | Sección Nueva |
|---------|---------------|
| `.agent/rules/dstrade-core.md` | **Sección 11**: Reglas de Procesamiento de Paquetes Telegram |
| `.kilocoderules` | **Sección 14**: Reglas de Procesamiento de Paquetes Telegram |
| `GEMINI.md` | **Sección 11**: Reglas de Procesamiento de Paquetes Telegram |

---

## 🎯 Próximos Pasos (Fase 3-5)
1. **Fase 3** — Flujo Operativo Diario: Usar templates en operativa real, crear índices (`00_Indice_Bias.md`, `00_Indice_Trades_Mentor.md`)
2. **Fase 4** — Journal Profesional: Backtest sistemático con plantillas, estadísticas por setup/sesión
3. **Fase 5** — Automatización: `_scripts/ingest_trades.py` para ATAS/CSV, métricas automáticas (winrate, PF, expectancy)
4. **Web Local**: Dataview integration, alertas de riesgo, métricas en tiempo real
---

## 🛠️ TAREA 13: Fix Bot Telegram — Bucle Infinito + Archivos Corruptos ✅ (2026-11-25)

### 13.1 Problema Detectado
- Bot en bucle infinito descargando archivos corruptos (0 bytes) en `_raw_json/`
- Offset no avanzaba correctamente → mismo mensaje reprocesado infinitamente
- Descarga binaria sin verificación → archivos de 0 bytes
- `sendMessage` con `parse_mode=HTML` fallaba con guiones bajos en nombres de archivo
- Múltiples instancias `pythonw.exe` corriendo simultáneamente

### 13.2 Fixes Aplicados en `_scripts/telegram_bridge.py` (v4.1)

| Fix | Descripción |
|-----|-------------|
| **Offset inmediato** | `offset = update_id + 1` + `save_offset()` **inmediatamente** tras leer cada update (antes de procesar) |
| **Descarga binaria verificada** | `download_file`: verifica `status_code == 200`, `len(content) > 0`, guarda en `"wb"`, verifica `st_size > 0` |
| **Singleton lock robusto** | Socket en `127.0.0.1:47291` con `SO_EXCLUSIVEADDRUSE` (Windows) para bloqueo real |
| **Media groups limpios** | Diccionario `{media_group_id: {prefix, file_count, saved_files, last_update}}` → mismo prefijo `YYYYMMDD_HHMMSS_01.ext`... |
| **Vinculación audio/texto** | Ventana **180s** → audio/texto posterior hace `append` en mismo prefijo |
| **Confirmación única** | Debounce **2s** → una sola respuesta por grupo (texto plano, sin `parse_mode`) |
| **Offset inmediato + persistente** | `offset = update_id + 1` + `save_offset()` **antes** de procesar mensaje |
| **Descarga binaria verificada** | Verifica `status_code == 200`, `len(content) > 0`, guarda en `"wb"`, verifica `st_size > 0` |
| **Log de errores** | `_scripts/bridge.log` con `logging` (rotación automática) |
| **Sin `parse_mode`** | `sendMessage` en texto plano para evitar errores con `_` |
| **Limpieza automática** | `_raw_json/` limpio tras cada procesamiento |

### 13.3 Limpieza y Reinicio
- Eliminados **9 archivos corruptos (0 bytes)** de `_raw_json/`
- Offset reseteado a `-1` → cola limpiada → nuevo offset `657205177`
- Instancia única limpia arrancada con `iniciar_bridge.vbs` (pythonw.exe PID 4716)
- `_raw_json/` **vacío** y listo
- Log limpio en `_scripts/bridge.log`

### 13.4 Verificación Post-Fix
- ✅ Offset `.tg_offset = 657205177` (avanzado correctamente)
- ✅ `_raw_json/` **vacío** (sin basura)
- ✅ `bridge.log` limpio (sin errores)
- ✅ Singleton lock activo (puerto 47291)
- ✅ Bot corriendo en background (`pythonw.exe` PID 4716)
- ✅ Cola de Telegram limpia (`getUpdates` → result: [])
- ✅ Bot listo para recibir mensajes/imágenes/audios

---

## 🎯 Próximos Pasos (Fase 3-5)
1. **Fase 3** — Flujo Operativo Diario: Usar templates en operativa real, crear índices (`00_Indice_Bias.md`, `00_Indice_Trades_Mentor.md`)
2. **Fase 4** — Journal Profesional: Backtest sistemático con plantillas, estadísticas por setup/sesión
3. **Fase 5** — Automatización: `_scripts/ingest_trades.py` para ATAS/CSV, métricas automáticas (winrate, PF, expectancy)
4. **Web Local**: Dataview integration, alertas de riesgo, métricas en tiempo real
---

## 🛠️ TAREA 14: Debounce 30s + Procesamiento Trades _raw_json/ ✅ (2026-11-25)

### 14.1 Ajuste Debounce a 30 Segundos
- **Cambio:** `DEBOUNCE_SEC` de 3 → **30 segundos** en `_scripts/telegram_bridge.py`
- **Ubicaciones actualizadas:** 4 definiciones (líneas 38, 64, 82, uso en Timer y log)
- **Efecto:** Ventana de 30s para agrupar fotos/audios/textos en un mismo bloque antes de confirmar

### 14.2 Procesamiento de Trades en `_raw_json/`
**Trades procesados (2):**

| Trade | Tipo | Fecha/Hora | Setup | Resultado | Detalles |
|-------|------|------------|-------|-----------|----------|
| 1 | Backtest | 2026-11-25 15:17 | VWAP Absorción VAH | LOSS (-1.0R, -$30) | 3 fotos + nota, SL 15pts, 1 contrato, $75 riesgo |
| 2 | Real | 2026-11-25 17:03 | VWAP Pullback | BE (0.0R, $0) | 5 fotos + nota, SL 50pts, 1 contrato, $50 riesgo |

### 14.3 Procesamiento v7.1 Completado
- **Optimización imágenes:** 8 archivos → WebP en `99_ASSETS/backtest/` (3) y `99_ASSETS/real/` (5)
- **Journal entries:** 
  - `04_JOURNAL_BACKTEST/2026-11/2026-11-25_1517_VWAP_Absorción_VAH_LOSS.md`
  - `05_JOURNAL_REAL/2026-11/2026-11-25_1703_VWAP_Pullback_BE.md`
- **Métricas frontmatter:** `contratos`, `puntos_sl`, `riesgo_usd`, `resultado_r_num`, `pnl_usd`
- **Resúmenes actualizados:**
  - `00_RESUMEN_BACKTEST.md`: 1 trade, 0% WR, -1.0R, -$30
  - `00_RESUMEN_REAL.md`: 1 trade, 100% BE, 0.0R, $0
- **Limpieza:** `_raw_json/` **vacío** tras procesamiento

### 14.4 Verificación Bot Telegram
- **Debounce:** 30s (log: "Debounce: 30s")
- **Singleton lock:** Puerto 47291 LISTENING (PID 21692)
- **Offset:** `.tg_offset = 657205195` (avanzado)
- **_raw_json/:** **Vacío** tras procesamiento
- **bridge.log:** Limpio (sin errores)
- **Cola Telegram:** Vacía (`getUpdates` → `result: []`)

---

## 🎯 Próximos Pasos (Fase 3-5)
1. **Fase 3** — Flujo Operativo Diario: Usar templates en operativa real, crear índices (`00_Indice_Bias.md`, `00_Indice_Trades_Mentor.md`)
2. **Fase 4** — Journal Profesional: Backtest sistemático con plantillas, estadísticas por setup/sesión
3. **Fase 5** — Automatización: `_scripts/ingest_trades.py` para ATAS/CSV, métricas automáticas (winrate, PF, expectancy)
4. **Web Local**: Dataview integration, alertas de riesgo, métricas en tiempo real
---

## 🛠️ TAREA 15: Corrección Trade + Reglas v7.2 + Web Dashboard Ligero ✅ (2026-11-25)

### 15.1 Corrección Inmediata Trade 2026-11-25
- **Movido a Real:** Trade de 2026-11-25 15:17 movido de `04_JOURNAL_BACKTEST/` a `05_JOURNAL_REAL/2026-11/`
- **Resúmenes actualizados:** Backtest queda en 0 trades; Real pasa a 2 trades (LOSS -1.0R / BE 0.0R)
- **Archivos movidos:**
  - `2026-11-25_1517_VWAP_Absorcion_VAH_LOSS.md` → `05_JOURNAL_REAL/2026-11/2026-11-25_T1_NY_VWAP-Absorcion_VAH_LOSS.md`
  - `2026-11-25_1703_VWAP_Pullback_BE.md` → `2026-11-25_T2_NY_VWAP-Pullback_BE.md`

### 15.2 Reglas v7.2 (Clasificación + Nombres + Imágenes) en 3 Archivos
| Archivo | Sección Nueva |
|---------|---------------|
| `.agent/rules/dstrade-core.md` | **Sección 12**: Clasificación Real vs Backtest, Nombres Limpios, Frontmatter, Imágenes Obligatorias |
| `.kilocoderules` | **Sección 15**: Mismas reglas v7.2 |
| `GEMINI.md` | **Sección 12**: Mismas reglas v7.2 |

**Reglas clave v7.2:**
- **Real vs Backtest:** Detecta "real", "cuenta real", "prop", "fondeada", "hoy" → Real; solo "backtest"/"backtesting" → Backtest
- **Nombres limpios:** `YYYY-MM-DD_T{N}_{Sesion}_{Setup}_{Resultado}.md` (ej: `2026-09-02_T1_NY_VWAP-VAH_+2.5R.md`)
- **Frontmatter obligatorio:** `fecha`, `hora`, `sesion` (Londres|NY|Asia), `tipo` (Real|Backtest), `activo`, `contratos`, `puntos_sl`, `riesgo_usd`, `resultado_r_num`, `pnl_usd`
- **Imágenes obligatorias:** Sección `## Capturas` con `![Captura 1](../../99_ASSETS/...)`

### 15.3 Web Dashboard Ligero (index.html + server.py)
- **Lightbox:** Modal con zoom al hacer clic en cualquier imagen (navegación ←/→, contador)
- **Sidebar limpio:** Trades se muestran como `Día DD · T{N} · Sesión · Resultado`
- **Dashboard en resúmenes** (`00_RESUMEN_BACKTEST.md` / `00_RESUMEN_REAL.md`):
  - **Arriba:** KPIs (Trade Count, Winrate % con arco, Avg Win/Loss, Winstreak) + **Radar 5 ejes** (0-100) + **Curva Equity ($)**
  - **Abajo:** Performance & Risk (Londres vs NY) + **Calendario Mensual PnL** (Lun-Dom + Total semanal, clicable) + **Tabla Maestra** clicable

### 15.4 Archivos Técnicos Actualizados
- `index.html` (~655 líneas): Lightbox modal, dashboard SVG/JS nativo, sidebar limpio (`Día DD · T{N} · Sesión · Resultado`)
- `_scripts/server.py`: Sirve `/99_ASSETS/` correctamente, API `/api/file` y `/api/tree` funcionando
- `_scripts/telegram_bridge.py`: Debounce 30s, singleton lock robusto, media groups, vinculación audio/texto (180s), offset inmediato

### 15.5 Verificación Final
- ✅ Trade 2026-11-25 15:17 (VWAP Absorción VAH LOSS -1.0R) movido a Backtest/2026-09 como T3
- ✅ Trade 2026-11-25 17:03 (VWAP Pullback BE 0.0R) queda en Real como T1
- ✅ Resúmenes cuadrados: Backtest 3 trades (2 BE, 1 LOSS, -1.0R), Real 1 trade (BE, 0.0R)
- ✅ Nombres limpios v7.2: `YYYY-MM-DD_T{N}_Sesion_Setup_Resultado.md` (T1/T2/T3, Sesión NY/Londres/Asia)
- ✅ Imágenes `.webp` incrustadas en fichas (`## Capturas` con rutas `../../99_ASSETS/...`)
- ✅ Reglas v7.2 en 3 archivos core (`.agent/rules/dstrade-core.md`, `.kilocoderules`, `GEMINI.md`)
- ✅ Web: Lightbox funcional, sidebar limpio (`Día DD · T{N} · Sesión · Resultado`), dashboard SVG/JS nativo
- ✅ Bot Telegram: Debounce 30s, singleton lock 47291, offset 657205195, `_raw_json/` vacío

---

## 🛠️ TAREA 17: Integración Webhooks Discord Manual v7.17 ✅ (2026-12-08)

### 17.1 Configuración de Seguridad `.env`
- **`.env` protegido**: Añadido/Verificado en `.gitignore` para no subir webhooks sensibles a GitHub.
- Configuradas 4 variables con los webhooks oficiales de Discord:
  - `DISCORD_WEBHOOK_ANALISIS`
  - `DISCORD_WEBHOOK_CALENDARIO_MENSUAL`
  - `DISCORD_WEBHOOK_COT`
  - `DISCORD_WEBHOOK_EARNINGS`

### 17.2 Script de Publicación: `_scripts/publicar_discord.py`
- Creado script modular en Python puro sin dependencias externas complejas.
- **Detección**: Extrae la semana más reciente automáticamente de `06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md`.
- **Limpieza**: Filtra términos "institucional/es" e imágenes Markdown (`![]()`).
- **Formateo**: Maneja límites de Discord (divide mensajes >1950 caracteres si es necesario).
- **Envíos Mapeados**:
  - `ANALISIS` → Contexto + Calendario + Imagen Calendario (+ PDF opcional).
  - `COT` → COT en texto.
  - `EARNINGS` → Earnings + Imagen Earnings.
  - `CALENDARIO MENSUAL` → Imagen Mensual (opcional).
- **Parámetros**: Soporta `--con-pdf` y `--mensual`.

### 17.3 Reglas v7.17
- Sincronizados `.kilocoderules`, `.agent/rules/dstrade-core.md` y `GEMINI.md` especificando que la publicación en Discord es 100% manual a demanda del usuario.

---

## 🎯 Próximos Pasos (Fase 3-5)
1. **Fase 3** — Flujo Operativo Diario: Usar templates en operativa real, crear índices (`00_Indice_Bias.md`, `00_Indice_Trades_Mentor.md`)
2. **Fase 4** — Journal Profesional: Backtest sistemático con plantillas, estadísticas por setup/sesión
3. **Fase 5** — Automatización: `_scripts/ingest_trades.py` para ATAS/CSV, métricas automáticas (winrate, PF, expectancy)
4. **Web Local**: Dataview integration, alertas de riesgo, métricas en tiempo real
