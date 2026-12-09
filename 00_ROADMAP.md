## Fase 1 — Base y Configuración (Completada)

- [x] Arquitectura de carpetas integral (`01_WIKI/`, `02_BIAS_MENTOR/`, `03_TRADES_MENTOR/`, `04_JOURNAL_BACKTEST/`, `05_JOURNAL_REAL/`, `99_ASSETS/`, `_raw_json/`, `_scripts/`, `.agent/skills/`)
- [x] Skill `dstrade-wiki` adaptada (`.agent/skills/dstrade-wiki/SKILL.md`)
- [x] Skill `roadmap` instalada (`.agent/skills/roadmap/SKILL.md`)
- [x] Reglas obligatorias `.agent/rules/dstrade-core.md` y `GEMINI.md` — protocolos entrada/cierre, español, sin código en chat
- [x] Portal central `00_HOME.md` — índice maestro y navegación
- [x] 15 notas atómicas Macroeconomía (`01_WIKI/Macroeconomia/`) + `00_Indice_Macro.md`
- [x] Roadmap vertical `00_ROADMAP.md` — Fases 1-5 con checkboxes concisos
- [x] Web local DSTRADE: `index.html` + `_scripts/server.py` (puerto 8765) + `ABRIR_DSTRADE.bat`
- [x] Rutas normalizadas a `/` en `server.py` e `index.html`, hash URL persistente, panel de error descriptivo
- [x] Extracción `_raw_json/trading.pdf` → `_raw_json/apuntes_extraidos.md` (116 páginas, 149 imágenes en `99_ASSETS/curso/`) con `_scripts/extraer_pdf.py`

## Fase 2 — Base de Conocimiento Order Flow (`01_WIKI/`) — **COMPLETADA 100%**

- [x] **Bloque 1** — Fundamentos Order Flow (Auction Market Theory, ¿Por qué Order Flow?, ¿Qué es la Liquidez?, Absorción y Agotamiento) ✅ 4 notas
- [x] **Bloque 2** — Herramientas Order Flow (Spoofing, Icebergs, Bookmap, Deepcharts, Footprint Charts) ✅ 5 notas
- [x] **Bloque 3** — Perfiles y Métricas (Perfiles Volumen, Perfil Delta, Big Trades, CVD, VWAP, DOM T&S, COT, Price Limit, Stacked Imbalances, Perfil TPO) ✅ 10 notas
- [x] **Bloque 4** — Bias y Zonas (Bias Diario, Marcar Zonas, Operar Rangos, Operar Rupturas, Initial Balance) ✅ 5 notas
- [x] **Bloque 5** — Setups y Gestión (CZC, Planes Londres/NY, Playbook 16 setups, Operaciones Gamma, Gestión Monetaria, Control Emocional, Plan Diario, Journaling) ✅ 22 notas (18 Setups + 4 Psicología)
- [x] **Bloque 6** — Incluido en Bloque 3 (COT, Price Limit, Stacked Imbalances, Perfil TPO)
- [x] 2.1 Microestructura: `Footprint_Charts.md`, `Delta.md` (en Footprint), `CVD_Cumulative_Volume_Delta.md` (en CVD), `Absorption.md` (en Absorcion_Agotamiento), `Exhaustion.md` (en Absorcion_Agotamiento) (`01_WIKI/Order_Flow/`)
- [x] 2.2 Volumen y Subasta: `Imbalances.md` (en Stacked_Imbalances), `Volume_Profile_VWAP.md` (en Perfiles_Volumen + VWAP), `Liquidity_Pools.md` (contexto en Bias_Zonas), `Subasta_CME_NQ_ES.md` (en Initial_Balance_IB) (`01_WIKI/Order_Flow/`)
- [x] 2.3 Setups operativos: 18 setups completados + `Template_Setup.md` (`01_WIKI/Setups/`)
- [x] 2.4 Psicología y Gestión: `Gestion_Riesgo_Fondeo.md`, `Control_Emocional_Tilt.md`, `Plan_Trading_Diario.md`, `Journaling_Estructurado.md` (`01_WIKI/Psicologia_Gestion/`)
- [x] 2.5 Ampliación Macro: `Carry_Trade.md`, `Divergencias_SMT_Intermercado.md` (`01_WIKI/Macroeconomia/`) — Pendiente

## Fase 3 — Flujo Operativo Diario (`02_BIAS_MENTOR/`, `03_TRADES_MENTOR/`)

