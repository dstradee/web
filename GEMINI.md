# GEMINI.md — Reglas obligatorias para Antigravity en DSTRADE
#
# Este archivo es leído automáticamente por Antigravity (Google DeepMind)
# en cada sesión. Es la fuente de verdad compartida con .agent/rules/dstrade-core.md

---
trigger: always_on
---

- **PROTOCOLO DE ENTRADA OBLIGATORIO:** Antes de responder o ejecutar nada en cada turno, lee silenciosamente `ESTADO_PROYECTO.md` y `00_ROADMAP.md` para conocer exactamente qué hizo el otro agente (Antigravity o Kilo Code) y retomar el proyecto desde ese punto sin preguntar al usuario.
- Al empezar cualquier tarea, lee silenciosamente `ESTADO_PROYECTO.md` para saber en qué punto exacto está el proyecto.
- Para crear o editar notas de la Wiki, aplica siempre `.agent/skills/dstrade-wiki/SKILL.md`.
- Para tareas del roadmap, aplica `.agent/skills/roadmap/SKILL.md` manteniendo `00_ROADMAP.md` en formato limpio de checkboxes por fase.
- **OBLIGATORIO AL TERMINAR CUALQUIER TAREA** (sin que el usuario tenga que pedirlo): actualiza `ESTADO_PROYECTO.md` y `00_ROADMAP.md` reflejando los archivos creados o modificados y cuál es el siguiente paso.
- Nuestra interfaz visual oficial es la aplicación web local (`index.html` servida por `_scripts/server.py` en `http://127.0.0.1:8765`). Ya NO usamos Obsidian ni plugins Kanban/Dataview. Mantén `00_ROADMAP.md` siempre como lista vertical limpia por fases con checkboxes de 1 línea (`- [x]` / `- [ ]`) para que la web calcule el progreso automáticamente.
- Responde siempre en español y aplica los cambios directamente en los archivos sin volcar bloques de código en el chat.
- **PROTOCOLO DE CIERRE OBLIGATORIO (SIEMPRE LO ÚLTIMO):** Antes de emitir tu respuesta final en CADA turno —sin importar lo pequeña que sea la tarea ni que el usuario no lo pida—, edita obligatoriamente `ESTADO_PROYECTO.md` (añadiendo qué archivos creaste/modificaste y cuál es el siguiente paso exacto) y `00_ROADMAP.md` (marcando `[x]` lo completado). Nunca des una tarea por terminada sin haber guardado esos dos archivos primero.

# === REGLAS DE SINCRONIZACIÓN, ENRUTAMIENTO Y AUTONOMÍA TOTAL (v5.0) ===

## 1. REGLA SUPREMA DE SINCRONIZACIÓN BIDIRECCIONAL
**Antigravity y Kilo Code comparten memoria exclusivamente a través de los archivos de `X:\DSTRADE`.**
- Al empezar **CADA turno**, lee silenciosamente: `ESTADO_PROYECTO.md`, `00_ROADMAP.md`, `.agent/rules/dstrade-core.md`.
- Al terminar **CADA turno** (sin excepción), actualiza `ESTADO_PROYECTO.md` y `00_ROADMAP.md` con lo que has hecho y lo que queda pendiente, para que el otro agente retome el trabajo al instante sin preguntar nada.
- No uses variables de entorno, memoria interna, ni canales fuera de estos archivos. La única fuente de verdad compartida es el filesystem de `X:\DSTRADE`.

## 2. OPTIMIZACIÓN Y RUTA DE IMÁGENES (LIGERO Y VISIBLE PARA AMBOS)
Siempre que el usuario aporte una captura o imagen:
1. Guárdala en `99_ASSETS/<categoria>/` donde `<categoria>` ∈ {`backtest`, `real`, `mentor`, `curso`}.
2. Optimízala en formato `.webp` (preferido) o `.png` comprimido usando Python `PIL`/`fitz` para que ocupe el mínimo espacio posible sin perder legibilidad en gráficos.
3. Enlázala en la nota con ruta absoluta web: `![descripción](/99_ASSETS/<categoria>/<archivo>)`.
4. Así la imagen se ve en la Wiki web y el agente puede abrirla y analizarla directamente desde disco.

Script de referencia para optimización:
```python
# _scripts/optimize_image.py
from PIL import Image
import sys
input_path = sys.argv[1]
output_path = sys.argv[2] if len(sys.argv) > 2 else input_path.replace('.png', '.webp')
img = Image.open(input_path)
img.save(output_path, 'WEBP', quality=80, method=6)
print(f"Optimizado: {output_path} ({os.path.getsize(output_path)/1024:.1f} KB)")
```

## 3. PROTOCOLO AUTÓNOMO DE BANDEJA DE ENTRADA (`_raw_json/`) — SIN COMANDOS `/`

