---
name: analizar
description: Auditoría cruzada Journal (Backtest + Real) vs Wiki (01_WIKI/ + 02_BIAS_MENTOR/) — detecta errores, incumplimientos y entrega 3 ajustes concretos
trigger: "/analizar"
---

# Workflow: /analizar — Auditoría Cruzada Journal vs Wiki

## Qué hace
Cuando el usuario invoque `/analizar` (o pida revisar sus trades), este workflow:
1. Lee **todas** las entradas de `04_JOURNAL_BACKTEST/` y `05_JOURNAL_REAL/`
2. Inspecciona visualmente las capturas en `99_ASSETS/backtest/` y `99_ASSETS/real/`
3. Cruza cada operación contra reglas teóricas de `01_WIKI/` y sesgo vigente en `02_BIAS_MENTOR/`
4. Entrega informe directo sin filtros con: Winrate/R:R por setup, errores recurrentes, incumplimientos plan mentor, 3 ajustes concretos
5. Guarda copia en `06_AUDITORIAS/YYYY-MM-DD_Auditoria.md`

---

## PASO 1: Lectura exhaustiva de Journals

### 1.1 Listar archivos
```bash
# Backtest
ls 04_JOURNAL_BACKTEST/*.md
# Real
ls 05_JOURNAL_REAL/*.md
```

### 1.2 Leer cada entrada
Para cada archivo (excluyendo `Template_*.md` y `00_Indice_*.md`):
- Extraer: fecha, activo, sesión, setup, entrada, SL, targets, R:R planificado vs real, resultado, emociones, cumplimiento plan, captura
- Registrar en array estructurado para análisis posterior

---

## PASO 2: Inspección visual de capturas (99_ASSETS/)

### 2.1 Abrir y analizar cada imagen referenciada
Para cada trade con `imagen:` en frontmatter:
- Abrir imagen en `99_ASSETS/backtest/` o `99_ASSETS/real/`
- Analizar visualmente:
  - **Entrada real** vs teórica (¿coincide con zona de interés?)
  - **Stop Loss** colocado (¿fuera de zona de valor? ¿debajo/encima de absorción?)
  - **Targets** (¿R1 en POC/VAH/VAL? ¿Runner bien gestionado?)
  - **Contexto visible** (¿perfil D/P/b/B? ¿VWAP? ¿IB? ¿LVN/HVN?)
  - **Footprint/Delta visible** (¿absorción? ¿agresión? ¿delta divergente?)
  - **Big Trades/CVD** (¿confirmación presente?)
  - **Gestión visible** (¿parcial en R1? ¿trailing? ¿SL movido?)

### 2.2 Registrar hallazgos visuales
Añadir al array del trade: `visual_issues[]`, `visual_confirmations[]`

---

## PASO 3: Cruce contra reglas teóricas (01_WIKI/)

### 3.1 Validar Pilares CZC (Los_Tres_Pilares_CZC.md)
Para cada trade, verificar:
| Pilar | Qué comprobar | Fuente en Wiki |
|---|---|---|
| **Contexto** | ¿Perfil D/P/b/B identificado? ¿Bias macro alineado? | `Perfiles_Volumen.md`, `Como_Determinar_Bias_Diario.md` |
| **Zona** | ¿Entrada en VAH/VAL/POC/VWAP/IB/LVN/HVN? | `Como_Marcar_Zonas.md`, `Perfiles_Volumen.md` |
| **Confirmación** | ¿Absorción + Agresión? ¿Big Trades? ¿CVD/Delta? | `Absorcion_Agotamiento.md`, `CVD_Divergencias_Absorciones.md`, `Big_Trades.md`, `Footprint_Charts.md` |

### 3.2 Validar Setup específico
Leer la nota del setup usado (ej: `Setup_Breakout_POC.md`, `Setup_Reversal_Exhaustion.md`, etc.) y comprobar:
- ¿Se siguieron los checklists de entrada?
- ¿SL colocado según reglas del setup?
- ¿Targets según R:R mínimo del setup?
- ¿Invalidación respetada?

### 3.3 Validar Gestión Monetaria
- `Gestion_Riesgo_Fondeo.md`: ¿Riesgo por trade (1/10 propio, 1/5 fondeada)? ¿Max trades/día (3-4)? ¿Max loss diario?
- `Journaling_Estructurado.md`: ¿Métricas registradas?

