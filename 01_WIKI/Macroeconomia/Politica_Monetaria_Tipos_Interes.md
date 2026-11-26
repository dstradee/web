---
tipo: wiki_macro
categoria: macroeconomia
impacto: alto
activos_afectados: [NQ, ES, DXY, US02Y, US10Y]
fuente: mentor
fecha: 2026-11-25
---

# ⚙️ Políticas Monetarias: Tipos de Interés, QE y QT

Las políticas monetarias son los mecanismos que utilizan los bancos centrales para regular la liquidez, el crédito y la oferta monetaria.

---

## 1. Políticas Convencionales: Tipos de Interés
El tipo de interés es el precio por utilizar dinero durante un periodo:
- **Subida de tipos**: Encarece el crédito, reduce la masa monetaria, frena el consumo y baja la inflación. Fortalece la divisa ([[DXY_Indice_Dolar]]).
- **Bajada de tipos**: Abarata el dinero, estimula la inversión y el consumo. Debilita la divisa.

### Tipos Nominales vs. Tipos Reales
- **Tipo Real = Tipo Nominal - Tasa de Inflación**.
  - Si el tipo real es **positivo**, la política monetaria es genuinamente restrictiva y frena la economía.
  - Para controlar la inflación, la FED necesita tasas reales positivas.

---

## 2. Políticas No Convencionales: Inyecciones y Drenaje de Balance
Se activan cuando las variaciones de tipos no son suficientes o surgen crisis sistémicas:

### A. QE (Quantitative Easing / Flexibilización Cuantitativa)
- **Mecanismo**: El banco central compra masivamente bonos del tesoro y deuda en el mercado, inyectando dinero de nueva creación a la economía.
- **Objetivo**: Evitar recesiones severas y estimular el crédito.
- **Efecto de Mercado**:
  - Altamente inflacionario a largo plazo.
  - Provoca devaluación de la divisa ([[DXY_Indice_Dolar]]).
  - Fuerte impulso alcista a la renta variable ([[Correlacion_Renta_Variable_NQ_ES|NQ / ES]]) y a las materias primas ([[Petroleo_Crudo_WTI_OPEC]]).

### B. QT (Quantitative Tightening / Restricción Cuantitativa)
- **Mecanismo**: El banco central retira liquidez del sistema vendiendo su cartera de bonos o dejando que venzan sin reinvertir el capital.
- **Objetivo**: Drenar el exceso de masa monetaria y combatir la inflación.
- **Efecto de Mercado**:
  - Reduce la liquidez interbancaria.
  - Fortalece al Dólar ([[DXY_Indice_Dolar]]).
  - Si se aplica de forma excesivamente agresiva, provoca accidentes financieros o quiebras bancarias por falta de liquidez (ej. crisis bancaria regional de EE.UU. en marzo de 2023).

---

## 3. Impacto Resumido en el Trading de NQ y ES
```mermaid
flowchart TD
    QE["Flexibilización (QE / Bajada Tipos)"] --> Liquidez["Inyección de Liquidez"]
    Liquidez --> DXYDown["Dólar Débil"]
    Liquidez --> NQUp["Rally Alcista en NQ / ES (Risk ON)"]

    QT["Endurecimiento (QT / Subida Tipos)"] --> Drenaje["Drenaje de Liquidez"]
    Drenaje --> DXYUp["Dólar Fuerte"]
    Drenaje --> NQDown["Presión Bajista en NQ / ES (Risk OFF)"]
```

---

## Enlaces Relacionados
- [[Banco_Central_FED]]
- [[Expectativas_CME_FedWatch_DotPlot]]
- [[Renta_Fija_Bonos_Rendimientos]]
- [[Dinamicas_Risk_On_Risk_Off]]
- [[00_Indice_Macro]]