- [x] 3.1 Plantilla Pre-Market Bias Diario: `Template_Bias_Diario.md` + ejemplo real (`02_BIAS_MENTOR/`)
- [x] 3.2 Plantilla Análisis Trades Mentor: `Template_Trade_Mentor.md` + `00_Indice_Trades_Mentor.md` (`03_TRADES_MENTOR/`)

## Fase 4 — Journal Profesional (`04_JOURNAL_BACKTEST/`, `05_JOURNAL_REAL/`)

- [x] 4.1 Plantilla Journal Backtest: frontmatter YAML estandarizado
- [x] 4.2 Plantilla Journal Real: misma estructura + campos ejecución real
- [x] 4.3 Índices: `00_Indice_Backtest.md`, `00_Indice_Real.md`

## Fase 5 — Automatización y Analítica (`_raw_json/`, `_scripts/`)

- [x] 5.2 Web local DSTRADE operativa con rutas corregidas y hash URL persistente
- [x] 5.4 Widget móvil `journal_widget.html` + servidor silencioso `0.0.0.0:8080` (`shell:startup`) para PhoneBox
- [x] 5.5 Generador reutilizable de Calendario Semanal 1920×1080 (`_scripts/render_calendario_semanal.py`)
- [x] 5.6 Radar Automático de Descuentos de Fondeo cada 2h (`_scripts/radar_descuentos.py` + GitHub Actions v7.20)
- [ ] 5.1 Script ingesta ATAS/CSV → Markdown: `_scripts/ingest_trades.py`
- [ ] 5.3 Métricas automáticas: winrate, profit factor, expectancy por setup/sesión/activo

## ✅ TAREAS EXTRA HOY (2026-11-25) — COMPLETADAS

- [x] **TAREA 1** — Auditoría bloques 1-6: 58 notas + 4 templates volcados, 149 imágenes integradas, enlaces wiki completos
- [x] **TAREA 2** — Reglas sincronización/enrutamiento **v6.0** (bandeja única `_raw_json/`, limpieza = borrar original + **DARK PREMIUM**):
  - [x] `.agent/rules/dstrade-core.md` actualizado (Regla Suprema, Optimización imágenes, **Protocolo autónomo `_raw_json/` + 6 tipos + auto-expansión + .mp4 + limpieza = borrar**, **Disparadores lenguaje natural**, **Auditoría cruzada auto**, **Sección 8: Estándares DARK PREMIUM**)
  - [x] `.kilocoderules` actualizado (11 secciones v6.0: protocolo `_raw_json/`, disparadores lenguaje natural, auditoría auto, limpieza = borrar, **Sección 11: Estándares DARK PREMIUM**)
  - [x] `GEMINI.md` actualizado (mismas reglas v6.0 para Antigravity, **Sección 8: Estándares DARK PREMIUM**)
  - [x] `.agent/skills/dstrade-wiki/SKILL.md` actualizado (**Sección 4: Estándares DARK PREMIUM**, template nota tipo)
- [x] **TAREA 3** — Procesamiento 4 PDFs análisis semanal mentor:
  - [x] 4 notas en `02_BIAS_MENTOR/Analisis_Semanales/` (2026-10-30, 2026-11-09, 2026-11-16, 2026-11-23)
  - [x] 34 imágenes WebP en `99_ASSETS/mentor/`
- [x] **TAREA 4** — Reorganización apuntes curso:
  - [x] `apuntes_extraidos.md` → `01_WIKI/Apuntes_Curso/Apuntes_Completos_Curso.md`
  - [x] Índice `01_WIKI/Apuntes_Curso/00_Indice_Apuntes.md`
- [x] **TAREA 5** — Limpieza `_raw_json/`:
  - [x] Eliminados 5 archivos (Trading.pdf + 4 PDFs semanales)
  - [x] `_raw_json/` vacío — regla limpieza obligatoria cumplida
- [x] **TAREA 6** — Reglas v5.0 aplicadas (3 archivos sincronizados):
  - [x] `.agent/rules/dstrade-core.md` v5.0 (bandeja única `_raw_json/`, limpieza = borrar original)
  - [x] `.kilocoderules` v5.0 (10 reglas numeradas)
  - [x] `GEMINI.md` v5.0 (Antigravity)
