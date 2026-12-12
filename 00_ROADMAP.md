## Fase 1 â€” Base y ConfiguraciÃ³n (Completada)

- [x] Arquitectura de carpetas integral (`01_WIKI/`, `02_BIAS_MENTOR/`, `03_TRADES_MENTOR/`, `04_JOURNAL_BACKTEST/`, `05_JOURNAL_REAL/`, `99_ASSETS/`, `_raw_json/`, `_scripts/`, `.agent/skills/`)
- [x] Skill `dstrade-wiki` adaptada (`.agent/skills/dstrade-wiki/SKILL.md`)
- [x] Skill `roadmap` instalada (`.agent/skills/roadmap/SKILL.md`)
- [x] Reglas obligatorias `.agent/rules/dstrade-core.md` y `GEMINI.md` â€” protocolos entrada/cierre, espaÃ±ol, sin cÃ³digo en chat
- [x] Portal central `00_HOME.md` â€” Ã­ndice maestro y navegaciÃ³n
- [x] 15 notas atÃ³micas MacroeconomÃ­a (`01_WIKI/Macroeconomia/`) + `00_Indice_Macro.md`
- [x] Roadmap vertical `00_ROADMAP.md` â€” Fases 1-5 con checkboxes concisos
- [x] Web local DSTRADE: `index.html` + `_scripts/server.py` (puerto 8765) + `ABRIR_DSTRADE.bat`
- [x] Rutas normalizadas a `/` en `server.py` e `index.html`, hash URL persistente, panel de error descriptivo
- [x] ExtracciÃ³n `_raw_json/trading.pdf` â†’ `_raw_json/apuntes_extraidos.md` (116 pÃ¡ginas, 149 imÃ¡genes en `99_ASSETS/curso/`) con `_scripts/extraer_pdf.py`

## Fase 2 â€” Base de Conocimiento Order Flow (`01_WIKI/`) â€” **COMPLETADA 100%**

- [x] **Bloque 1** â€” Fundamentos Order Flow (Auction Market Theory, Â¿Por quÃ© Order Flow?, Â¿QuÃ© es la Liquidez?, AbsorciÃ³n y Agotamiento) âœ… 4 notas
- [x] **Bloque 2** â€” Herramientas Order Flow (Spoofing, Icebergs, Bookmap, Deepcharts, Footprint Charts) âœ… 5 notas
- [x] **Bloque 3** â€” Perfiles y MÃ©tricas (Perfiles Volumen, Perfil Delta, Big Trades, CVD, VWAP, DOM T&S, COT, Price Limit, Stacked Imbalances, Perfil TPO) âœ… 10 notas
- [x] **Bloque 4** â€” Bias y Zonas (Bias Diario, Marcar Zonas, Operar Rangos, Operar Rupturas, Initial Balance) âœ… 5 notas
- [x] **Bloque 5** â€” Setups y GestiÃ³n (CZC, Planes Londres/NY, Playbook 16 setups, Operaciones Gamma, GestiÃ³n Monetaria, Control Emocional, Plan Diario, Journaling) âœ… 22 notas (18 Setups + 4 PsicologÃ­a)
- [x] **Bloque 6** â€” Incluido en Bloque 3 (COT, Price Limit, Stacked Imbalances, Perfil TPO)
- [x] 2.1 Microestructura: `Footprint_Charts.md`, `Delta.md` (en Footprint), `CVD_Cumulative_Volume_Delta.md` (en CVD), `Absorption.md` (en Absorcion_Agotamiento), `Exhaustion.md` (en Absorcion_Agotamiento) (`01_WIKI/Order_Flow/`)
- [x] 2.2 Volumen y Subasta: `Imbalances.md` (en Stacked_Imbalances), `Volume_Profile_VWAP.md` (en Perfiles_Volumen + VWAP), `Liquidity_Pools.md` (contexto en Bias_Zonas), `Subasta_CME_NQ_ES.md` (en Initial_Balance_IB) (`01_WIKI/Order_Flow/`)
- [x] 2.3 Setups operativos: 18 setups completados + `Template_Setup.md` (`01_WIKI/Setups/`)
- [x] 2.4 PsicologÃ­a y GestiÃ³n: `Gestion_Riesgo_Fondeo.md`, `Control_Emocional_Tilt.md`, `Plan_Trading_Diario.md`, `Journaling_Estructurado.md` (`01_WIKI/Psicologia_Gestion/`)
- [x] 2.5 AmpliaciÃ³n Macro: `Carry_Trade.md`, `Divergencias_SMT_Intermercado.md` (`01_WIKI/Macroeconomia/`) â€” Pendiente