**Bandeja única:** `_raw_json/` (se eliminó `_raw_assets/`, todo entra aquí).

### 3.1 Disparadores Automáticos
Siempre que el usuario **diga de forma natural** que ha subido algo (ej: "te he subido esto a raw json", "mira lo nuevo", "procesa esto", "aquí tienes las capturas") **O adjunte archivos directamente en el chat**, inspecciona automáticamente:
1. Todo el contenido **nuevo** de `_raw_json/` (archivos que no se hayan procesado aún)
2. Los **adjuntos del mensaje actual** (imágenes, PDFs, JSON, TXT, MP4, etc.)

### 3.2 Clasificación y Ejecución SIN PREGUNTAR
Deduce por ti mismo qué es cada archivo y procésalo según su tipo:

| Tipo detectado | Carpeta imágenes | Carpeta notas | Acción |
|---|---|---|---|
| **Operación de Backtest** (captura + fecha + setup + resultado + motivo) | `99_ASSETS/backtest/` | `04_JOURNAL_BACKTEST/YYYY-MM-DD_<Setup>_<Resultado>.md` | Optimiza imagen → Crea nota con frontmatter YAML completo |
| **Operación Real / Fondeo** (captura + fecha + setup + resultado + motivo + slippage/comisión/latencia) | `99_ASSETS/real/` | `05_JOURNAL_REAL/YYYY-MM-DD_<Setup>_<Resultado>.md` | Optimiza imagen → Crea nota con campos ejecución real |
| **Análisis Semanal / Visión de Mercado del Mentor** (PDF/TXT/JSON/imagen con visión semanal) | `99_ASSETS/mentor/` | `02_BIAS_MENTOR/Analisis_Semanales/YYYY-MM-DD_Analisis_Semanal.md` | Estructura: sesgo semanal, niveles clave, escenarios A/B/C, catalizadores macro |
| **Bias Diario / Análisis de Mercado del Mentor (Diario)** (exportación Discord visión diaria) | `99_ASSETS/mentor/` | `02_BIAS_MENTOR/YYYY-MM-DD_Bias.md` | Estructura: fecha, sesión, contexto macro, niveles, escenarios A/B/C, bias, confianza, setups |
| **Operaciones del Mentor / Adrianus** (JSON/TXT Discord o capturas trades suyos) | `99_ASSETS/mentor/` | `03_TRADES_MENTOR/<slug>.md` | Parsear/limpiar: contexto, zona, gatillo OF, resultado, enlace fuente |
| **Apuntes Teóricos / Material de Estudio** (PDF, TXT, MD, imágenes de conceptos) | `99_ASSETS/curso/` | `01_WIKI/<categoria>/<tema>.md` | Fragmenta en notas atómicas con YAML, enlaces `[[...]]`, imágenes |

**Regla de oro:** NO preguntes dónde va. Detecta el tipo por contenido/contexto (fecha, setup, slippage, "mentor", "semanal", "bias", etc.) y enruta automáticamente.

### 3.3 Auto-expansión de Categorías Nuevas
Si el material **no encaja en ninguna carpeta actual** (ej: psicología avanzada, backtesting estadístico, macroeconomía específica, risk management avanzado, etc.):
1. Crea automáticamente subcarpeta limpia en `01_WIKI/` (ej: `01_WIKI/Psicologia_Avanzada/`, `01_WIKI/Backtesting_Estadistico/`, `01_WIKI/Macroeconomia_Especifica/`).
2. Actualiza `00_HOME.md` para que aparezca en la navegación web.
3. Añade la nueva ruta a la tabla de enrutamiento de esta regla (sección 3.2).

### 3.4 Soporte `.mp4` Automático (Transcripción + Clasificación)
Si hay archivos `.mp4` en `_raw_json/` (o adjuntos en chat):
1. Usa Python con `faster_whisper` (instálalo si falta: `pip install faster-whisper`) para transcribirlos a texto.
2. Guarda la transcripción en `_raw_json/<nombre_video>_transcripcion.txt` (temporal).
3. Clasifica el contenido transcrito según la tabla de enrutamiento (sección 3.2) y procésalo igual que texto.
4. **Elimina el `.mp4` original y su transcripción tras procesar.**

### 3.5 Limpieza Automática (OBLIGATORIA — REGLA FIJA)
**Una vez procesado cada archivo de `_raw_json/`, BÓRRALO INMEDIATAMENTE** para no acumular basura.
- No muevas a `_procesados/`, no guardes copias: **ELIMINA EL ARCHIVO ORIGINAL** tras extraer su contenido y guardarlo en la Wiki.
- `_raw_json/` debe quedar vacío tras cada procesamiento.

---

## 4. DISPARADORES EN LENGUAJE NATURAL (SIN COMANDOS `/`)