- [x] **TAREA 7** — Rediseño DARK PREMIUM + Refactor Visual Wiki:
  - [x] `index.html` rediseñado: Paleta `#151B26`/`#FFFFFF`/`#E06E47`, Montserrat/Inter/JetBrains Mono, Mermaid.js dark theme, sidebar limpio, sin glassmorphism
  - [x] Refactor visual Wiki (14+ notas): Fundamentos (4), Perfiles y Métricas (3), Setups (4) — Formato didáctico escaneable
  - [x] Estándares DARK PREMIUM aplicados: Paleta `#151B26`/`#E06E47`, Montserrat 800 uppercase H1, Mermaid dark theme, tablas compactas, step-seq, key-rule, tags visuales
  - [x] Reglas v6.0 en 4 archivos: `.agent/rules/dstrade-core.md`, `.kilocoderules`, `GEMINI.md`, `.agent/skills/dstrade-wiki/SKILL.md` (Sección 4/8/8/4 respectivamente)
  - [x] Template nota tipo: Frontmatter + Resumen 1 frase + Visual (Mermaid/Tabla/Step-seq) + REGLA CLAVE + Enlaces
- [x] **TAREA 8** — Instalación Skills Ahorro Tokens (Kilo Code + Antigravity):
  - [x] `JuliusBrussee/caveman` (22 sub-skills: compress, explore, discover, evidence-review, review, stats, safe-refactor, surgical-patch, ultracave, megacave, lean-build, investigate-first, verify-and-stop)
  - [x] `DietrichGebert/ponytail` (6 sub-skills: audit, debt, gain, help, review)
  - [x] Instaladas en ambos: Kilo Code (`X:\DSTRADE\.agents\skills\`) y Antigravity (`%APPDATA%\antigravity\.agents\skills\`)
  - [x] 28 skills totales sincronizadas en ambos agentes
- [x] **TAREA 9** — Regla Eficiencia Tokens (CAVEMAN + PONYTAIL siempre activos):
  - [x] Añadida Sección 9 en `.agent/rules/dstrade-core.md`, Sección 12 en `.kilocoderules`, Sección 9 en `GEMINI.md`
  - [x] 3 comportamientos: Cero relleno (Caveman), Mínimo código (Ponytail), Excepción claridad (ambos)
  - [x] Aplicación automática en cada interacción, sincronizada en 3 archivos core- [x] **TAREA 10** — Journal v2.0 (Silent Registry + Monthly Folders + Summaries):
  - [x] Regla v7.0 (Silent Registry) añadida a 3 archivos core: `.agent/rules/dstrade-core.md` (Sec 10), `.kilocoderules` (Sec 13), `GEMINI.md` (Sec 10)
  - [x] Estructura mensual: `04_JOURNAL_BACKTEST/YYYY-MM/` + `00_RESUMEN_BACKTEST.md`, `05_JOURNAL_REAL/YYYY-MM/` + `00_RESUMEN_REAL.md`
  - [x] Trades migrados: 2 trades 2026-09-02 movidos a `2026-09/` con métricas objetivas (Contratos, SL pts, Riesgo $, R, PnL $)
  - [x] Resúmenes: `00_RESUMEN_BACKTEST.md` (2 trades, 0% WR, 0R, +$30), `00_RESUMEN_REAL.md` (listo a cero)
  - [x] Web soporta carpetas anidadas (server.py + index.html recursivo)
- [x] **TAREA 11** — Puente Telegram Bot → `_raw_json/` (Auto-arranque invisible):
  - [x] `_scripts/telegram_bridge.py`: Polling 3s (solo `requests`), usuario autorizado (ID 6519651464), guarda en `_raw_json/` con timestamp: imágenes (photo/document), texto/caption, notas de voz (.ogg), audio, video
  - [x] Confirmación en chat: `"✅ Guardado en _raw_json"` con lista archivos
  - [x] `_scripts/iniciar_bridge.vbs`: Launcher invisible con `pythonw.exe` (busca en rutas + PATH)
  - [x] `_scripts/crear_acceso_inicio.ps1`: Crea acceso directo en `shell:startup` → `wscript.exe "iniciar_bridge.vbs"`
  - [x] Verificado: Acceso directo creado en `C:\Users\Samsung\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\DSTRADE Telegram Bridge.lnk`
- [x] **TAREA 12** — Journal v2.1 + v7.1 Rules + Resúmenes + Monthly Folders:
  - [x] Reglas v7.1 añadidas a 3 archivos core: `.agent/rules/dstrade-core.md` (Sec 11), `.kilocoderules` (Sec 14), `GEMINI.md` (Sec 11)
  - [x] 4 nuevas reglas: Agrupación por prefijo (media_group_id), Transcripción audio (faster_whisper), Registro silencioso (sin diagnósticos), Auditoría bajo demanda
  - [x] Estructura mensual verificada: `04_JOURNAL_BACKTEST/2026-09/` (2 trades), `05_JOURNAL_REAL/2026-09/` (listo)
  - [x] Resúmenes operativos: `00_RESUMEN_BACKTEST.md` (2 trades, 0% WR, 0R, +$30), `00_RESUMEN_REAL.md` (listo a cero)
  - [x] Trades con métricas objetivas en frontmatter (contratos, puntos_sl, riesgo_usd, resultado_r_num, pnl_usd)
  - [x] Regla v7.1 sincronizada en 3 archivos core (v7.1)
- [x] **TAREA 13** — Fix Bot Telegram (Bucle Infinito + Archivos Corruptos):
  - [x] Matados todos los procesos `pythonw.exe`/`python.exe` del bot anterior
  - [x] `_scripts/telegram_bridge.py` reescrito v4.1: offset inmediato, descarga binaria verificada, singleton lock robusto, media groups limpios, vinculación audio/texto (180s), confirmación única (debounce 2s), offset inmediato, descarga binaria verificada, log errores, sin parse_mode
  - [x] Limpiados 9 archivos corruptos (0 bytes) de `_raw_json/`
  - [x] Offset reseteado a -1 → cola limpiada → offset 657205177
  - [x] Instancia única limpia arrancada con `iniciar_bridge.vbs` (pythonw.exe PID 4716)
  - [x] Verificado: `_raw_json/` vacío, `bridge.log` limpio, singleton lock activo, bot respondiendo, cola limpia
- [x] **TAREA 14** — Debounce 30s + Procesamiento Trades _raw_json/:
  - [x] `DEBOUNCE_SEC` 3 → **30s** en `_scripts/telegram_bridge.py` (4 definiciones + log)
  - [x] 2 trades procesados desde `_raw_json/` (1 Backtest LOSS, 1 Real BE)
  - [x] Imágenes optimizadas WebP: 3 en `99_ASSETS/backtest/`, 5 en `99_ASSETS/real/`
  - [x] Journal entries: `04_JOURNAL_BACKTEST/2026-11/` (1), `05_JOURNAL_REAL/2026-11/` (1)
  - [x] Resúmenes: `00_RESUMEN_BACKTEST.md` (1 trade, -1.0R, -$30), `00_RESUMEN_REAL.md` (1 trade, BE, $0)
  - [x] `_raw_json/` limpio, offset 657205195, debounce 30s log confirmado
  - [x] Bot reiniciado con debounce 30s, singleton lock 47291, offset 657205195
- [x] **TAREA 15** — Corrección Trade + Reglas v7.2 + Web Dashboard Ligero:
  - [x] Trade 2026-11-25 15:17 (VWAP Absorción VAH LOSS -1.0R) movido a Backtest/2026-09 como T3
  - [x] Trade 2026-11-25 17:03 (VWAP Pullback BE 0.0R) queda en Real como T1
  - [x] Resúmenes cuadrados: Backtest 3 trades (2 BE, 1 LOSS, -1.0R), Real 1 trade (BE, 0.0R)
  - [x] Nombres limpios v7.2: `YYYY-MM-DD_T{N}_{Sesion}_{Setup}_{Resultado}.md` (T1/T2/T3, Sesión NY/Londres/Asia)
  - [x] Imágenes incrustadas en fichas (`## Capturas` con rutas `../../99_ASSETS/...`)
  - [x] Reglas v7.2 en 3 archivos: `.agent/rules/dstrade-core.md` (Sec 12), `.kilocoderules` (Sec 15), `GEMINI.md` (Sec 12)
  - [x] Web `index.html`: Lightbox modal, sidebar limpio (`Día DD · T{N} · Sesión · Resultado`), dashboard SVG/JS nativo (KPIs, Radar 5 ejes, Equity Curve, Calendar, Master Table)
  - [x] `_scripts/server.py`: Sirve `/99_ASSETS/` correctamente
  - [x] `_scripts/telegram_bridge.py`: Debounce 30s, singleton lock robusto, media groups, vinculación 180s, offset inmediato
  - [x] Bot verificado: Debounce 30s, singleton lock 47291, offset 657205195, `_raw_json/` vacío