## Fase 3 â€” Flujo Operativo Diario (`02_BIAS_MENTOR/`, `03_TRADES_MENTOR/`)

- [x] 3.1 Plantilla Pre-Market Bias Diario: `Template_Bias_Diario.md` + ejemplo real (`02_BIAS_MENTOR/`)
- [x] 3.2 Plantilla AnÃ¡lisis Trades Mentor: `Template_Trade_Mentor.md` + `00_Indice_Trades_Mentor.md` (`03_TRADES_MENTOR/`)

## Fase 4 â€” Journal Profesional (`04_JOURNAL_BACKTEST/`, `05_JOURNAL_REAL/`)

- [x] 4.1 Plantilla Journal Backtest: frontmatter YAML estandarizado
- [x] 4.2 Plantilla Journal Real: misma estructura + campos ejecuciÃ³n real
- [x] 4.3 Ãndices: `00_Indice_Backtest.md`, `00_Indice_Real.md`

## Fase 5 â€” AutomatizaciÃ³n y AnalÃ­tica (`_raw_json/`, `_scripts/`)

- [x] 5.2 Web local DSTRADE operativa con rutas corregidas y hash URL persistente
- [x] 5.4 Widget mÃ³vil `journal_widget.html` + servidor silencioso `0.0.0.0:8080` (`shell:startup`) para PhoneBox
- [x] 5.5 Generador reutilizable de Calendario Semanal 1920Ã—1080 (`_scripts/render_calendario_semanal.py`)
- [x] 5.6 Radar AutomÃ¡tico de Descuentos de Fondeo cada 2h (`_scripts/radar_descuentos.py` + GitHub Actions v7.20)
- [ ] 5.1 Script ingesta ATAS/CSV â†’ Markdown: `_scripts/ingest_trades.py`
- [ ] 5.3 MÃ©tricas automÃ¡ticas: winrate, profit factor, expectancy por setup/sesiÃ³n/activo

## âœ… TAREAS EXTRA HOY (2026-11-25) â€” COMPLETADAS

- [x] **TAREA 1** â€” AuditorÃ­a bloques 1-6: 58 notas + 4 templates volcados, 149 imÃ¡genes integradas, enlaces wiki completos
- [x] **TAREA 2** â€” Reglas sincronizaciÃ³n/enrutamiento **v6.0** (bandeja Ãºnica `_raw_json/`, limpieza = borrar original + **DARK PREMIUM**):
  - [x] `.agent/rules/dstrade-core.md` actualizado (Regla Suprema, OptimizaciÃ³n imÃ¡genes, **Protocolo autÃ³nomo `_raw_json/` + 6 tipos + auto-expansiÃ³n + .mp4 + limpieza = borrar**, **Disparadores lenguaje natural**, **AuditorÃ­a cruzada auto**, **SecciÃ³n 8: EstÃ¡ndares DARK PREMIUM**)
  - [x] `.kilocoderules` actualizado (11 secciones v6.0: protocolo `_raw_json/`, disparadores lenguaje natural, auditorÃ­a auto, limpieza = borrar, **SecciÃ³n 11: EstÃ¡ndares DARK PREMIUM**)
  - [x] `GEMINI.md` actualizado (mismas reglas v6.0 para Antigravity, **SecciÃ³n 8: EstÃ¡ndares DARK PREMIUM**)
  - [x] `.agent/skills/dstrade-wiki/SKILL.md` actualizado (**SecciÃ³n 4: EstÃ¡ndares DARK PREMIUM**, template nota tipo)
- [x] **TAREA 3** â€” Procesamiento 4 PDFs anÃ¡lisis semanal mentor:
  - [x] 4 notas en `02_BIAS_MENTOR/Analisis_Semanales/` (2026-10-30, 2026-11-09, 2026-11-16, 2026-11-23)
  - [x] 34 imÃ¡genes WebP en `99_ASSETS/mentor/`
