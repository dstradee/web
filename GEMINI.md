# Reglas Antigravity DSTRADE — v7.19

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

## 5. PROTOCOLO SEMANAL DSTRADE (REGLA FIJA v7.19)
Este flujo es automático y prioritario ante cualquier subida de datos macro.

### 5.1 Paso 1: Procesar subida
Cuando el usuario diga **"procesa lo que hay en _raw_json/"** o **"procesa los datos semanales"**:
1. Inspeccionar `_raw_json/`.
2. Si hay `YYYY-MM-DD_datos-semanales.txt`:
   - Ejecutar `python _scripts/procesar_datos_semanales.py`.
   - Este script:
     - Divide por `## CONTEXTO|CALENDARIO|EARNINGS|COT`.
     - Limpia "institucional/es".
     - Actualiza los `.md` en `06_ANALISIS_MACRO/` (sección `## Semana del YYYY-MM-DD`).
     - **Archiva automáticamente** semanas anteriores en `99_ASSETS/historico/YYYY-MM/Semana_YYYY-MM-DD/`.
     - **Genera el PDF semanal** y lo guarda en `99_ASSETS/` (solo semana activa).
     - Hace `git push`.
3. Procesar cualquier otro archivo (PDFs, imágenes) según reglas de enrutamiento (Sección 6).
4. Ejecutar `python _scripts/build_web.py`.

### 5.2 Publicación en Discord (MANUAL)
Cuando el usuario pida enviar un canal específico (ej. **"manda solo el COT"**, **"manda solo Earnings"**) o todos:
1. Ejecutar `python _scripts/publicar_discord.py --canal <nombre>`, donde `<nombre>` ∈ {`analisis`, `cot`, `earnings`, `mensual`, `todos`}.
2. Variantes permitidas:
   - `--con-pdf`: Adjunta el PDF semanal si existe.
   - `--mensual`: Publica el calendario mensual (solo con `--canal mensual` o `--canal todos`).
3. El script:
   - Limpia "institucional/es" y enlaces de imagen.
   - Divide mensajes largos (>1950 caracteres).
   - Adjunta capturas PNG correspondientes si existen.
   - **Seguridad**: El archivo `.env` con los webhooks NUNCA debe subirse a Git.

### 5.3 Archivos Macro Desktop + Móvil (UBICACIONES FIJAS)
Tras procesar la semana, **actualizar siempre estos 6 archivos** en `06_ANALISIS_MACRO/` añadiendo la nueva semana arriba:

| Archivo | Contenido | Imagen vinculada |
|---------|-----------|------------------|
| `01_CALENDARIO_ECONOMICO.md` | Calendario desktop 16:9 | `../99_ASSETS/YYYY-MM-DD_calendario-semanal.png` |
| `02_EARNINGS.md` | Earnings desktop 16:9 | `../99_ASSETS/YYYY-MM-DD_earnings-semanales.png` |
| `03_CONTEXTO_SEMANAL.md` | Contexto + sesgo + niveles | (sin imagen) |
| `04_COT.md` | COT posicionamiento | (sin imagen) |
| `05_CALENDARIO_MOVIL.md` | **Calendario móvil 9:16 (Instagram Stories)** | `../99_ASSETS/YYYY-MM-DD_calendario-semanal-movil.png` |
| `06_EARNINGS_MOVIL.md` | **Earnings móvil 9:16 (Instagram Stories)** | `../99_ASSETS/YYYY-MM-DD_earnings-semanales-movil.png` |

**Regla:** La semana nueva va **arriba** (encabezado `## Semana del YYYY-MM-DD`), la anterior se queda debajo. Frontmatter `fecha` = semana nueva.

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

## 11. Radar Automático de Descuentos de Fondeo (v7.20)
- **Workflow GitHub Actions:** `.github/workflows/radar_descuentos.yml` (cron cada 2h `0 */2 * * *` + `workflow_dispatch`).
- **Script:** `_scripts/radar_descuentos.py` + plantilla `_scripts/plantilla_descuento.html` (1200×630) + config `_scripts/radar_props_config.json`.
- **Estado persistente:** `_scripts/radar_hashes.json` (evita llamadas NVIDIA innecesarias) y `_scripts/descuentos_vistos.json` (evita duplicados en Discord).
- **Secrets en GitHub:** `NVIDIA_API_KEY` y `DISCORD_WEBHOOK_DESCUENTOS`. Prohibido usar "institucional/es".
