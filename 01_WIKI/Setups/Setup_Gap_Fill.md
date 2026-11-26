---
fecha: 2026-11-25
activo: NQ
tipo: setup
setup: "Gap Fill"
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["setup", "gap", "fill", "opening-play", "ny-session"]
---

# Setup Gap Fill (Relleno de Gap en Apertura)

> **Categoría**: Opening Play
> **Setup Base**: [[Template_Setup|Template Setup]]
> **Contexto**: **Gap en apertura NY** — Precio abre fuera del rango previo → Buscar relleno

---

## 1. Contexto Requerido (CZC - Pilar 1)

### Contexto de Mercado
- **Sesión**: NY Open (9:30 ET)
- **Gap**: Apertura por encima (Gap Up) o por debajo (Gap Down) del cierre previo / VAH/VAL
- **Tipo**: Gap común (no Gap and Go)

### Bias Macro
- **Bias Diario**: Contracorriente al gap (hacia relleno)
- **Confirmación**: Volumen bajo en gap, sin noticias fundamentales

---

## 2. Zona de Interés (CZC - Pilar 2)

### Niveles Clave
| Nivel | Acción |
|---|---|
| **Cierre Previo / VAH/VAL** | Target de relleno |
| **Gap Open** | Punto de partida |
| **POC / VWAP** | Confluencia en zona de relleno |

---

## 3. Confirmación (CZC - Pilar 3)

### Mecánica
![Gap Fill](/99_ASSETS/curso/img_p0099_0141.png)

### Lógica del Gap Fill
- **Gap Up**: Precio abre arriba → Instituciones venden en gap → Buscar **bajada a cierre previo/VAH**
- **Gap Down**: Precio abre abajo → Instituciones compran en gap → Buscar **subida a cierre previo/VAL**

### Señales de Gap Fill (vs Gap and Go)
| Señal | Gap Fill | Gap and Go |
|---|---|---|
| **Volumen en Gap** | Bajo / Normal | **Muy Alto** |
| **Delta** | Opuesto al gap (reversión) | Direccional (continuación) |
| **Noticias** | Sin catalizador fundamental | Catalizador fuerte (FOMC, earnings) |
| **Primeros 5 min** | Inmediata reversión | Continuación agresiva |

### Evidencia Requerida
| Herramienta | Señal |
|---|---|
| **Big Trades** | Opuestos al gap entrando en apertura |
| **CVD** | Inmediata divergencia contra gap |
| **Delta Perfil** | Agresión contra gap en primeros ticks |
| **Footprint** | Contrapartes atrapadas en gap open |

### Checklist
- [ ] Gap en apertura (fuera de rango previo / VAH/VAL)
- [ ] **Volumen bajo/normal** en gap (no extremo)
- [ ] **Sin noticias** fundamentales justificando gap
- [ ] **Reversión inmediata** en primeros 5 min
- [ ] **Agresión contra gap** visible (Big Trades, CVD, Footprint)
- [ ] Entrada en dirección de relleno (hacia cierre previo/VAH/VAL)

---

## 4. Ejecución

| Parámetro | Gap Up → Short (Relleno Bajista) | Gap Down → Long (Relleno Alcista) |
|---|---|---|
| **Entrada** | Primer pullback tras reversión inicial | Primer pullback tras reversión inicial |
| **Stop Loss** | Encima del high del gap | Debajo del low del gap |
| **Target 1 (R1)** | Cierre previo / VAH | Cierre previo / VAL |
| **Target 2 (R2)** | POC / VWAP | POC / VWAP |
| **R:R Mínimo** | 1:2 | 1:2 |

---

## 5. Invalidación
- Gap se mantiene y precio **continúa** en dirección del gap (Gap and Go)
- Volumen se dispara en dirección del gap
- CVD confirma dirección del gap

---

## Enlaces Relacionados
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco teórico
- [[01_WIKI/Setups/Setup_Gap_and_Go|Gap and Go]] — Setup opuesto
- [[01_WIKI/Order_Flow/Bias_Zonas/Operar_Rupturas|Operar Rupturas]] — Fakeout vs Aceptación
- [[Template_Setup|Template Setup]] — Plantilla común