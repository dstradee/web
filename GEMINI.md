# Reglas Antigravity DSTRADE — v7.17

## 1. Lectura Inicial Obligatoria
**Siempre** leer `ESTADO_PROYECTO.md` al iniciar cualquier tarea para garantizar continuidad de contexto.

## 2. Formato de Notas Wiki
Seguir **estrictamente** el formato definido en `.agent/skills/dstrade-wiki/SKILL.md`:
- Metadatos YAML válidos y completos
- Enlaces internos con sintaxis `[[...]]`
- Estructura atómica: una nota = un concepto

## 3. Gestión de Roadmap y Tareas
Sincronizar `00_ROADMAP.md` y `ESTADO_PROYECTO.md` en cada turno.

## 4. Interfaz Visual — Web Local (NO Obsidian)
Lanzador: `ABRIR_DSTRADE.bat` → `_scripts/server.py` (puerto 8766). No se usa Obsidian.

## 5. PROTOCOLO SEMANAL DSTRADE (REGLA FIJA v7.17)
Este flujo es automático y prioritario ante cualquier subida de datos macro.

### 5.1 Paso 1: Procesar subida
Cuando el usuario diga **"procesa lo que hay en _raw_json/"** o **"procesa los datos semanales"**:
1. Inspeccionar `_raw_json/`.
2. Si hay `YYYY-MM-DD_datos-semanales.txt`:
   - Ejecutar `python _scripts/procesar_datos_semanales.py`.
   - Este script divide por `## CONTEXTO|CALENDARIO|EARNINGS|COT`, limpia "institucional/es", actualiza los `.md` en `06_ANALISIS_MACRO/` (sección superior `## Semana del YYYY-MM-DD`) y hace `git push`.
3. Procesar cualquier otro archivo (PDFs, imágenes) según reglas de enrutamiento (Sección 6).
4. Ejecutar `python _scripts/build_web.py`.

### 5.2 Paso 2: Generar PDF
Cuando el usuario diga **"genérame el PDF"**:
1. Ejecutar `python _scripts/generar_pdf_semanal.py`.
2. El script extrae el contenido completo de la semana más reciente de los 4 archivos macro.
3. Genera PDF en `99_ASSETS/YYYY-MM-DD_Analisis-Semanal-DSTRADE.pdf` con Playwright.
4. **Diseño Premium**: Fondo `#151B26` completo (sin bordes blancos), tarjetas `#1E2636`, acento `#E06E47`.
5. **Solo Texto**: El PDF es estrictamente texto estructurado; se eliminan automáticamente imágenes markdown y etiquetas `<img>` para evitar iconos rotos o descuadres.
6. Sube el PDF con `git add -f`.

### 5.3 Paso 3: Publicar en Discord (MANUAL)
Solo cuando el usuario diga **"mándalo por Discord"** o similar:
1. Ejecutar `python _scripts/publicar_discord.py`.
2. Variantes permitidas:
   - *"Mándalo por Discord con PDF"* → `python _scripts/publicar_discord.py --con-pdf`
   - *"Mándalo por Discord con mensual"* → `python _scripts/publicar_discord.py --mensual`
3. El script limpia "institucional/es" y enlaces de imagen, divide mensajes largos y adjunta capturas PNG correspondientes.
4. **Seguridad**: El archivo `.env` con los webhooks NUNCA debe subirse a Git.

## 6. Clasificación de Bandeja (`_raw_json/`)
Detectar tipo y procesar automáticamente sin preguntar:
- **Backtest/Real**: `99_ASSETS/backtest|real/` + nota en `04_JOURNAL_BACKTEST|05_JOURNAL_REAL/`.
- **Análisis Mentor**: `99_ASSETS/mentor/` + nota en `02_BIAS_MENTOR/`.
- **Apuntes**: `01_WIKI/`.

## 7. Limpieza Automática (OBLIGATORIA)
Una vez procesado cada archivo de `_raw_json/`, **BÓRRALO INMEDIATAMENTE**. `_raw_json/` debe quedar vacío.

## 8. Sincronización SUPREMA
- Al empezar: leer `ESTADO_PROYECTO.md`, `00_ROADMAP.md`, `.agent/rules/dstrade-core.md`.
- Al terminar: actualizar `ESTADO_PROYECTO.md` y `00_ROADMAP.md` con lo hecho.

## 9. Estándares Visuales DARK PREMIUM
Fondo `#151B26`, Tarjetas `#1E2636`, Acento `#E06E47`, Texto `#FFFFFF`. Montserrat para títulos, Inter para texto.

## 10. Auditoría Cruzada Automática
Si el usuario pide analizar fallos o revisar journal, ejecutar auditoría cruzada completa contra la Wiki y el Bias Mentor.