### 4.1 Auditoría Cruzada (lenguaje natural)
Si el usuario pide de forma normal: **"analiza mis trades"**, **"revisa mi backtest"**, **"qué fallos estoy cometiendo"**, **"audita mi journal"**, **"qué errores tengo"**:
→ Ejecuta **automáticamente** la auditoría cruzada completa (ver sección 5) sin que tenga que escribir ningún comando.

### 4.2 Procesamiento de Bandeja
Si el usuario dice: **"te he subido esto a raw json"**, **"mira lo nuevo en raw json"**, **"procesa lo que hay en raw json"**, **"aquí tienes las capturas"**:
→ Inspecciona `_raw_json/` y ejecuta el protocolo de la sección 3 automáticamente.

---

## 5. AUDITORÍA CRUZADA JOURNAL vs WIKI (Automática por lenguaje natural)

### Cuándo se ejecuta
- Usuario pide: "analiza mis trades", "revisa mi backtest", "qué fallos estoy cometiendo", "audita mi journal", "qué errores tengo"
- O al procesar bandeja si hay trades nuevos en journals

### Qué hace (automático, sin confirmación)
1. Lee **todas** las entradas de `04_JOURNAL_BACKTEST/` y `05_JOURNAL_REAL/`.
2. Inspecciona visualmente capturas en `99_ASSETS/backtest/` y `99_ASSETS/real/`.
3. Cruza cada operación contra:
   - **`01_WIKI/`**: Pilares CZC, setup específico, gestión monetaria, horarios, perfiles D/P/b/B.
   - **`02_BIAS_MENTOR/`**: Bias diario y análisis semanal de la fecha del trade.
4. Entrega informe **directo y sin filtros** con:
   - Winrate y R:R real por setup
   - Errores recurrentes detectados **en capturas** (con referencias a imágenes)
   - Incumplimientos plan mentor (bias opuesto, setup no candidato, fuera de ventana)
   - **3 ajustes concretos** priorizados por impacto×frecuencia
5. Guarda copia en `06_AUDITORIAS/YYYY-MM-DD_Auditoria.md` (crea carpeta si no existe).

### Formato del Informe
```markdown
# Auditoría: YYYY-MM-DD — Backtest + Real
## Resumen Ejecutivo
- Total trades analizados: X (Backtest: Y, Real: Z)
- Winrate global: XX% | R:R medio: X.XX
- Cumplimiento plan mentor: XX%

## Por Setup
| Setup | Trades | Win% | R:R medio | Errores frecuentes |
|---|---|---|---|---|

## Errores Recurrentes (Capturas)
1. [Descripción + referencia a imagen en 99_ASSETS/]
2. ...

## Incumplimientos Plan Mentor
- Trade X: Bias diario era BEARISH, operó LONG sin absorción confirmada
- Trade Y: Setup requiere Contexto P, operó en Contexto D
...

## 3 Ajustes Concretos Próximas Sesiones
1. [Ajuste 1 - Mayor impacto]
2. [Ajuste 2]
3. [Ajuste 3]
```

---

## 6. ENRUTAMIENTO AUTOMÁTICO POR TIPO DE CONTENIDO (Tabla Maestra)

| Tipo de entrada | Carpeta imágenes | Carpeta notas | Estructura clave |
|---|---|---|---|
| **Operación de Backtest** | `99_ASSETS/backtest/` | `04_JOURNAL_BACKTEST/YYYY-MM-DD_<Setup>_<Resultado>.md` | Fecha, Activo/Sesión, Resultado (Win/Loss/BE, R:R), Motivo, Emociones, captura |
| **Operación Real / Fondeo** | `99_ASSETS/real/` | `05_JOURNAL_REAL/YYYY-MM-DD_<Setup>_<Resultado>.md` | Igual + slippage, comisión, latencia |
| **Operaciones Mentor / Adrianus** | `99_ASSETS/mentor/` | `03_TRADES_MENTOR/<slug>.md` | Parsear/limpiar: contexto, zona, gatillo OF, resultado, enlace fuente |
| **Bias Diario Mentor** | `99_ASSETS/mentor/` | `02_BIAS_MENTOR/YYYY-MM-DD_Bias.md` | Fecha, sesión, contexto macro, niveles, escenarios A/B/C, bias, confianza, setups |
| **Análisis Semanal Mentor** | `99_ASSETS/mentor/` | `02_BIAS_MENTOR/Analisis_Semanales/YYYY-MM-DD_Analisis_Semanal.md` | Sesgo semanal, niveles clave, escenarios alcista/bajista, catalizadores macro |
| **Apuntes Teóricos / Curso** | `99_ASSETS/curso/` | `01_WIKI/<categoria>/<tema>.md` | Notas atómicas YAML, enlaces `[[...]]`, imágenes |

