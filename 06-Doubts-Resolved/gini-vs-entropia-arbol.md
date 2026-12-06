---
tags: [phase-1, course, hubia-ml-2026, decision-trees]
date_resolved: 2026-12-05
sources: [https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html, https://scikit-learn.org/stable/modules/tree.html#classification-criteria]
---

# ¿El árbol de sklearn se arma con entropía o con Gini?

Origen: Tarea 2 (breast cancer) — `plot_tree` muestra `gini`, pero en clase 02 se vio entropía.

## Respuesta
- `DecisionTreeClassifier(criterion=...)`: default **`"gini"`**; opciones `"entropy"` y `"log_loss"` (equivalentes).
- Ambas miden impureza (mezcla de clases) de un nodo; el árbol elige el corte que más la reduce.
- Gini: $G = 1 - \sum_k p_k^2$ — probabilidad de etiquetar mal un elemento al azar si se etiqueta según las proporciones del nodo.
- Entropía: $H = -\sum_k p_k \log_2 p_k$.

| Grupo (2 clases) | Gini | Entropía |
|---|---|---|
| puro (1, 0) | 0 | 0 |
| (0.75, 0.25) | 0.375 | 0.811 |
| 50/50 | **0.5** (máx) | **1** (máx) |

- En la práctica casi siempre eligen cortes muy parecidos; Gini no usa log → algo más rápido.

Ref: `02-Topics/Decision-Trees-Ensembles.md — Árbol de decisión`
