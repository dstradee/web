---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["icebergs", "ordenes-ocultas", "institucional", "absorcion", "order-flow"]
---

# Icebergs — Órdenes Ocultas Institucionales

## Definición
Un **iceberg** es una práctica usada por **instituciones** (requiere decenas/millones de capital) para **ocultar sus órdenes** mostrando únicamente una parte (la "punta del iceberg").

![Iceberg Visual](/99_ASSETS/curso/img_p0016_0020.png)

---

## Cómo Funciona
1. Institución quiere comprar/venir **gran volumen** (ej: 10,000 contratos)
2. Si muestra orden completa → Asusta al precio → Precio no llega a su nivel
3. Usa **algoritmo iceberg**: Muestra solo **100 contratos** en el libro
4. Cuando se consumen esos 100 → **Recarga automáticamente** otros 100 en **mismo tick**
5. En el DOM se ve **siempre la misma cantidad** (ej: 100) en el mismo precio

![Iceberg Recarga](/99_ASSETS/curso/img_p0017_0021.png)

---

## Detección con Order Flow

### Señales en el DOM/Bookmap
- **Mismo precio, misma cantidad** persistiendo en el tiempo
- **Agresión opuesta** constante contra ese nivel pero **no se mueve**
- **Recarga inmediata** tras cada consumo

![Detección Iceberg](/99_ASSETS/curso/img_p0017_0022.png)

### En Footprint/Delta
- **Absorción constante**: Agresión opuesta sin movimiento de precio
- **Delta divergente**: Precio no avanza pese a agresión

---

## Qué Hace el Precio
Cuando la agresión opuesta **para** o empieza **agresión a favor** (porque traders detectan el iceberg):
1. Vendedores/compradores se ven obligados a **cerrar posiciones**
2. Cierre = órdenes opuestas (ventas → compras, compras → ventas)
3. **+ Agresión a favor** = **Movimiento explosivo** en dirección del iceberg

![Resultado Iceberg](/99_ASSETS/curso/img_p0018_0023.png)

---

## Iceberg vs Spoofing
| Aspecto | Iceberg | Spoofing |
|---|---|---|
| **Legalidad** | Legal (institucional) | **Ilegal** |
| **Intención** | Ejecutar gran orden sin mover precio | Crear falsa expectativa, **no ejecutar** |
| **Visibilidad** | Punta visible, cuerpo oculto | Orden completa visible, se retira |
| **Detección** | Recarga constante en mismo tick | Aparece/desaparece sin ejecuciones |

---

## Uso Operativo
> **Regla**: Si detectas iceberg recargando → **Espera agresión a favor** → Entra con SL ajustado

- **No entrar** solo por ver el iceberg (puede ser trampa)
- **Confirmar** con agresión direccional + absorción
- **Zona de interés**: El nivel del iceberg = soporte/resistencia real

---

## Enlaces Relacionados
- [[Spoofing]] — Manipulación ilegal
- [[01_WIKI/Order_Flow/Fundamentos/Absorcion_Agotamiento|Absorción y Agotamiento]] — Mecánica base
- [[01_WIKI/Order_Flow/Herramientas/Bookmap|Bookmap]] — Visualización de recargas
- [[01_WIKI/Setups/Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Confirmación en CZC