### 3.4 Validar Horarios y Sesiones
- `Plan_Trading_Diario.md`: ¿Operó en ventana correcta (Londres 9-11, NY 15:30-17:30)?
- `Initial_Balance_IB.md`: ¿Usó IB 60m/30m correctamente?
- `Operar_Rangos.md` / `Operar_Rupturas.md`: ¿Aplicó lógica correcta según perfil?

---

## PASO 4: Cruce contra sesgo vigente (02_BIAS_MENTOR/)

### 4.1 Leer bias del día del trade
Buscar `02_BIAS_MENTOR/YYYY-MM-DD_Bias.md` correspondiente a la fecha del trade.

### 4.2 Comparar
| Aspecto | Qué verificar |
|---|---|
| **Bias direccional** | ¿Trade alineado con bias (BULLISH→LONG, BEARISH→SHORT, NEUTRAL→RANGE)? |
| **Escenarios** | ¿Trade corresponde a Escenario A/B/C previsto? |
| **Setups candidatos** | ¿Setup usado está en lista de candidatos del bias? |
| **Niveles clave** | ¿Entrada/SL/targets respetan VAH/VAL/POC/VWAP/IB del bias? |
| **Confianza** | ¿Operó setups de baja confianza del bias? |

### 4.3 Leer análisis semanal (si existe)
Buscar `02_BIAS_MENTOR/Analisis_Semanales/YYYY-MM-DD_Analisis_Semanal.md` de esa semana para contexto macro adicional.

---

## PASO 5: Generación del Informe

### 5.1 Calcular métricas agregadas
```python
# Pseudocódigo
trades_backtest = [t for t in all_trades if t.tipo == 'backtest']
trades_real = [t for t in all_trades if t.tipo == 'real']

winrate_global = sum(t.resultado_tipo == 'WIN' for t in all_trades) / len(all_trades)
rr_medio = mean(t.resultado_r for t in all_trades)
cumplimiento_mentor = sum(t.cumplimiento_plan for t in all_trades) / len(all_trades)

# Por setup
for setup in unique_setups:
    setup_trades = [t for t in all_trades if t.setup == setup]
    winrate = sum(t.resultado_tipo == 'WIN' for t in setup_trades) / len(setup_trades)
    rr = mean(t.resultado_r for t in setup_trades)
    errores = collect_errors(setup_trades)
```

### 5.2 Detectar errores recurrentes (priorizar por frecuencia)
Ejemplos de patrones a buscar:
- **SL mal puesto**: Dentro de zona de valor, muy ajustado, sin respetar absorción
- **Entrada sin confirmación**: Sin absorción, sin agresión, sin Big Trades, sin CVD
- **Perseguir precio**: Entrada lejos de zona, FOMO en momentum
- **Overtrading**: >2 trades/día, operar fuera de ventana, operar setups no candidatos
- **Gestión incorrecta**: No parcial en R1, SL movido en contra, no trailing, runner mal gestionado
- **Contexto ignorado**: Operar contra bias, operar setup P en contexto D, ignorar perfil compuesto
- **Incumplimiento bias**: LONG en día BEARISH sin absorción extrema confirmada

### 5.3 Detectar incumplimientos plan mentor
Para cada trade:
- Si `bias_dia` del trade ≠ `bias_dia` del bias diario → **INCUMPLIMIENTO**
- Si setup no está en `setups_candidatos` del bias → **INCUMPLIMIENTO**
- Si entrada fuera de `niveles_clave` del bias → **INCUMPLIMIENTO**
- Si `confianza` del bias ≤ 2 y operó → **INCUMPLIMIENTO**

### 5.4 Seleccionar 3 ajustes concretos (prioridad: impacto × frecuencia)
Criterios:
1. **Alto impacto + Alta frecuencia** → Ajuste #1
2. **Alto impacto + Media frecuencia** → Ajuste #2
3. **Medio impacto + Alta frecuencia** → Ajuste #3

