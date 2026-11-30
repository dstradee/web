---
fecha: 2026-11-30
hora: "16:30"
sesion: NY
tipo: Real
activo: MES
contratos: 2
puntos_sl: 9.50
riesgo_usd: 95.00
resultado_r_num: -1.00
pnl_usd: -95.00
setup: "Reclaim de VWAP diario + Absorción vendedora en Footprint + Big Trade comprador reactivo (424 contratos)"
bias_dia: NEUTRAL
resultado: "-1.00R"
tags: ["reclaim", "VWAP", "absorcion", "big_trade", "MES", "long", "monthly_close"]
---

# Real: Reclaim VWAP + Absorción + Big Trade → Long MES -1.00R

> **Long MES en Reclaim de VWAP diario con absorción vendedora en Footprint y Big Trade comprador 424 cts. SL bajo VWAP diario. Sin continuidad por cierre mensual. -1.00R**

## Contexto y Zona
- **Cierre mensual (Monthly Close)**: consolidación pesada tras expansión inicial
- El precio recuperó VWAP diario, cayó por debajo y lo recuperó nuevamente → intención de respetarlo como soporte dinámico
- **Nivel**: VWAP diario como zona clave

## Confirmación y Ejecución
1. En la recuperación del VWAP apareció **Big Trade comprador reactivo 424 contratos**
2. **Footprint**: absorción vendedora muy clara
3. **Entrada**: Long 2 contratos MES @ 7353.75 (zona del Big Trade)
4. **SL**: 7344.25 (9.50 pts / 38 ticks) bajo VWAP diario
5. **TP**: ONH 7373.75 (20.00 pts / 80 ticks / 2.11R)

## Resultado
| Métrica | Valor |
|---------|-------|
| **Dirección** | Long |
| **Contratos** | 2 MES |
| **Entrada** | 7353.75 |
| **SL** | 7344.25 (-9.50 pts) |
| **TP objetivo** | 7373.75 (+20.00 pts) |
| **Resultado** | **-1.00R** |
| **PnL** | **-$95.00** (2 × 38 ticks × $1.25) |

## Análisis
- **Lectura correcta**: Reclaim VWAP + absorción vendedora + Big Trade comprador
- **Error de mercado**: Cierre mensual atrapó precio en rango extremo sin continuidad
- **Gestión**: SL respetado, no hubo gestión adicional (stoppeado completo)

## Capturas
![Contexto y Niveles](/99_ASSETS/real/20261130_182506_c6f78870.webp)
![Footprint y Absorción](/99_ASSETS/real/20261130_182514_57cadee3.webp)
![Ejecución](/99_ASSETS/real/20261130_182523_bf38c94a.webp)

## Observaciones
- Día de cierre mensual (Monthly Close) = rangos extremos, poca continuidad direccional
- La absorción en VWAP era sólida pero el contexto macro (cierre mes) limitó el movimiento
- En futuro: evitar setups direccionales agresivos en días de cierre mensual salvo confirmación muy fuerte

## Análisis Adicional (Post-Sesión)
- **Contexto AMT**: Hoy era día de **acumulación y consolidación —último día del mes—**, tal como apunta Fabio Valentini. En un contexto de **balance en precio justo** según Auction Market Theory (AMT), la entrada en sí no ha sido mala: el setup tenía fundamento, con **retesteo de un big trade**, **absorción de vendedores** y **divergencia con el CVD**, aunque ubicada en la **mitad del rango** y algo más cerca del **VAH que del VAL**.
- **Error estratégico**: En días de **absorción y consolidación** no conviene buscar entradas tan agresivas o de expansión, sino operar con la **lógica propia de la consolidación** (rotar en los extremos, vendiendo en VAH y comprando en VAL).
- **Sesgo macro**: Aunque pensaba que podía arrancar el rally de diciembre y los datos negativos del crudo apuntaban a positividad en índices, debí tener **más discreción** y no dejarme frenar por el miedo al no buscar reentradas o compras en el **VAL donde hubo varias absorciones claras**.
- **Gestión de riesgo**: Hoy no fui full port —arriesgué **$90 frente a los $155 habituales**—, por lo que tenía margen para otro trade en VAL, pero el **miedo y una salida anticipada cerca de 7335** me hicieron desaprovecharlo.