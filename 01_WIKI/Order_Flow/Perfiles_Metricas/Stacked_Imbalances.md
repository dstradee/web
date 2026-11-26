---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["stacked-imbalances", "footprint", "delta", "liquidez", "order-flow"]
---

# Stacked Imbalances (Desequilibrios Apilados)

## Definición
Un **stacked imbalance** es una parte stackeando (apilando) agresión a través de **múltiples niveles de precio** en una **única vela** con prácticamente nada de lucha de la otra parte.

> **Clave**: Te enseña **quién está siendo agresivo**, pero **agresión ≠ ganar**.

---

## Cómo Leerlo

### Leer en la Diagonal
En gráfico **Bid x Ask** (Bid izquierda, Ask derecha):

![Bid x Ask Diagonal](/99_ASSETS/curso/img_p0113_0147.png)

- **Imbalance** = Un lado es **4x mayor** que el lado diagonal opuesto
- Ejemplo: Bid 140 vs Ask diagonal 20 → 140/20 = 7x > 4x ✓

### Stacked Imbalance
![Stacked Imbalance Visual](/99_ASSETS/curso/img_p0114_0148.png)

Cuando el imbalance **se repite consecutivamente** en diferentes niveles de precio **en esa misma vela**:
- Mínimo **3 o más ticks consecutivos** con imbalance
- Se apilan (stackean) = **Stacked Imbalance**

---

## Qué Te Dice
1. **Quién está siendo agresivo** (compradores o vendedores)
2. **Nivel para vigilar**: Cuando el precio vuelva a esa zona, puede actuar como **soporte o resistencia**
3. **Fuerza institucional**: Grandes participantes defendiendo/atacando un nivel

---

## GAP QUALITY (Calidad del Hueco)
> **Fórmula**: **Poco volumen (LVN) + Stacked Imbalances en vela de impulso = Verdadero FVG ineficiente**

- **LVN** = Low Volume Node (poco volumen = zona no negociada = ineficiencia)
- **Stacked Imbalance** = Agresión clara de un lado
- **Combinación** = Alta probabilidad de que el precio rellene esa zona (FVG real)

---

## Reglas de Uso

### ⚠️ Advertencias Críticas
1. **Agresión ≠ Ganar**: Un stacked imbalance puede mostrarse a mitad de vela y **desaparecer** si el precio vuelve antes del cierre (ambos lados transaccionan, imbalance se rellena)
2. **No tradear solo por stacked imbalance**: Todo debe alinearse primero (contexto + zona + confirmación = [[Los_Tres_Pilares_CZC|CZC]])

### ✅ Cómo Usarlo
1. Identificar stacked imbalance en vela de impulso
2. Verificar que está en **LVN** (poco volumen = zona ineficiente)
3. Confirmar con **contexto** (bias, perfil, estructura)
4. Marcar zona como **soporte/resistencia futura**
5. Esperar **retest con absorción/agresión** para entrada

---

## Ejemplo Práctico
![Stacked Imbalance en acción](/99_ASSETS/curso/img_p0114_0148.png)

> **Nota**: Mínimo 3 ticks consecutivos con imbalance 4x en diagonal. Si hay volumen bajo (LVN) = alta calidad (FVG real).

---

## Enlaces Relacionados
- [[01_WIKI/Order_Flow/Herramientas/Footprint_Charts|Footprint Charts]] — Herramienta base
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Imbalances|Imbalances]] — Concepto base
- [[Los_Tres_Pilares_CZC|Los Tres Pilares CZC]] — Marco de validación
- [[01_WIKI/Setups/Setup_Failed_Auction|Failed Auction]] — Setup relacionado