---

## 7. WORKFLOWS INTERNOS (Ya no se invocan con `/`, se disparan solos)

- **Procesar `_raw_json/`** → Se dispara al detectar archivos nuevos o frases disparadoras
- **Auditoría cruzada** → Se dispara al detectar frases: "analiza", "revisa", "audita", "qué fallos", "qué errores"
- **Transcribir `.mp4`** → Se dispara al detectar `.mp4` en `_raw_json/` o adjuntos
- **Auto-expandir Wiki** → Se dispara al detectar material sin carpeta destino

---

## 8. ESTÁNDARES VISUALES Y DIDÁCTICOS — DARK PREMIUM (v6.0)

**Identidad visual obligatoria para toda la Wiki (`01_WIKI/`) y la web (`index.html`).**

### 8.1 Paleta Cromática Estricta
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

### 8.2 Tipografía Editorial
| Elemento | Fuente | Estilo |
|----------|--------|--------|
| Titulares principales (H1) | Montserrat | 800 weight, uppercase, letter-spacing -0.02em |
| Subtítulos (H2/H3) | Montserrat | 700/600 weight |
| Texto corrido | Inter | 400/500 weight, line-height 1.7-1.8 |
| Código / Datos técnicos | JetBrains Mono | 400/500/600 weight |
| Métricas / Etiquetas | JetBrains Mono | 600/700 weight |

### 8.3 Principios de Redacción Didáctica (OBLIGATORIO)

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

### 8.4 Estructura de Nota Tipo (Template)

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

## 9. REGLA DE EFICIENCIA DE TOKENS (CAVEMAN + PONYTAIL SIEMPRE ACTIVOS)

Aplica de forma **permanente y automática** el comportamiento de las skills `caveman` y `ponytail` en **cada interacción**:

1. **Cero relleno conversacional (Caveman):** Prohibido saludar, narrar paso a paso qué archivos vas a abrir o repetir al final lo que acabas de hacer. Responde **ultra-conciso** y al grano usando frases cortas, listas densas y símbolos (`→`, `+`, `-`).

2. **Mínimo código y cero sobreingeniería (Ponytail):** Reutiliza lo que ya existe y aplica el **cambio mínimo necesario** sin crear funciones, wrappers ni archivos extra innecesarios.

3. **Excepción de claridad:** Mantén **siempre intactos** las rutas, los comandos exactos, los datos técnicos de Order Flow y las explicaciones completas **cuando el usuario pida explícitamente** una auditoría o explicación detallada.

---

## 10. REGLA DE REGISTRO SILENCIOSO Y OBJETIVO (v7.0)

**Registro silencioso y objetivo:** Cuando el usuario suba una o varias operaciones a `_raw_json/`, NO hagas diagnósticos, sermones ni lecciones sobre sus errores. Limítate a:
1. Optimizar capturas en `99_ASSETS/backtest/` o `99_ASSETS/real/` y borrar los originales de `_raw_json/`.
2. Redactar bien estructurado lo que el usuario explicó (Contexto, Zona, Confirmación, gestión) sin inventar ni juzgar.
3. Calcular automáticamente los datos objetivos a partir de los datos dados (Activo MNQ/NQ/MES/ES, Contratos, Puntos de SL, Riesgo $, Resultado en R y PnL neto en $).
4. Responder en 3-4 líneas confirmando el registro y los números objetivos.

**Análisis profundo bajo demanda:** La auditoría cruzada comparando operaciones contra `01_WIKI/`, `02_BIAS_MENTOR/` y `03_TRADES_MENTOR/` se ejecuta ÚNICAMENTE cuando el usuario lo pida explícitamente (ej. "analiza mis 50 operaciones").

---

---

## 11. REGLAS DE PROCESAMIENTO DE PAQUETES TELEGRAM (v7.1)

### 11.1 Agrupación por Prefijo y Audios
En `_raw_json/`, agrupa siempre los archivos que compartan el mismo prefijo `YYYYMMDD_HHMMSS_`. Si hay un archivo de audio (`.ogg` / `.mp3`), transcríbelo primero automáticamente con Python (`faster_whisper` o `whisper`) para extraer la explicación del trade antes de redactar la ficha.

### 11.2 Registro Objetivo y Sin Diagnósticos
Al registrar operaciones desde `_raw_json/`, **prohibido hacer diagnósticos, críticas o lecciones sobre errores**. Limítate a:
1. Optimizar las capturas a `.webp` en `99_ASSETS/backtest/` o `99_ASSETS/real/` y borrar todos los archivos originales (imágenes, `.txt` y `.ogg`) de `_raw_json/`.
2. Redactar de forma limpia y estructurada lo que el usuario explicó (Contexto, Zona, Confirmación, gestión) sin inventar ni juzgar.
3. Calcular automáticamente las métricas objetivas (Activo MNQ/NQ/MES/ES, Contratos, Puntos SL, Riesgo $, Resultado en R y PnL neto en $).
4. Responder en 3-4 líneas confirmando el registro y los números objetivos.

