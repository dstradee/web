---
name: trade
description: Protocolo de registro de operación real/fondeo en 05_JOURNAL_REAL/ con optimización de imagen automática
trigger: "/trade"
---

# Workflow: /trade — Registro de Operación Real / Fondeo

## Qué hace
Cuando el usuario invoca `/trade` (o pega una captura con datos de operación real), este workflow:
1. Detecta la imagen/captura y la optimiza
2. Guarda la imagen en `99_ASSETS/real/`
3. Crea/actualiza la nota en `05_JOURNAL_REAL/YYYY-MM-DD_<Setup>_<Resultado>.md`
4. Registra: Fecha, Activo/Sesión, Resultado (Win/Loss/BE, R:R), Motivo entrada/salida, Emociones/Ejecución, **slippage, comisión, latencia**, captura incrustada

## Pasos de ejecución automática

### 1. Input del usuario
El usuario proporciona (en cualquier orden):
- Captura de pantalla (pegada en chat o ruta de archivo)
- Fecha de la operación (o usa hoy)
- Activo: NQ / MNQ / ES / MES / OTRO
- Sesión: London / NY / Asia / Overlap
- Setup usado (nombre exacto del setup de la Wiki)
- Tipo de cuenta: Propia / Fondeada (Lucid / Funded Next / OTRO)
- Resultado: Win / Loss / BE
- R:R real (ej: +2.5R, -1.0R, 0.0R)
- Motivo de entrada
- Motivo de salida
- **Slippage** (ticks/puntos)
- **Comisión** (USD)
- **Latencia** (ms)
- Estado emocional / calidad ejecución (1-10)

### 2. Optimización de imagen
```python
# Usar _scripts/optimize_image.py
# Input: imagen original
# Output: 99_ASSETS/real/YYYY-MM-DD_<Setup>_<Resultado>.webp
# Calidad: 80, method=6
```

### 3. Generación de nota
**Ruta:** `05_JOURNAL_REAL/YYYY-MM-DD_<Setup>_<Resultado>.md`

**Frontmatter YAML:**
```yaml
---
fecha: YYYY-MM-DD
activo: NQ
tipo: real
setup: "Nombre del Setup"
sesion: "NY"
cuenta: "FUNDED_NEXT"  # PROPIA | LUCID | FUNDED_NEXT | OTRO
bias_dia: BULLISH
resultado_r: "+2.5R"
resultado_tipo: "WIN"  # WIN | LOSS | BE
autor: "DSTRADE"
tags: ["real", "fondeo", "nombre-setup", "win"]
imagen: "/99_ASSETS/real/YYYY-MM-DD_<Setup>_<Resultado>.webp"
slippage_ticks: 0.5
comision_usd: 2.50
latencia_ms: 120
---
```

**Contenido:**
```markdown
# Real: YYYY-MM-DD — <Setup> — <WIN/LOSS/BE>

![Captura real](/99_ASSETS/real/YYYY-MM-DD_<Setup>_<Resultado>.webp)

## Resumen
- **Fecha:** YYYY-MM-DD
- **Activo/Sesión:** NQ — NY
- **Cuenta:** Funded Next (1/5 riesgo, max 3 trades/día)
- **Setup:** [[01_WIKI/Setups/Setup_Nombre|Nombre del Setup]]
- **Resultado:** WIN (+2.5R)
- **Bias del día:** [[02_BIAS_MENTOR/YYYY-MM-DD_Bias|Bias diario]]

## Ejecución Real
### Entrada
- **Precio:** 4835.5
- **Tamaño:** 2 contratos
- **Motivo:** Retest VWAP + absorción compradora + Delta favorable
- **Stop Loss:** 4828.0 (debajo de agresión)

### Salida
- **Precio:** 4850.0
- **Motivo:** Target 1 (R1) en VAH alcanzado, trailing activado
- **R:R Real:** +2.5R

### Costos de Ejecución
- **Slippage:** 0.5 ticks
- **Comisión:** $2.50
- **Latencia:** 120 ms
- **P&L Neto:** +$247.50 (después de costos)

## Emociones / Calidad
- **Estado pre-trade:** 8/10 (calmo, plan claro, risk definido)
- **Durante trade:** 7/10 (duda leve en pullback, mantuve plan, no moví SL)
- **Post-trade:** 9/10 (disciplina mantenida)
- **Cumplimiento plan:** 100%
- **Regla risk check:** ✅ 1 trade hoy, dentro de límites diarios

## Lecciones
- La absorción en VWAP fue clave para confirmar
- Slippage aceptable en hora pico NY
- Próxima vez: considerar entrada con límite en lugar de market para reducir slippage
- Verificar regla consistency de Funded Next (no >X% ganancia en un día)
```

### 4. Actualización de índices y métricas
- Actualizar `05_JOURNAL_REAL/00_Indice_Real.md` (tabla resumen por fecha, activo, sesión, setup, resultado)
- Verificar límites de riesgo diarios (max loss, max trades, consistency rule)
- Marcar `[x]` en `00_ROADMAP.md` si corresponde a tarea de Fase 4

---

## Invocación
El usuario escribe: `/trade` seguido de los datos, o pega la imagen y el agente detecta automáticamente que es operación real por el contexto (menciona cuenta fondeada, slippage, comisión, etc.).