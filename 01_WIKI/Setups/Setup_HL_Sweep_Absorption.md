---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "H/L Sweep + Absorption"
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "sweep", "liquidez", "ict", "failed-auction", "absorption"]
---

# Setup H/L Sweep + Absorption (Toma de Liquidez ICT + Failed Auction)

> **Categoría**: Reversión
> **Setup Base**: [[Template_Setup|Template Setup]]
> **Contexto**: Toma de liquidez (High/Low Sweep) + Absorción + Failed Auction

---

## 1. Contexto Requerido (CZC - Pilar 1)

### Contexto de Mercado
- **Estructura**: Precio en tendencia o rango con highs/lows claros
- **Liquidez**: Acumulada arriba de highs (buy stops) / abajo de lows (sell stops)
- **Fase**: Manipulación institucional para tomar liquidez antes de reversión

### Bias Macro
- **Bias Diario**: Contracorriente al sweep
- **Señal**: Sweep de high/low + **Failed Auction** + Absorción

---

## 2. Zona de Interés (CZC - Pilar 2)

### Niveles Clave
| Nivel | Acción |
|---|---|
| **High/Low Previo** | Zona de sweep (liquidez) |
| **Nivel de Absorción** | Donde precio rechaza tras sweep |
| **POC / VWAP** | Target de reversión |

---

## 3. Confirmación (CZC - Pilar 3)

### Mecánica Completa
![H/L Sweep + Absorption](/99_ASSETS/curso/img_p0095_0133.png)

> **Adrianus**: "Típica toma de liquidez de ICT, donde vemos una absorción, vemos como el precio hace un intento fallido de crear nuevos mínimos (lo que se llama **Fail Auction (FA)**)"

### Secuencia
1. **Sweep**: Precio rompe High/Low previo → Toma stops (liquidez)
2. **Failed Auction (FA)**: Precio **no acepta** nuevos extremos → Vuelve rápido
3. **Absorción**: Agresión opuesta aparece en zona de sweep **sin resultado**
4. **Entrada**: Retesteo a zona de absorción

### Evidencia Requerida
| Herramienta | Señal |
|---|---|
| **Big Trades** | Agresión opuesta entrando **en el sweep** (instituciones absorbiendo) |
| **CVD** | Divergencia extrema en sweep (CVD hace HH/LL, precio no) |
| **Delta Perfil** | Agresión concentrada en contra del sweep |
| **Footprint** | Contrapartes atrapadas en sweep (esfuerzo sin recompensa) |

### Checklist
- [ ] Sweep claro de High/Low previo (liquidez tomada)
- [ ] **Failed Auction**: Precio vuelve dentro del rango **rápido** (< 5 min)
- [ ] **Absorción** visible en zona de sweep (agresión opuesta sin movimiento)
- [ ] **Agresión direccional** entrando posterior a absorción
- [ ] **Retesteo** a zona de absorción → Entrada

---

## 4. Ejecución

| Parámetro | Long (Sweep Low) | Short (Sweep High) |
|---|---|---|
| **Entrada** | Retesteo zona sweep low con absorción | Retesteo zona sweep high con absorción |
| **Stop Loss** | Debajo del low del sweep | Encima del high del sweep |
| **Target 1 (R1)** | POC / VWAP / Centro rango | POC / VWAP / Centro rango |
| **Target 2 (R2)** | High previo / VAH | Low previo / VAL |
| **R:R Mínimo** | 1:2 | 1:2 |

---

## 5. Invalidación
- Precio rompe sweep y **acepta** fuera con volumen/tiempo
- CVD confirma dirección del sweep (no diverge)
- No hay absorción en zona de sweep

---

## Enlaces Relacionados
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Order_Flow/Bias_Zonas/Operar_Rupturas|Operar Rupturas]] — Fakeout vs Aceptación
- [[01_WIKI/Setups/Setup_Failed_Auction|Setup Failed Auction]] — Concepto base
- [[Template_Setup|Template Setup]] — Plantilla común