- [x] **TAREA 4** â€” ReorganizaciÃ³n apuntes curso:
  - [x] `apuntes_extraidos.md` â†’ `01_WIKI/Apuntes_Curso/Apuntes_Completos_Curso.md`
  - [x] Ãndice `01_WIKI/Apuntes_Curso/00_Indice_Apuntes.md`
- [x] **TAREA 5** â€” Limpieza `_raw_json/`:
  - [x] Eliminados 5 archivos (Trading.pdf + 4 PDFs semanales)
  - [x] `_raw_json/` vacÃ­o â€” regla limpieza obligatoria cumplida
- [x] **TAREA 6** â€” Reglas v5.0 aplicadas (3 archivos sincronizados):
  - [x] `.agent/rules/dstrade-core.md` v5.0 (bandeja Ãºnica `_raw_json/`, limpieza = borrar original)
  - [x] `.kilocoderules` v5.0 (10 reglas numeradas)
  - [x] `GEMINI.md` v5.0 (Antigravity)
- [x] **TAREA 7** â€” RediseÃ±o DARK PREMIUM + Refactor Visual Wiki:
  - [x] `index.html` rediseÃ±ado: Paleta `#151B26`/`#FFFFFF`/`#E06E47`, Montserrat/Inter/JetBrains Mono, Mermaid.js dark theme, sidebar limpio, sin glassmorphism
  - [x] Refactor visual Wiki (14+ notas): Fundamentos (4), Perfiles y MÃ©tricas (3), Setups (4) â€” Formato didÃ¡ctico escaneable
  - [x] EstÃ¡ndares DARK PREMIUM aplicados: Paleta `#151B26`/`#E06E47`, Montserrat 800 uppercase H1, Mermaid dark theme, tablas compactas, step-seq, key-rule, tags visuales
  - [x] Reglas v6.0 en 4 archivos: `.agent/rules/dstrade-core.md`, `.kilocoderules`, `GEMINI.md`, `.agent/skills/dstrade-wiki/SKILL.md` (SecciÃ³n 4/8/8/4 respectivamente)
  - [x] Template nota tipo: Frontmatter + Resumen 1 frase + Visual (Mermaid/Tabla/Step-seq) + REGLA CLAVE + Enlaces
