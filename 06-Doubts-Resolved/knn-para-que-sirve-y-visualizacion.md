---
tags: [phase-1, course, hubia-ml-2026, knn, visualizacion]
date: 2026-11-24
origen: 05-Projects/hubia-ml-2026/clases/02-2026-11-24.md
---

# KNN: ¿para qué sirve y cómo visualizar cómo clasifica?

## Duda
¿Para qué sirve este algoritmo (KNN)? ¿Cómo visualizamos cómo ha clasificado?

## Para qué sirve
KNN clasifica un punto nuevo mirando a sus K vecinos más cercanos del set de entrenamiento y votando por mayoría. No aprende parámetros: `fit` solo guarda los datos y toda la cuenta ocurre en `predict`. Sirve como baseline simple para clasificación (y también regresión, promediando los vecinos), y de base para sistemas de similitud/recomendación ("encuentra los más parecidos").

Limitaciones (conocimiento general, no verificado en esta búsqueda): predecir es lento con muchos datos, sufre con muchas features (maldición de la dimensionalidad) y es sensible a la escala de las features, porque usa distancias.

## Cómo visualizar la clasificación
Con **2 features**, se grafica la *frontera de decisión*: el plano se colorea según la clase que el modelo predeciría en cada punto, y encima se dibujan los puntos reales.

El ejemplo oficial de scikit-learn entrena `KNeighborsClassifier` sobre dos features de iris, dibuja las regiones con `DecisionBoundaryDisplay.from_estimator(..., response_method="predict")` y superpone los puntos como scatter. Compara además `weights="uniform"` contra `weights="distance"` (cada vecino pesa inversamente a su distancia).

```python
from sklearn.neighbors import KNeighborsClassifier
from sklearn.inspection import DecisionBoundaryDisplay
import matplotlib.pyplot as plt

X2 = X_train[:, :2]                       # solo 2 features para poder graficar
knn2 = KNeighborsClassifier(n_neighbors=5).fit(X2, y_train)
disp = DecisionBoundaryDisplay.from_estimator(knn2, X2, response_method="predict", alpha=0.4)
disp.ax_.scatter(X2[:, 0], X2[:, 1], c=y_train, edgecolor="k")
plt.show()
```

Con más de 2 features no hay plano que colorear: se usa `confusion_matrix(y_test, y_pred)` para ver qué clases se confunden.

## Fuentes
- [scikit-learn — Nearest Neighbors Classification (ejemplo)](https://scikit-learn.org/stable/auto_examples/neighbors/plot_classification.html)
- [scikit-learn — mismo ejemplo, versión dev](https://scikit-learn.org/dev/auto_examples/neighbors/plot_classification.html)

Ref: `02-Topics/KNN.md — Idea`