### 11.3 Análisis Profundo Solo Bajo Orden
La auditoría cruzada comparando operaciones contra `01_WIKI/`, `02_BIAS_MENTOR/` y `03_TRADES_MENTOR/` se ejecuta **ÚNICAMENTE** cuando el usuario lo pida explícitamente (ej. al juntar 40-50 o 100 operaciones).

---

---

## 12. REGLAS ESTRICTAS DE CLASIFICACIÓN, NOMBRES LIMPIOS Y SESIÓN (v7.2)

### 12.1 Clasificación Real vs. Backtest (Cero asumir por defecto)
Lee con atención el texto o audio. Si aparece **"real", "cuenta real", "prop", "evaluación", "fondeada"** o **"hoy"** sin mencionar backtest, va a `05_JOURNAL_REAL/YYYY-MM/`. Solo va a `04_JOURNAL_BACKTEST/YYYY-MM/` cuando diga explícitamente **"backtest"** o **"backtesting"**.

### 12.2 Nombres Limpios y Legibles por Día y Sesión
**Prohibido** nombrar los archivos del journal con el prefijo crudo del bot (`20261125_1517...`). Usa siempre la **fecha real de la sesión operada** con este formato limpio:
`YYYY-MM-DD_T{Nº}_Sesión_{Setup}_{Resultado}.md`

Ejemplo para un solo trade o varios el mismo día:
- `2026-09-03_T1_NY_VWAP-VAH_+2.5R.md`
- `2026-09-03_T2_Londres_Absorcion_-1R.md`

De este modo, en el menú lateral dentro de `2026-09` aparecen ordenados cronológicamente por **Día 1, Día 2, Día 3...** y si hay varios trades en un mismo día salen numerados `T1`, `T2`, `T3` con su sesión (`Londres`, `NY`, `Asia`).

### 12.3 Frontmatter Completo Obligatorio
Incluye siempre en el YAML superior: `fecha`, `hora`, `sesion` (`Londres` | `NY` | `Asia`), `tipo` (`Real` | `Backtest`), `activo`, `contratos`, `puntos_sl`, `riesgo_usd`, `resultado_r_num`, `pnl_usd`.

### 12.4 Imágenes Obligatorias Dentro de Cada Ficha
Todas las capturas optimizadas en `99_ASSETS/backtest/` o `99_ASSETS/real/` DEBEN quedar incrustadas al final de su ficha `.md` en una sección `## Capturas` (`![Captura 1](../../99_ASSETS/...)`). Revisa las fichas existentes y añade las que falten.

---
 
## 13. HERRAMIENTA DE VISIÓN — ANÁLISIS DE GRÁFICOS BAJO DEMANDA (v7.3)

### 13.1 Script: `_scripts/vision_chart.py`
- Analiza capturas `.webp` de trades usando **Gemini 2.5 Flash** (API gratuita Google AI Studio).
- Lee `GEMINI_API_KEY` desde `.env` o variable de entorno.
- Genera lectura técnica objetiva de **Order Flow**: tipo de gráfico, niveles VAH/VAL/POC/VWAP, entrada/salida si están marcadas, desequilibrios/absorción en delta, dirección posterior del precio.
- **NUNCA inventa** lo que no se ve en la imagen.

### 13.2 PROHIBICIÓN ABSOLUTA DE EJECUCIÓN AUTOMÁTICA
- **NO ejecutar `vision_chart.py` al procesar paquetes de `_raw_json/`** (registro normal = silencioso, sin llamadas de visión).
- **NO ejecutar en auditorías cruzadas automáticas** ni en ningún workflow interno disparado por lenguaje natural.
- **SOLO ejecutar BAJO DEMANDA EXPLÍCITA DEL USUARIO** cuando diga literalmente:
  - "analiza las fotos de este trade"
  - "mira las capturas de estos trades"
  - "ejecuta vision_chart en estas imágenes"
  - "lee el gráfico de esta captura"

### 13.3 Uso Correcto (Bajo Demanda)
Cuando el usuario lo pida explícitamente:
1. Ejecutar: `python _scripts/vision_chart.py <ruta1.webp> [ruta2.webp ...]`
2. Añadir el resultado completo en la sección `## Lectura Visual del Gráfico` de la(s) ficha(s) correspondiente(s).
3. Si hay varias imágenes del mismo trade, analizarlas juntas en una sola llamada.

### 13.4 Dependencias
- `pip install google-generativeai python-dotenv`
- Archivo `.env` en raíz del proyecto con `GEMINI_API_KEY=tu_key_aquí`

