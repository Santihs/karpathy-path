---
tags: [phase-1, course, hubia-ml-2026, decision-trees, logistic-regression]
date_resolved: 2026-12-06
sources: [https://scikit-learn.org/stable/modules/tree.html, https://scikit-learn.org/stable/modules/ensemble.html, https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression]
---

# Si LogReg ganó en todo (breast cancer), ¿en qué rinden mejor los árboles?

Origen: Tarea 2. LogReg 1 FN vs 6 FN de árbol/RF/GB.

## Por qué ganó LogReg acá
- Datos ≈ linealmente separables (histograma de P(maligno) casi sin nada en el medio).
- Pocas filas (569) y features numéricas continuas y correlacionadas → un modelo simple con la forma correcta generaliza mejor.
- Árboles aproximan una frontera diagonal con escalones paralelos a los ejes.

## Cuándo ganan los árboles / ensembles
| Situación | Por qué |
|---|---|
| Relaciones **no lineales** (ej. riesgo alto si edad < 20 **o** > 70) | LogReg solo traza un plano; árbol corta en dos lugares |
| **Interacciones** (XOR: clase depende de la combinación de 2 features) | LogReg no puede sin features creadas a mano |
| Features **categóricas** o mezcladas, escalas raras | Sin scaler, sin one-hot obligatorio (según implementación) |
| **Outliers** en features | Cortes por umbral → solo importa el orden |
| **Valores faltantes** | `HistGradientBoostingClassifier` los maneja nativo |
| Datasets tabulares **grandes** y complejos | GB suele ser el estado del arte en tabular |
| Interpretabilidad por reglas | Un árbol chico se lee como if/else |

## Lección
Sin baseline no se sabe si la complejidad sirve. Elegir modelo según la **forma** de los datos, no por complejidad.

Ref: `02-Topics/Decision-Trees-Ensembles.md — Árbol de decisión`
