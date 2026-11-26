---
fecha: 2026-11-25
activo: NQ
tipo: concepto
setup: ""
bias_dia: NEUTRAL
resultado_r: "N/A"
autor: "Mentor"
tags: ["bookmap", "heatmap", "herramientas", "order-flow", "visualizacion"]
---

# Bookmap — Visualización de Volumen Ejecutado en Tiempo Real

## Qué Es
**Bookmap** es una de las **principales herramientas de Order Flow**. Muestra el **volumen ejecutado en tiempo real** como un **heatmap** (mapa de calor).

> **Acceso**: DOM, CVD, Big Trades, Time & Sales integrados.

---

## Qué Permite Conseguir
- ✅ Detectar **soportes y resistencias reales** (no clásicos S/R)
- ✅ Detectar **absorción y agotamiento** visualmente
- ✅ Identificar **manipulación (spoofing)** en el libro de órdenes

---

## Configuración Recomendada (Adrianus)

### 1. Heatmap (Contraste)
![Heatmap Config](/99_ASSETS/curso/img_p0019_0024.png)
- **Sol (contraste)**: A la **izquierda (máximo)** → Solo ver **grandes órdenes** (liquidez real)

### 2. Big Trades (Burbujas)
![Big Trades Config](/99_ASSETS/curso/img_p0019_0025.png)
- **Agrupación**: Personal (Adrianus en **45**)
  - Derecha = más agrupación = burbujas más grandes
  - Izquierda = menos agrupación = burbujas más pequeñas

### 3. Colores (Arcoíris)
![Colores Config](/99_ASSETS/curso/img_p0020_0026.png)
- **Órdenes pasivas**: Clásico (Rojo = grandes, Azul = pequeñas)
- **Línea azul horizontal**: Máximo a la derecha

### 4. Settings Generales
![Settings Config](/99_ASSETS/curso/img_p0020_0027.png)
- **Quitar**: Working orders, Display order from all accounts

### 5. Visualización
![Visual Config](/99_ASSETS/curso/img_p0021_0028.png)
- **Quitar**: Horizontal gridlines, Show Mean Max for BB/Last Price, Static timeline

### 6. Panel Izquierdo
![Panel Izquierdo](/99_ASSETS/curso/img_p0022_0029.png)
- **Quitar**: Todo lo no esencial

### 7. Vista Final Limpia
![Vista Limpia](/99_ASSETS/curso/img_p0023_0031.png)

### 8. Volumen Dots (Transparencia)
![Volumen Dots](/99_ASSETS/curso/img_p0024_0032.png)
- **Transparencia**: Mínimo (burbujas sólidas) — Altamente recomendado

### 9. Buy/Sell Orders & Best Bid/Ask
![Buy Sell Config](/99_ASSETS/curso/img_p0025_0033.png)
- **Desactivar**: Buy/Sell orders, Best Bid/Ask
- **Activar**: Last Price

### 10. Resultado Esperado
![Resultado Final](/99_ASSETS/curso/img_p0025_0034.png)

### 11. Add-ons Necesarios
![Manage Addons](/99_ASSETS/curso/img_p0026_0035.png)
- **Activar**: AVWAP, DOM Pro, Tradema Lite

### 12. DOM Pro Config
![DOM Pro](/99_ASSETS/curso/img_p0027_0037.png)
- Click → Allow → Enable DOM Pro
- Colocar DOM a la derecha (ventana minimizable)

### 13. CVD Config
![CVD Config](/99_ASSETS/curso/img_p0028_0038.png)
![CVD Config 2](/99_ASSETS/curso/img_p0028_0039.png)
- Si no aparece → Click flecha minimizada

### 14. Current Order Book + Session Volume Profile
![Order Book Config](/99_ASSETS/curso/img_p0029_0040.png)
- **Quitar**: Session Volume Profile (click derecho → Hide column)

### 15. DOM Visible Columns
![DOM Columns](/99_ASSETS/curso/img_p0031_0042.png)
- Configurar columnas visibles según preferencia

---

## Cómo Utilizarlo (Ejemplos Adrianus)

### 1. Soportes/Resistencias Reales
![Soportes Resistencias](/99_ASSETS/curso/img_p0033_0044.png)
- Orden de venta grande (80 contratos) en Ask → **Resistencia real**
- No imaginada — **sabemos que está ahí**

### 2. Absorción en Tiempo Real
![Absorción Bookmap](/99_ASSETS/curso/img_p0034_0046.png)
- Compras agresivas entrando → **No bajan precio** (absorción vendedora)
- SL encima de máximos, TP en liquidez real

### 3. Divergencia CVD + Precio
![Divergencia CVD](/99_ASSETS/curso/img_p0035_0047.png)
- CVD sube (agresión compradora) pero **precio baja**
- Vendedores pasivos absorbiendo → **Posible expansión bajista**

### 4. CVD Subiendo, Precio Lateralizando
![CVD Lateral](/99_ASSETS/curso/img_p0035_0048.png)
- Precio lateral, CVD sube → Agresión vendedora entrará → **Venta**

### 5. VWAP + Absorción
![VWAP Absorción](/99_ASSETS/curso/img_p0036_0049.png)
- Precio recupera VWAP atrapando vendedores
- Retestea 4x VWAP → Agresión vendedora sin efecto, CVD bajando
- **Buscar absorción → Entrar en compras**

### 6. CVD como Herramienta de Absorción
![CVD Absorción](/99_ASSETS/curso/img_p0037_0050.png)
- CVD sube, precio consolida/baja → **Divergencia**
- Grandes vendedores pasivos absorbiendo → Al debilitarse compradores → **Precio se desploma**

---

## Backtesting (Replay Mode)
![Replay Mode](/99_ASSETS/curso/img_p0038_0052.png)
- **Modo Replay** (no simulación ni trading)
- Permite practicar con datos históricos reales

---

## Configuración DOM Pro (Adrianus)
![DOM Adrianus](/99_ASSETS/curso/img_p0033_0044.png)
- Ventana derecha, minimizable
- Ver órdenes consumiéndose en tiempo real

---

## Enlaces Relacionados
- [[01_WIKI/Order_Flow/Herramientas/Footprint_Charts|Footprint Charts]] — Complementario
- [[01_WIKI/Order_Flow/Perfiles_Metricas/CVD|CVD]] — Divergencias y absorciones
- [[01_WIKI/Order_Flow/Perfiles_Metricas/Big_Trades|Big Trades]] — Órdenes grandes
- [[01_WIKI/Order_Flow/Perfiles_Metricas/VWAP|VWAP]] — Referencia institucional