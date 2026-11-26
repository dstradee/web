---
fecha: 2026-11-25
activo: NQ
tipo: real
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "DSTRADE"
tags: ["journal", "real", "ejecucion", "trading"]
---

# Plantilla de Journal Real (Trading en Vivo)

## Frontmatter YAML
```yaml
---
fecha: 2026-11-25
activo: NQ
tipo: real
sesión: "NY"
setup: "Breakout POC"
bias_dia: BULLISH
resultado_r: "+2.5R"
autor: "DSTRADE"
---
```

## Secciones del Journal

### 1. Resumen de Sesión
- **Fecha**: Fecha de la sesión
- **Activo**: NQ, ES, EURUSD, BTC, OTRO
- **Sesión**: NY, London, Asia (horario específico)
- **Duración**: Horas operadas
- **Bias Diario**: Enlace a [[02_BIAS_MENTOR/Template_Bias_Diario|Template Bias]]

### 2. Contexto y Preparación
- **Macro**: Enlace a [[01_WIKI/Macroeconomia/00_Indice_Macro|00_Indice_Macro.md]]
- **Niveles Clave**: VAH/VAL/POC observados en tiempo real
- **Horario**: Horas de mayor actividad
- **Estado Emocional**: 1-5 (antes de operar)

### 3. Operaciones Ejecutadas
| Hora | Setup | Entrada | Stop | Target(s) | R Planificado | R Real | Pips/USD | Slippage | Comisión | Latencia | Comentario |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9:45 | [[Setup_Breakout_POC|Breakout POC]] | 4835.5 | 4820.0 | 4850.0 (R1) | +2.0R | +2.5R | +250 | 0.5 | 0.8 | 120ms | SL hit, salida manual |
| 10:30 | [[Setup_Reversal_Exhaustion|Reversal Exhaustion]] | 4845.0 | 4855.0 | 4865.0 (R1) | +2.0R | -1.0R | -100 | 0.3 | 0.5 | 80ms | No hubo agresión, cerré |
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

### 4. Métricas de Ejecución
- **Total Operaciones**: X
- **Win Rate**: X%
- **Profit Factor**: X.X
- **Expectancy**: X pips por trade
- **Max Drawdown**: X pips/USD
- **Cumplimiento Plan**: X%
- **Estado Emocional Post-Sesión**: 1-5
- **Captura en 99_ASSETS/**: Fotos de pantalla, gráfico de sesión

### 5. Aprendizajes y Plan
- **Lecciones Clave**: Qué funcionó, qué no, por qué
- **Ajustes para Mañana**: Cambios en estrategia, gestión, zonas
- **Próximos Pasos**: Setups a practicar, sesion objetivo

---

## Enlaces Relacionados
- [[01_WIKI/Setups/|Setups Wiki]] — Referencia de setups
- [[01_WIKI/Psicologia_Gestion/|Psicología & Gestión]] — Gestión de riesgo y emoción
- [[00_ROADMAP]] — Progreso en learning curve
- [[01_WIKI/Psicologia_Gestion/Journaling_Estructurado|Journaling Estructurado]] — Métricas conductuales
- [[99_ASSETS/curso/|99_ASSETS/curso/]] — Capturas de pantalla de la sesión