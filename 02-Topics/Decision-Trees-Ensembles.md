---
tags: [phase-1, decision-trees, ensembles, hubia]
status: learning
first_learned: 2026-11-24
last_reviewed: 2026-12-05
confidence: 2/5
---

# Árboles de decisión y métodos ensemble

Contexto: HubIA ML 2026 · clases 02–03. Notebook: `05-Projects/hubia-ml-2026/code/HUBIA_103_Ensemble_methods.ipynb`.

## Árbol de decisión
- Nodos internos = preguntas sobre una feature; hojas = predicción. Varios árboles distintos pueden ajustar los mismos datos.
- Entrenamiento: elige el corte que deja grupos más puros (menor entropía / mayor information gain).
- Entropía H = -Σ p log2 p: 0 = grupo puro, 1 = 50/50 en 2 clases. No es probabilidad; mide incertidumbre.
- Entropía de un corte = promedio ponderado por tamaño de cada grupo (ej. `exp<=1` → 0.689, `exp<=2` → 0).
- sklearn usa **Gini** por defecto (`criterion="gini"`), G = 1 - Σ p²; `"entropy"` disponible. Misma idea, cortes casi iguales.
- Sin límite de profundidad memoriza el train (overfitting) → `max_depth`.

## Random Forest (bagging)
- Muchos árboles **en paralelo**, cada uno sobre una muestra bootstrap (con reemplazo); voto simple.
- Reduce **varianza**. Hiperparámetro clave: `n_estimators`.

## Boosting (AdaBoost, Gradient Boosting)
- Modelos débiles **en secuencia**; cada uno corrige errores del anterior.
- AdaBoost: sube el peso de ejemplos mal clasificados; voto ponderado por alfa = 1/2 ln((1-e)/e).
- Reduce **sesgo**.
- Gradient Boosting: árboles chicos (depth 3) ajustados al residuo/gradiente de la log-loss, sumados con `learning_rate` → gradient descent en espacio de funciones.

## GridSearchCV
- Prueba cada combinación de hiperparámetros (ej. 3 n_estimators × 3 max_depth = 9) con CV (cv=5 → 45 fits) y reentrena el mejor (`refit=True`).

## Doubts Resolved
- [[06-Doubts-Resolved/adaboost-vs-random-forest]]
- [[06-Doubts-Resolved/gini-vs-entropia-arbol]]
- [[06-Doubts-Resolved/gradient-boosting-como-funciona]]
- [[06-Doubts-Resolved/arboles-vs-logreg-cuando-gana-cada-uno]]

## Ver también
- [[ML-Classification-Metrics]] · [[KNN]]