Ejemplos de ajustes bien formulados:
- "Colocar SL **siempre** fuera de zona de valor (debajo/encima de absorción visible en Footprint/Bookmap), nunca en máximo/mínimo de vela"
- "NO operar setups direccionales (LONG/SHORT) cuando bias diario sea NEUTRAL/RANGE salvo absorción extrema confirmada en VAH/VAL + CVD divergente"
- "Ejecutar **parcial obligatorio en R1 (POC/VAH/VAL)** en todos los trades de continuación; mover SL a BE + 2 ticks tras parcial"

---

## PASO 6: Guardar y Entregar Informe

### 6.1 Crear carpeta si no existe
`06_AUDITORIAS/` (crear si no existe)

### 6.2 Guardar archivo
`06_AUDITORIAS/YYYY-MM-DD_Auditoria.md` (fecha de hoy)

### 6.3 Formato exacto del archivo
```markdown
# Auditoría: YYYY-MM-DD — Backtest + Real
## Resumen Ejecutivo
- Total trades analizados: X (Backtest: Y, Real: Z)
- Winrate global: XX% | R:R medio: X.XX
- Cumplimiento plan mentor: XX%

## Por Setup
| Setup | Trades | Win% | R:R medio | Errores frecuentes |
|---|---|---|---|---|
| Breakout POC | 5 | 60% | +1.8R | SL dentro de POC, entrada sin retesteo |
| Reversal Exhaustion | 3 | 33% | -0.5R | Entrada sin absorción confirmada, perseguir precio |
| Pullback VWAP | 4 | 75% | +2.2R | — |
| VAH/VAL Reject | 2 | 50% | +1.0R | SL mal puesto (en high vela) |

## Errores Recurrentes (Capturas)
1. **SL dentro de zona de valor** (3 trades): SL colocado en POC/VAH en lugar de debajo/encima de absorción visible en Footprint. Ref: `99_ASSETS/real/2026-11-20_Breakout_POC_WIN.webp`
2. **Entrada sin absorción confirmada** (4 trades): Operó Reversal Exhaustion sin ver agresión opuesta + absorción previa. Ref: `99_ASSETS/backtest/2026-11-18_Reversal_Exhaustion_LOSS.webp`
3. **Perseguir precio en momentum** (2 trades): Entrada tras movimiento de 15 ticks sin pullback a VWAP/IB. Ref: `99_ASSETS/real/2026-11-22_Momentum_Continuation_LOSS.webp`
4. **Overtrading / fuera de ventana** (1 trade): Operó a las 12:00 NY (fuera de ventana 15:30-17:30). Ref: `99_ASSETS/real/2026-11-19_IB_Breakout_LOSS.webp`

## Incumplimientos Plan Mentor
- **2026-11-20 Breakout POC**: Bias diario BEARISH, operó LONG sin absorción extrema en VAH confirmada.
- **2026-11-18 Reversal Exhaustion**: Setup no estaba en candidatos del bias (bias NEUTRAL, candidatos: rangos).
- **2026-11-22 Momentum Continuation**: Operó fuera de horario NY (12:00 vs ventana 15:30-17:30).

## 3 Ajustes Concretos Próximas Sesiones
1. **SL siempre fuera de zona de valor**: Colocar SL debajo/encima de la absorción visible en Footprint/Bookmap (nivel de agresión opuesta absorbida), nunca en high/low de vela ni en POC/VAH. Revisar cada captura antes de enviar orden.
2. **No operar direccional contra bias sin absorción extrema**: Si bias BEARISH → solo SHORT. Para LONG en día BEARISH: requerir absorción extrema en VAH + CVD divergente bajista + Big Trades vendedores + retesteo. Si no se da todo → NO operar.
3. **Ventana estricta + max 2 trades/día**: Solo operar 15:30-17:30 NY (IB 9:30-10:30 para setup IB). Máximo 2 trades por sesión. Si 1 loss → pausa 30 min. Si 2 losses → fin de sesión. Registrar hora en journal.
```

### 6.4 Entregar al usuario
Mostrar el informe completo en chat (sin truncar) y confirmar: "Informe guardado en `06_AUDITORIAS/YYYY-MM-DD_Auditoria.md`".

---

## Invocación
El usuario escribe: `/analizar` — el agente ejecuta todo el workflow automáticamente sin pedir confirmación.