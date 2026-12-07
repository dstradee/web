---

## 23. INFORME PDF SEMANAL (v7.14)

- **Validación estricta de 4 secciones:** Antes de generar el PDF, verifica que para la semana `YYYY-MM-DD` existan datos reales en los 4 archivos:
  - `06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md`
  - `06_ANALISIS_MACRO/01_CALENDARIO_ECONOMICO.md`
  - `06_ANALISIS_MACRO/02_EARNINGS.md`
  - `06_ANALISIS_MACRO/04_COT.md`
- **Abortar si falta contenido:** Si falta cualquiera de las 4 secciones (ej: `04_COT.md` sin datos para esa semana), **abortar la generación del PDF** e informar qué apartados faltan.
- **Maquetación con 4 bloques:** Si están las 4 secciones completas, incluir en el PDF los bloques de:
  1. Contexto de Mercado
  2. Calendario Económico
  3. Earnings de la Semana
  4. COT (Commitments of Traders)
- **Script actualizado:** Usar `_scripts/generar_pdf_semanal.py` con la lógica de verificación y maquetación de 4 bloques.

- Al procesar los archivos semanales de `_raw_json/` (texto, calendario PNG, earnings PNG), **generar antes de limpiar** el PDF consolidado.
- Ejecutar `python _scripts/generar_pdf_semanal.py` (detecta automáticamente la fecha más reciente o acepta una fecha como argumento).
- El script lee `YYYY-MM-DD_contexto-semanal.txt` (o su versión ya procesada en `06_ANALISIS_MACRO/03_CONTEXTO_SEMANAL.md`), elimina cualquier aparición de "institucional" o "institucionales", e incluye las imágenes `99_ASSETS/YYYY-MM-DD_calendario-semanal.png` y `99_ASSETS/YYYY-MM-DD_earnings-semanales.png` si existen.
- Usa Playwright para renderizar HTML con la estética DSTRADE (fondo `#151B26`, tarjetas `#1E2636`, texto `#FFFFFF`, acento `#E06E47`, fuente `Montserrat`) y exportar a PDF A4 con `print_background=True`.
- Guarda el PDF directamente en **`99_ASSETS/YYYY-MM-DD_Analisis-Semanal-DSTRADE.pdf`** sin crear carpetas ni páginas `.md` adicionales.
- Después del PDF, procede con la limpieza habitual de `_raw_json/`, ejecuta `python _scripts/build_web.py` y realiza `git add . && git commit -m "macro: actualizacion semanal y PDF" && git push origin main`.

---