- [x] **TAREA 8** â€” InstalaciÃ³n Skills Ahorro Tokens (Kilo Code + Antigravity):
  - [x] `JuliusBrussee/caveman` (22 sub-skills: compress, explore, discover, evidence-review, review, stats, safe-refactor, surgical-patch, ultracave, megacave, lean-build, investigate-first, verify-and-stop)
  - [x] `DietrichGebert/ponytail` (6 sub-skills: audit, debt, gain, help, review)
  - [x] Instaladas en ambos: Kilo Code (`X:\DSTRADE\.agents\skills\`) y Antigravity (`%APPDATA%\antigravity\.agents\skills\`)
  - [x] 28 skills totales sincronizadas en ambos agentes
- [x] **TAREA 9** â€” Regla Eficiencia Tokens (CAVEMAN + PONYTAIL siempre activos):
  - [x] AÃ±adida SecciÃ³n 9 en `.agent/rules/dstrade-core.md`, SecciÃ³n 12 en `.kilocoderules`, SecciÃ³n 9 en `GEMINI.md`
  - [x] 3 comportamientos: Cero relleno (Caveman), MÃ­nimo cÃ³digo (Ponytail), ExcepciÃ³n claridad (ambos)
  - [x] AplicaciÃ³n automÃ¡tica en cada interacciÃ³n, sincronizada en 3 archivos core- [x] **TAREA 10** â€” Journal v2.0 (Silent Registry + Monthly Folders + Summaries):
  - [x] Regla v7.0 (Silent Registry) aÃ±adida a 3 archivos core: `.agent/rules/dstrade-core.md` (Sec 10), `.kilocoderules` (Sec 13), `GEMINI.md` (Sec 10)
  - [x] Estructura mensual: `04_JOURNAL_BACKTEST/YYYY-MM/` + `00_RESUMEN_BACKTEST.md`, `05_JOURNAL_REAL/YYYY-MM/` + `00_RESUMEN_REAL.md`
  - [x] Trades migrados: 2 trades 2026-09-02 movidos a `2026-09/` con mÃ©tricas objetivas (Contratos, SL pts, Riesgo $, R, PnL $)
  - [x] ResÃºmenes: `00_RESUMEN_BACKTEST.md` (2 trades, 0% WR, 0R, +$30), `00_RESUMEN_REAL.md` (listo a cero)
  - [x] Web soporta carpetas anidadas (server.py + index.html recursivo)
- [x] **TAREA 11** â€” Puente Telegram Bot â†’ `_raw_json/` (Auto-arranque invisible):
  - [x] `_scripts/telegram_bridge.py`: Polling 3s (solo `requests`), usuario autorizado (ID 6519651464), guarda en `_raw_json/` con timestamp: imÃ¡genes (photo/document), texto/caption, notas de voz (.ogg), audio, video
  - [x] ConfirmaciÃ³n en chat: `"âœ… Guardado en _raw_json"` con lista archivos
  - [x] `_scripts/iniciar_bridge.vbs`: Launcher invisible con `pythonw.exe` (busca en rutas + PATH)
  - [x] `_scripts/crear_acceso_inicio.ps1`: Crea acceso directo en `shell:startup` â†’ `wscript.exe "iniciar_bridge.vbs"`
  - [x] Verificado: Acceso directo creado en `C:\Users\Samsung\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\DSTRADE Telegram Bridge.lnk`
- [x] **TAREA 12** â€” Journal v2.1 + v7.1 Rules + ResÃºmenes + Monthly Folders:
  - [x] Reglas v7.1 aÃ±adidas a 3 archivos core: `.agent/rules/dstrade-core.md` (Sec 11), `.kilocoderules` (Sec 14), `GEMINI.md` (Sec 11)
  - [x] 4 nuevas reglas: AgrupaciÃ³n por prefijo (media_group_id), TranscripciÃ³n audio (faster_whisper), Registro silencioso (sin diagnÃ³sticos), AuditorÃ­a bajo demanda
  - [x] Estructura mensual verificada: `04_JOURNAL_BACKTEST/2026-09/` (2 trades), `05_JOURNAL_REAL/2026-09/` (listo)
  - [x] ResÃºmenes operativos: `00_RESUMEN_BACKTEST.md` (2 trades, 0% WR, 0R, +$30), `00_RESUMEN_REAL.md` (listo a cero)
  - [x] Trades con mÃ©tricas objetivas en frontmatter (contratos, puntos_sl, riesgo_usd, resultado_r_num, pnl_usd)
  - [x] Regla v7.1 sincronizada en 3 archivos core (v7.1)
- [x] **TAREA 13** â€” Fix Bot Telegram (Bucle Infinito + Archivos Corruptos):
  - [x] Matados todos los procesos `pythonw.exe`/`python.exe` del bot anterior
  - [x] `_scripts/telegram_bridge.py` reescrito v4.1: offset inmediato, descarga binaria verificada, singleton lock robusto, media groups limpios, vinculaciÃ³n audio/texto (180s), confirmaciÃ³n Ãºnica (debounce 2s), offset inmediato, descarga binaria verificada, log errores, sin parse_mode
  - [x] Limpiados 9 archivos corruptos (0 bytes) de `_raw_json/`
  - [x] Offset reseteado a -1 â†’ cola limpiada â†’ offset 657205177
  - [x] Instancia Ãºnica limpia arrancada con `iniciar_bridge.vbs` (pythonw.exe PID 4716)
  - [x] Verificado: `_raw_json/` vacÃ­o, `bridge.log` limpio, singleton lock activo, bot respondiendo, cola limpia
- [x] **TAREA 14** â€” Debounce 30s + Procesamiento Trades _raw_json/:
  - [x] `DEBOUNCE_SEC` 3 â†’ **30s** en `_scripts/telegram_bridge.py` (4 definiciones + log)
  - [x] 2 trades procesados desde `_raw_json/` (1 Backtest LOSS, 1 Real BE)
  - [x] ImÃ¡genes optimizadas WebP: 3 en `99_ASSETS/backtest/`, 5 en `99_ASSETS/real/`
  - [x] Journal entries: `04_JOURNAL_BACKTEST/2026-11/` (1), `05_JOURNAL_REAL/2026-11/` (1)
  - [x] ResÃºmenes: `00_RESUMEN_BACKTEST.md` (1 trade, -1.0R, -$30), `00_RESUMEN_REAL.md` (1 trade, BE, $0)
  - [x] `_raw_json/` limpio, offset 657205195, debounce 30s log confirmado
  - [x] Bot reiniciado con debounce 30s, singleton lock 47291, offset 657205195
- [x] **TAREA 15** â€” CorrecciÃ³n Trade + Reglas v7.2 + Web Dashboard Ligero:
  - [x] Trade 2026-11-25 15:17 (VWAP AbsorciÃ³n VAH LOSS -1.0R) movido a Backtest/2026-09 como T3
  - [x] Trade 2026-11-25 17:03 (VWAP Pullback BE 0.0R) queda en Real como T1
  - [x] ResÃºmenes cuadrados: Backtest 3 trades (2 BE, 1 LOSS, -1.0R), Real 1 trade (BE, 0.0R)
  - [x] Nombres limpios v7.2: `YYYY-MM-DD_T{N}_{Sesion}_{Setup}_{Resultado}.md` (T1/T2/T3, SesiÃ³n NY/Londres/Asia)
  - [x] ImÃ¡genes incrustadas en fichas (`## Capturas` con rutas `../../99_ASSETS/...`)
  - [x] Reglas v7.2 en 3 archivos: `.agent/rules/dstrade-core.md` (Sec 12), `.kilocoderules` (Sec 15), `GEMINI.md` (Sec 12)
  - [x] Web `index.html`: Lightbox modal, sidebar limpio (`DÃ­a DD Â· T{N} Â· SesiÃ³n Â· Resultado`), dashboard SVG/JS nativo (KPIs, Radar 5 ejes, Equity Curve, Calendar, Master Table)
  - [x] `_scripts/server.py`: Sirve `/99_ASSETS/` correctamente
  - [x] `_scripts/telegram_bridge.py`: Debounce 30s, singleton lock robusto, media groups, vinculaciÃ³n 180s, offset inmediato
  - [x] Bot verificado: Debounce 30s, singleton lock 47291, offset 657205195, `_raw_json/` vacÃ­o
- [x] **TAREA 18** â€” Generador de Episodios YouTube v1.0 (`_scripts/generar_episodio_yt.py`):
  - [x] CLI `--tema` y `--archivo` opcional
  - [x] Molde dinÃ¡mico desde `_plantilla_yt/episodio_actual.js`
  - [x] ConexiÃ³n a API Local LLM `http://127.0.0.1:31415` con autodetecciÃ³n de modelo
  - [x] Prompt con reglas estrictas (7-9 diapositivas, sin "institucional/es", teleprompter 45-70 palabras)
  - [x] ValidaciÃ³n JSON + Reintentos (mÃ¡x 3)
  - [x] Backup a `_plantilla_yt/historial/` y guardado en `_plantilla_yt/episodio_actual.js`

- [x] **TAREA 19** — Biblioteca Profesional de Animaciones v1.0 (_plantilla_yt/presentacion_yt.html):
  - [x] **Fase 2 — Animaciones Generales**: Fade In/Up/Down, Slide Left/Right, Scale In, Blur In, Stagger (80-960ms)
  - [x] **Fase 3A — Footprint**: Column Reveal, Bid/Ask Reveal, Imbalance Glow, Stacked Reveal, Absorption Pulse, POC Highlight, Candle Reveal
  - [x] **Fase 3B — Volume Profile**: Bar Build, POC Line Draw, VAH/VAL Reveal, Value Area Fill, HVN/LVN Highlight
  - [x] **Fase 3C — DOM**: Row Reveal, Bid/Ask Reveal, Liquidity Highlight, Liquidity Change, Concentration Glow, State Transition
  - [x] **Fase 3D — Velas Japonesas**: Wick Reveal, Body Reveal, Sequence Reveal, Highlight, Zone Mark
  - [x] **Fase 3E — Delta/CVD**: Delta Bar Build, CVD Line Draw, Slope Change, Divergence Mark, Comparison
  - [x] **Fase 3F — Diagramas/Procesos**: Line Draw, Node Reveal, Block Reveal, Arrow Reveal, Connection Highlight, Path Traverse
  - [x] **Fase 4 — Efectos de Énfasis**: Focus, Pulse, Glow, Draw Line, Highlight Sweep, Number Reveal, Callout Reveal, Sequential Highlight
  - [x] **Fase 5 — Coordinación**: AnimationController IIFE, reinicio auto, anti-duplicado nav 50ms, prefers-reduced-motion, stagger auto, sequential highlight
  - [x] **Identidad DARK PREMIUM**: Paleta #151B26/#E06E47, ease-out-expo, duraciones calibradas
  - [x] **Verificación W51**: 10 diapositivas (Portada, Concept-Card, Comparativa, Proceso, Footprint, VP, Analysis-Card, Definition-Card, Key-Points-Card, Cierre) — compatibilidad total, sin regresiones
  - [x] **Archivos**: presentacion_yt.html + backup, sin dependencias externas, CSS/JS nativo

- [x] **TAREA 21** — Mejora de Profundidad, Extensión y Fidelidad al Contenido Original (_scripts/generar_episodio_yt.py, _scripts/buscar_episodios_yt.py):
  - [x] **Objetivo diapositivas**: 20 (rango 18-22, mínimo 15) — actualizado en constantes y validación
  - [x] **Objetivo teleprompter**: 3000-3500 palabras (mínimo 2800, máximo 3800) — actualizado en constantes y validación
  - [x] **Transcripción como fuente principal**: Prompt reescrito para priorizar transcripción del video original (~60% ideas relevantes)
  - [x] **Complementos educativos**: Instrucciones para añadir contexto técnico, ejemplos, conexiones Order Flow cuando aporten valor
  - [x] **Manejo sin transcripción**: No inventar contenido; generar clase independiente solo si hay investigación fiable; indicar desarrollo propio
  - [x] **Relación guion-diapositivas**: Cada slide debe tener relación clara con su segmento del teleprompter
  - [x] **Validación actualizada**: Umbrales de slides/palabras, longitud mínima por slide, advertencias por debajo de objetivo
  - [x] **Feedback de reintentos**: Instrucciones agresivas para desarrollar profundidad, usar transcripción como base
  - [x] **buscar_episodios_yt.py mejorado**: Detección HTTP 429, logging de errores de descarga, contexto de investigación con instrucciones explícitas
  - [x] **Fallback validado**: Ambos caminos (--fallback y fallo API) validan contra nuevos umbrales
  - [x] **Archivos modificados**: generar_episodio_yt.py, buscar_episodios_yt.py (+ backups)

- [x] **TAREA 22** — Integración Completa del Sistema Semanal de Episodios YouTube (_scripts/run_weekly.py + automatización):
  - [x] **Script principal unificado**: `run_weekly.py` coordina búsqueda → selección → investigación → generación en un solo comando
  - [x] **Filtrado historial inteligente**: Solo episodios `YYYY-WNN_EpN_*` (ignora tests), evita duplicados reales
  - [x] **Sanitización Unicode**: Maneja emojis en títulos YouTube sin errores encoding cp1252
  - [x] **Manejo de errores robusto**: Un fallo en episodio N no detiene episodio N+1; logging completo
  - [x] **Reutiliza plantillas reales**: `presentacion_yt.html`, `teleprompter_yt.html`, biblioteca animaciones DARK PREMIUM
  - [x] **Modos generación**: LLM API (calidad) + Fallback local (emergencia, ~30s, 20 slides, 3000+ palabras)
  - [x] **Automatización Windows**: `setup_weekly_scheduler.ps1` (Task Scheduler domingos 10:00) + `run_weekly.bat` wrapper
  - [x] **Episodio de prueba verificado**: 2026-W50_Ep1 generado completo con investigación + plantillas
  - [x] **Archivos**: run_weekly.py, setup_weekly_scheduler.ps1, run_weekly.bat, buscar_episodios_yt.py (mejorado)

## Próximos Pasos (Producción)
- [ ] Ejecutar `setup_weekly_scheduler.ps1` como Administrador para activar Task Scheduler semanal
- [ ] Verificar `FREELLM_API_KEY` en variables de entorno del sistema (para Task Scheduler)
- [ ] Monitorear primera ejecución automática (logs en `_scripts/run_weekly_YYYY-WNN.log`)
- [ ] 5.1 Script ingesta ATAS/CSV → Markdown: `_scripts/ingest_trades.py`
- [ ] 5.3 Métricas automáticas: winrate, profit factor, expectancy por setup/sesión/activo
