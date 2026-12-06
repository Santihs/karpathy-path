---
tags: [phase-1, course, hubia-ml-2026, ensembles, boosting]
date_resolved: 2026-12-06
sources: [https://scikit-learn.org/stable/modules/ensemble.html#gradient-boosted-trees, https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.GradientBoostingClassifier.html]
---

# Gradient Boosting: ¿es un árbol igual? ¿qué hace?

Origen: Tarea 2 (breast cancer).

## Respuesta
- Está hecho de árboles, pero **chicos** (`max_depth=3` default) y **en secuencia**.
- Arranca con un valor base; cada árbol nuevo se ajusta al **error que quedó** (técnicamente: el gradiente negativo de la log-loss) y se suma con un factor `learning_rate` (0.1 default).
- Predicción = base + Σ learning_rate · árbol_m(x), en escala log-odds → sigmoide → probabilidad.
- Es **gradient descent en espacio de funciones**: en vez de mover pesos, agrega un árbol por paso.

| | Random Forest | Gradient Boosting |
|---|---|---|
| Árboles | profundos, paralelos, independientes | chicos, en fila, dependientes |
| Cada árbol aprende | la clase (bootstrap) | el residuo/gradiente |
| Combina | promedio | suma |
| Reduce | varianza | sesgo |

## Resultado en tarea 2
GB (default, random_state=42): acc 0.9474, recall maligno 0.9062 (6 FN, 3 FP) — mejor que árbol y RF en FP, igual en FN; LogReg sigue mejor (1 FN).

Ref: `02-Topics/Decision-Trees-Ensembles.md — Boosting (AdaBoost, Gradient Boosting)`
