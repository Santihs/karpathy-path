---
tags: [hubia-ml-2026, kmeans, elbow]
date_resolved: 2026-12-01
sources: [https://www.scikit-yb.org/en/latest/api/cluster/elbow.html, https://www.scikit-yb.org/en/latest/changelog.html]
---

# Que significa el grafico de KElbowVisualizer (distortion score, elbow at k=3, fit time)

## The short answer

- **Eje Y izquierdo (linea azul, "distortion score")**: media de la suma de distancias al cuadrado entre cada punto y su centroide mas cercano. Es lo que KMeans intenta minimizar al ajustarse. Menor = clusters mas compactos.
- **Linea vertical "elbow at k=3, score=596.505"**: Yellowbrick marca el K donde la curva deja de bajar rapido (el codo) y reporta el score en ese K.
- **Linea verde punteada (eje Y derecho, "fit time")**: segundos que tardo ajustar KMeans para cada K. NO sirve para elegir K; se oculta con `timings=False`.

## The detailed explanation

- Con K=2 el score es ~7000; en K=3 cae a ~600; de K=4 a K=9 baja muy poco. Ganancia grande hasta K=3, despues rendimientos decrecientes -> K=3 es el compromiso entre ajuste y numero de clusters.
- El distortion siempre baja al subir K (con K=N seria 0), por eso se busca el codo y no el minimo.
- `locate_elbow=True` (default) activa la deteccion automatica y la anotacion.
- `metric` default = `distortion`; tambien acepta `silhouette` y `calinski_harabasz`.
- No verificado en las fuentes consultadas: el algoritmo exacto de deteccion del codo.

## Sources

- [Elbow Method — Yellowbrick docs](https://www.scikit-yb.org/en/latest/api/cluster/elbow.html)
- [Changelog — Yellowbrick docs](https://www.scikit-yb.org/en/latest/changelog.html)

Ref: `02-Topics/Clustering-KMeans.md — Elegir K`
