---
tags: [phase-1, classification-metrics, hubia]
status: learning
first_learned: 2026-11-24
last_reviewed: 2026-12-05
confidence: 3/5
---

# Evaluación de clasificadores: split y métricas

Contexto: HubIA ML 2026 · clases 02–03 (`05-Projects/hubia-ml-2026/clases/`), Tarea 1 y 2.

## Train/test split
- Entrenar con train, medir con test: el test simula datos nunca vistos. Medir en train sobreestima (árbol en train = 1.0 en clase 03).
- `random_state` → reproducible; `stratify=y` → misma proporción de clases en ambos lados.
- Escalado (StandardScaler) **después** del split: fit solo con train, transform en ambos; si no, data leakage. Usar `Pipeline`.

## Matriz de confusión
- sklearn: **filas = real, columnas = predicha**. La slide de clase 03 la tiene traspuesta: revisar ejes siempre.
- Diagonal = aciertos; fuera = qué clase se confunde con cuál. Accuracy no dice *dónde* falla, la matriz sí.

## Accuracy, precision, recall, F1 (binario)
- Accuracy = (TP+TN)/total.
- Precision = TP/(TP+FP): de lo que predije positivo, cuánto lo era.
- Recall = TP/(TP+FN): de lo realmente positivo, cuánto encontré.
- F1 = media armónica de precision y recall.
- Cuál importa depende del costo del error: en diagnóstico médico un FN (enfermo no detectado) suele ser peor → recall.
- Multiclase con `average='micro'` → precision = recall = F1 = accuracy.

## Métricas de regresión (referencia)
- MSE penaliza más los errores grandes (cuadrado) → más sensible a outliers que MAE.

## Doubts Resolved
- [[06-Doubts-Resolved/train-test-split]]
- [[06-Doubts-Resolved/metricas-clasificacion-y-matriz-de-confusion]]
- [[06-Doubts-Resolved/escalado-antes-o-despues-split]]

## Ver también
- [[Logistic-Regression]] · [[Decision-Trees-Ensembles]]
