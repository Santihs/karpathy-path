---
tags: [phase-1, course, hubia-ml-2026, evaluacion]
date: 2026-11-24
origen: 05-Projects/hubia-ml-2026/clases/02-2026-11-24.md
---

# ¿Por qué dividir los datos en entrenamiento y prueba?

## Duda
¿Por qué hacemos la subdivisión train/test? ¿Por qué es importante?

## Respuesta verificada
El objetivo de un modelo es **generalizar**: rendir bien en datos que no vio. Si se evalúa con los mismos datos con que se entrenó, un modelo que memorizó (overfitting) saca nota perfecta y no se nota. Por eso se aparta una parte (test) que el modelo nunca ve al entrenar, y esa nota estima el rendimiento real.

- Práctica estándar: apartar parte de los datos como `X_test, y_test` para evitar el overfitting. Una brecha grande entre score de train y de test señala overfitting.
- **No afinar hiperparámetros contra test**: si se ajusta hasta que el score de test se vea bien, se hace overfitting al test. Solución: tercer conjunto (validación) o cross-validation.
- **Data leakage**: ajustar el preprocesamiento (escalado, etc.) con todo el dataset antes de dividir filtra información de test a train. Usar `Pipeline`.
- **Costo**: dividir reduce los datos de entrenamiento; con datasets chicos la estimación es ruidosa. Cross-validation da una estimación más fiable que un solo split.
- **Series de tiempo**: no mezclar al azar (KFold/ShuffleSplit asumen muestras i.i.d.); respetar el orden temporal.

## Conexión
- KNN (clase 02): con K=1, el error de train es 0 por construcción (cada punto es su propio vecino); solo el test revela el overfitting. Elegir K es afinar un hiperparámetro, así que requiere validación.

## Fuentes
- [scikit-learn — Cross-validation: evaluating estimator performance](https://scikit-learn.org/stable/modules/cross_validation.html)
- [scikit-learn — Getting Started](https://scikit-learn.org/stable/getting_started.html)

Ref: `02-Topics/ML-Classification-Metrics.md — Train/test split`