---

## 14. PIPELINE DE DESPLIEGUE VERCEL (v7.4)

### 14.1 Puerto Local Actualizado
El servidor local ahora escucha en **puerto 8766** (cambio de 8765 a 8766 por `build_web.py`).
- URL local: `http://127.0.0.1:8766` o `http://[IP_LOCAL]:8766`

### 14.2 Post-requisitos Obligatorios (v7.4)
**Después de cualquier operación que modifique el journal** (procesar `_raw_json/` o tras ejecutar `vision_chart.py`), el agente debe:

1. **Ejecutar `build_web.py`** para regenerar `manifest.json`:
   ```bash
   python _scripts/build_web.py
   ```

2. **Commit y Push automático a GitHub** (si remoto `origin` configurado):
   ```bash
   git add .
   git commit -m "journal: actualizacion automatica"
   git push origin main
   # o git push origin main según rama configurada
   ```
   - Vercel despliega automáticamente al recibir el push

### 14.3 .gitignore Blindado (v7.4)
Ver `.gitignore` actualizado. **CRÍTICO:**
- `.env` nunca debe subirse (contiene API keys)
- `_raw_json/` nunca debe subirse
- `*.vbs` y scripts de inicio de Windows local

---

## 15. DESPLIEGUE AUTOMÁTICO VERCEL v7.5 (Cualquier cambio .md/imagen)

### 15.1 Disparador Obligatorio (v7.5)
A partir de ahora, **CUALQUIER** creación, edición, renombrado o borrado de archivos `.md` o imágenes en todo el proyecto (tanto apuntes y secciones de la wiki como fichas del journal o resúmenes) exige ejecutar automáticamente al terminar:

```bash
python _scripts/build_web.py
git add .
git commit -m "wiki: actualizacion automatica"
git push origin main
```

### 15.2 Por qué este disparador (v7.5)
- La web local (`index.html`) se regenera completamente con `build_web.py` cada vez que cambia el árbol de archivos
- Los enlaces `[[...]]`, el progreso del roadmap y la navegación lateral dependen del `manifest.json` actualizado
- Vercel despliega automáticamente al recibir push a `main`, por lo que todo cambio se refleja en producción sin intervención manual
- **Regla de oro:** Si modificas un `.md` o imagen, los 3 comandos anteriores son obligatorios antes de desconectar la sesión

### 15.3 Ámbito de aplicación
Este disparador cubre:
- **Wiki (`01_WIKI/`):** Cualquier nuevo archivo, rename o删除
- **Journal (`04_JOURNAL_BACKTEST/`, `05_JOURNAL_REAL/`):** Cualquier ficha `.md`, renombrado o borrado
- **Resúmenes (`00_RESUMEN_BACKTEST.md`, `00_RESUMEN_REAL.md`):** Cualquier cambio
- **Imágenes (`99_ASSETS/`):** Optimización y movimiento de imágenes
- **Cualquier otro `.md` o asset** en la raíz del proyecto

### 15.4 Ejemplo de flujo completo
1. Usuario crea/edita un `.md` en `01_WIKI/Setups/` o `04_JOURNAL_BACKTEST/2026-09/`
2. Agente termina la tarea actual
3. **Agente ejecuta automáticamente:**
   - `python _scripts/build_web.py` (regenera `manifest.json`)
   - `git add .` (stages todos los cambios)
   - `git commit -m "wiki: actualizacion automatica"` (commit con mensaje estándar)
   - `git push origin main` (despliega a Vercel)

### 15.5 Excepciones
- Solo se omite este flujo si el agente está seguro (mediante `verify-and-stop`) de que los cambios **no** afectan la estructura visible de la web (ej. solo cambios de metadatos internos, comentarios, formateo sin alterar contenido ni estructura)
- En caso de duda, **ejecutar siempre** los 3 comandos

---
 
## 16. ESTRUCTURA OBLIGATORIA FICHAS TRADE (v7.6)
 
A partir de ahora, **cada nuevo trade** procesado desde `_raw_json/` debe generar su ficha `.md` con esta estructura exacta e inmutable:
 
### 16.1 Frontmatter YAML (arriba)
Datos objetivos obligatorios: `fecha`, `hora`, `sesion` (`Londres`|`NY`|`Asia`), `tipo` (`Real`|`Backtest`), `activo`, `contratos`, `puntos_sl`, `riesgo_usd`, `resultado_r_num`, `pnl_usd`, `setup`, `bias_dia`, `resultado`, `tags`.
 
