---
fecha: 2026-11-25
activo: NQ
tipo: backtest
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "DSTRADE"
tags: ["journal", "backtest", "estadistica", "sesion"]
---

# Plantilla de Journal Backtest (Sesiones de Práctica)

## Frontmatter YAML
```yaml
---
fecha: 2026-11-25
activo: NQ
tipo: backtest
activo: NQ
sesión: "NY"
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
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

### 2. Análisis Pre-Mercado
- **Contexto Macro**: Enlace a [[01_WIKI/Macroeconomia/00_Indice_Macro|00_Indice_Macro.md]]
- **Niveles Clave**: VAH/VAL/POC esperados
- **Setups Candidatos**: Lista de setups considerados
- **Decisión Final**: Setup seleccionado y justificación

### 3. Operaciones Ejecutadas
| Hora | Setup | Entrada | Stop | Target(s) | R Planificado | Resultado | Pips/USD | Comentario |
|---|---|---|---|---|---|---|---|---|
| 9:45 | [[Setup_Breakout_POC|Breakout POC]] | 4835.5 | 4820.0 | 4850.0 (R1) | +2.0R | +2.5R | +250 | SL hit, salida manual |
| 10:30 | [[Setup_Reversal_Exhaustion|Reversal Exhaustion]] | 4845.0 | 4855.0 | 4865.0 (R1) | +2.0R | -1.0R | -100 | No hubo agresión, cerré |
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

### 4. Estadísticas de la Sesión
- **Total Operaciones**: X
- **Win Rate**: X%
- **Profit Factor**: X.X
- **Expectancy**: X pips por trade
- **Max Drawdown**: X pips/USD
- **Cumplimiento Plan**: X%
- **Riesgo por Trade**: % de capital

### 5. Aprendizajes y Ajustes
- **Lecciones Clave**: Qué funcionó, qué no
- **Ajustes para Siguiente Sesión**: Cambios en estrategia, gestión, psicología
- **Próximos Pasos**: Setups a practicar, zonas a estudiar

---

## Enlaces Relacionados
- [[01_WIKI/Setups/|Setups Wiki]] — Referencia de setups
- [[01_WIKI/Psicologia_Gestion/|Psicología & Gestión]] — Gestión de riesgo
- [[00_ROADMAP]] — Progreso en learning curve
- [[01_WIKI/Psicologia_Gestion/Journaling_Estructurado|Journaling Estructurado]] — Métricas conductuales