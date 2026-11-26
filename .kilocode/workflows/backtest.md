---
name: backtest
description: Protocolo de registro de operación de backtest en 04_JOURNAL_BACKTEST/ con optimización de imagen automática
trigger: "/backtest"
---

# Workflow: /backtest — Registro de Operación Backtest

## Qué hace
Cuando el usuario invoca `/backtest` (o pega una captura con datos de backtest), este workflow:
1. Detecta la imagen/captura y la optimiza
2. Guarda la imagen en `99_ASSETS/backtest/`
3. Crea/actualiza la nota en `04_JOURNAL_BACKTEST/YYYY-MM-DD_<Setup>_<Resultado>.md`
4. Registra: Fecha, Activo/Sesión, Resultado (Win/Loss/BE, R:R), Motivo entrada/salida, Emociones/Ejecución, captura incrustada

## Pasos de ejecución automática

### 1. Input del usuario
El usuario proporciona (en cualquier orden):
- Captura de pantalla (pegada en chat o ruta de archivo)
- Fecha de la operación (o usa hoy)
- Activo: NQ / MNQ / ES / MES / OTRO
- Sesión: London / NY / Asia / Overlap
- Setup usado (nombre exacto del setup de la Wiki)
- Resultado: Win / Loss / BE
- R:R real (ej: +2.5R, -1.0R, 0.0R)
- Motivo de entrada
- Motivo de salida
- Estado emocional / calidad ejecución (1-10)

### 2. Optimización de imagen
```python
# Usar _scripts/optimize_image.py
# Input: imagen original (cualquier formato)
# Output: 99_ASSETS/backtest/YYYY-MM-DD_<Setup>_<Resultado>.webp
# Calidad: 80, method=6 (WEBP óptimo)
```

### 3. Generación de nota
**Ruta:** `04_JOURNAL_BACKTEST/YYYY-MM-DD_<Setup>_<Resultado>.md`

**Frontmatter YAML:**
```yaml
---
fecha: YYYY-MM-DD
activo: NQ
tipo: backtest
setup: "Nombre del Setup"
sesion: "NY"
bias_dia: BULLISH
resultado_r: "+2.5R"
resultado_tipo: "WIN"  # WIN | LOSS | BE
autor: "DSTRADE"
tags: ["backtest", "nombre-setup", "win"]
imagen: "/99_ASSETS/backtest/YYYY-MM-DD_<Setup>_<Resultado>.webp"
---
```

**Contenido:**
```markdown
# Backtest: YYYY-MM-DD — <Setup> — <WIN/LOSS/BE>

![Captura backtest](/99_ASSETS/backtest/YYYY-MM-DD_<Setup>_<Resultado>.webp)

## Resumen
- **Fecha:** YYYY-MM-DD
- **Activo/Sesión:** NQ — NY
- **Setup:** [[01_WIKI/Setups/Setup_Nombre|Nombre del Setup]]
- **Resultado:** WIN (+2.5R)
- **Bias del día:** [[02_BIAS_MENTOR/YYYY-MM-DD_Bias|Bias diario]]

## Análisis
### Entrada
- **Precio:** 4835.5
- **Motivo:** Retest VWAP + absorción compradora + Delta favorable
- **Stop Loss:** 4828.0 (debajo de agresión)

### Salida
- **Precio:** 4850.0
- **Motivo:** Target 1 (R1) en VAH alcanzado, trailing activado
- **R:R Real:** +2.5R

### Emociones / Ejecución
- **Estado pre-trade:** 8/10 (calmo, plan claro)
- **Durante trade:** 7/10 (duda leve en pullback, mantuve plan)
- **Post-trade:** 9/10 (satisfecho, disciplina mantenida)
- **Cumplimiento plan:** 100%

## Lecciones
- La absorción en VWAP fue clave para confirmar
- No mover SL aunque precio lateralice cerca
- Próxima vez: considerar parcial en R1 (POC) como dice el plan
```

### 4. Actualización de índices
- Actualizar `04_JOURNAL_BACKTEST/00_Indice_Backtest.md` (tabla resumen por fecha, setup, resultado)
- Marcar `[x]` en `00_ROADMAP.md` si corresponde a tarea de Fase 4

---

## Invocación
El usuario escribe: `/backtest` seguido de los datos, o pega la imagen y el agente detecta automáticamente que es backtest por el contexto.