### 16.2 ## Descripción del trade (obligatorio, literal)
**Conservación literal de la explicación del usuario.**
- Se copia y pega **tal cual** la transcripción/texto original enviado por el usuario.
- **Prohibido parafrasear**, traducir términos, resumir o alterar expresiones.
- Solo corrección mínima de comas/faltas obvias de dictado por voz.
- Esta sección va **inmediatamente después del frontmatter**, antes de cualquier análisis técnico.
 
### 16.3 ## Datos y Estructura Técnica
Datos ordenados de forma limpia:
- **Contexto y Zona**: VAH/VAL/POC/VWAP, perfil, niveles clave
- **Gatillo / Confirmación**: Big Trade, absorción, CVD, divergencia, retesteo
- **Gestión**: Entrada, SL, TP, parciales, pirámide, runner
 
### 16.4 ## Análisis / Conclusiones
Desglose técnico y observaciones sobre la ejecución (lo que el agente aporta).
 
### 16.5 ## Capturas
Imágenes `.webp` incrustadas con rutas absolutas web (`/99_ASSETS/...`).
 
### 16.6 Resumen del orden obligatorio en la ficha
```markdown
---
frontmatter...
---
# Título
 
## Descripción del trade
[Texto literal del usuario]
 
## Datos y Estructura Técnica
[Datos estructurados]
 
## Análisis / Conclusiones
[Análisis del agente]
 
## Capturas
![...](/99_ASSETS/...)
```
 
---
 
## 17. BACKTESTING POR CUENTAS — 5x 50k FLEX (v7.7)
 
### 17.1 Flujo de Registro Trade a Trade vía `_raw_json/`
Cada vez que el usuario suba capturas a `_raw_json/` y envíe texto/descripción de un trade indicando a qué cuenta pertenece (`Cuenta 1`–`Cuenta 5`):
 
1. **Crea ficha independiente** en `04_JOURNAL_BACKTEST/YYYY-MM/` con formato `YYYY-MM-DD_C1_...md` (prefijo `C1`–`C5` según cuenta) e incluye `cuenta: "Cuenta X"` en el frontmatter YAML. Si no indica cuenta → `cuenta: "General"`.
2. **Conserva literal** la explicación del usuario bajo `## Descripción del trade` (regla v7.6).
3. **Recalcula automáticamente** el estado de las 5 evaluaciones 50k Flex en `04_JOURNAL_BACKTEST/00_RESUMEN_BACKTEST.md`:
   - Balance inicial: **$50,000** | Target: **+$3,000** | DLL: **-$1,200** | MLL EOD: **$2,000** con **bloqueo en $52,000** al llegar a $52,000 (MLL fijo en $50,000) | Consistencia: **50%** (ningún día >50% del beneficio total).
4. **Ejecuta siempre al terminar:**
   ```bash
   python _scripts/build_web.py
   git add . && git commit -m "journal: nuevo trade backtest" && git push origin main
   ```
   Para actualización instantánea en Vercel.
 
### 17.2 Apartado en `00_RESUMEN_BACKTEST.md`
- Trades antiguos sin cuenta → `cuenta: "General"` (histórico legado).
- Sección **`## Backtesting por Cuentas (Evaluaciones 50k Flex)`** arriba con tabla de estado de **Cuenta 1–5** (Balance, Suelo Drawdown EOD, Distancia al Target, Consistencia %, Estado: Activa/Aprobada/Suspendida) + **Histórico General (Legado)** abajo.
 
---
 
## 18. ESTRUCTURA OFICIAL: `06_ANALISIS_MACRO/` (v7.8)
 
Directorio oficial para archivos de macroeconomía, calendario económico y análisis de mercado generados semanalmente.
 
### 18.1 Archivos Base
 
| Archivo | Propósito |
|---------|-----------|
| `01_CALENDARIO_ECONOMICO.md` | Eventos económicos, expectativas de volatilidad, datos clave de la semana |
| `02_ANALISIS_SEMANAL.md` | Sesgo semanal, niveles clave, escenarios A/B/C, catalizadores macro |
| `03_RESULTADOS_COT.md` | Posicionamiento institucional, flujo de dinero inteligente, extremos COT |
| `04_EARNINGS.md` | Resultados trimestrales, empresas clave, impacto esperado en índices |
 
Formato de imagen de salida: `YYYY-MM-DD_calendario-semanal.png` o `.webp`
 
### 18.2 Protocolo Semanal — Dominicales (o bajo demanda)
 
**Fase 1 (Kilo / Recolección):**
- Recolectar y volcar en texto limpio los datos de la semana dentro de los 4 archivos de `06_ANALISIS_MACRO/`:
  - Calendario económico
  - Análisis semanal
  - Resultados del COT
  - Earnings
 
**Fase 2 (Antigravity / Visuales):**
- Una vez rellenos los `.md`, generar imágenes/calendarios visuales a partir de ellos (pendiente de programar cuando se disponga de las fuentes).
 
---
 
