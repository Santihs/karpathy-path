---
tags: [phase-1, clustering, kmeans, hubia]
status: learning
first_learned: 2026-12-01
last_reviewed: 2026-12-05
confidence: 2/5
---

# Clustering: K-Means, elección de K, DBSCAN

Contexto: HubIA ML 2026 · clase 04. Notebook: `05-Projects/hubia-ml-2026/code/HUBIA103_Clustering_implementation.ipynb`.

## K-Means
1. Elegir K centroides iniciales.
2. Asignar cada punto al centroide más cercano (euclidiana).
3. Recalcular cada centroide = promedio de sus puntos.
4. Repetir hasta que las asignaciones no cambien (convergió).

## Elegir K
- **Elbow**: distortion (suma de distancias² al centroide) vs K; elegir el codo donde deja de bajar mucho.
- **Silhouette**: más alto = mejor (clusters compactos y separados).
- **Calinski-Harabasz**: más alto = mejor.
- **Davies-Bouldin**: más bajo = mejor (valle, no pico).

## DBSCAN
- Agrupa por densidad (eps, min_samples); no necesita K. Puntos aislados = ruido, etiqueta -1 en sklearn.

## Doubts Resolved
- [[06-Doubts-Resolved/elbow-yellowbrick-distortion-score]]
- [[06-Doubts-Resolved/davies-bouldin-index]]

## Ver también
- [[KNN]]