## 19. PROCESAMIENTO AUTOMÁTICO CALENDARIOS HTML (v7.9)
 
Cada vez que se suba a `_raw_json/` un archivo `YYYY-MM-DD_calendario-semanal.html` o `YYYY-MM_calendario-mensual.html`:
 
1. **Captura de pantalla:** Ejecutar Chrome/Edge headless (`--headless --screenshot --window-size=1920,1080`) para generar `.png` a 1920×1080 px en `99_ASSETS/`.
2. **Archivar HTML original:** Mover el `.html` a `06_ANALISIS_MACRO/historico/` (sin modificar su código).
3. **Actualizar `01_CALENDARIO_ECONOMICO.md`:** Incrustar el **Calendario Mensual** arriba y el **Calendario Semanal** debajo con rutas `../99_ASSETS/...`.
4. **Conservar histórico:** Los calendarios anteriores se mantienen en `01_CALENDARIO_ECONOMICO.md` para trazabilidad.
 
**Regla:** No modificar ni reescribir el HTML original. Solo capturar, archivar y actualizar el `.md` correspondiente.
 
---
 
## 20. CALENDARIO SEMANAL MÓVIL — INSTAGRAM STORIES 9:16 (v7.10)
 
Cuando deje en `_raw_json/` un archivo HTML con nombre `YYYY-MM-DD_calendario-semanal-movil.html` (o `calendario_semanal_movil.html` / `calendario_semanal_móvil.html`):
 
1. **No modifiques el código HTML.**
2. **Captura vertical 9:16 (1080 × 1920 px):** Ejecutar Chrome/Edge headless o Playwright con viewport `1080x1920` sobre ese archivo y guarda el PNG limpio en `99_ASSETS/YYYY-MM-DD_calendario-semanal-movil.png` (usando la fecha del lunes correspondiente).
3. **Archiva y publica en su sección:** Mueve el `.html` original a `06_ANALISIS_MACRO/historico/` con el mismo nombre normalizado. Añade la nueva semana arriba del todo en `06_ANALISIS_MACRO/05_CALENDARIO_MOVIL.md` conservando las anteriores debajo. **NO lo incrustes en `06_ANALISIS_MACRO/01_CALENDARIO_ECONOMICO.md`**.
 
## 25. PROCESAMIENTO AUTOMÁTICO EARNINGS (v7.11)
 
Cuando deje en `_raw_json/` archivos de earnings semanales:
- **No modifiques el código HTML.**
- **Si es `YYYY-MM-DD_earnings-semanales.html` (16:9):**
  1. Captura headless a **1920 × 1080 px** → `99_ASSETS/YYYY-MM-DD_earnings-semanales.png`.
  2. Mueve `.html` a `06_ANALISIS_MACRO/historico/`.
  3. Añade la nueva semana arriba en `06_ANALISIS_MACRO/02_EARNINGS.md`, conservando histórico.
- **Si es `YYYY-MM-DD_earnings-semanales-movil.html` (9:16):**
  1. Captura vertical headless **1080 × 1920 px** → `99_ASSETS/YYYY-MM-DD_earnings-semanales-movil.png`.
  2. Mueve `.html` a `06_ANALISIS_MACRO/historico/`.
  3. Añade la nueva semana arriba en `06_ANALISIS_MACRO/06_EARNINGS_MOVIL.md`, conservando histórico.
 
---
 
## 26. CONTEXTO / ANÁLISIS SEMANAL ESCRITO (v7.12)
 
Cuando deje en `_raw_json/` un archivo de texto con nombre `YYYY-MM-DD_contexto-semanal.txt` (o `.md`):
1. **Ubicación:** Añádelo en `06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md`, poniendo la nueva semana arriba del todo bajo su encabezado (`## Semana del ...`) y conservando debajo las semanas anteriores como histórico.
2. **Formato y restricciones:** Formatea el texto en Markdown limpio (negritas y listas) respetando el contenido, y aplica la prohibición estricta de no usar nunca la palabra "institucional" ni "institucionales".
3. **Limpieza:** Borra el archivo procesado de `_raw_json/`.
 
---
 
**FIN DE REGLAS v7.12 — DARK PREMIUM + AUTONOMÍA TOTAL + SIN COMANDOS `/` + TOKEN EFFICIENCY + SILENT REGISTRY + TELEGRAM PACKAGES + CLASIFICACIÓN v7.2 + VISIÓN BAJO DEMANDA v7.3 + VERCEL CI/CD v7.5 + ESTRUCTURA TRADE v7.6 + CUENTAS 50k v7.7 + ANALISIS MACRO v7.8 + CALENDARIOS HTML v7.9 + CALENDARIO MÓVIL 9:16 v7.10 + EARNINGS v7.11 + CONTEXTO SEMANAL v7.12**
