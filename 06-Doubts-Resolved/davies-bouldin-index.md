---
tags: [hubia-ml-2026, kmeans, clustering-metrics]
date_resolved: 2026-12-01
sources: [https://scikit-learn.org/stable/modules/generated/sklearn.metrics.davies_bouldin_score.html, https://scikit-learn.org/stable/modules/clustering.html]
---

# Que es el Davies-Bouldin index y como se calcula

## The short answer

Mide que tan separados y compactos son los clusters. **Menor es mejor** (minimo 0). Para cada cluster se toma su vecino mas "parecido" (peor caso) y se promedia.

## The detailed explanation

- s_i = distancia media de los puntos del cluster i a su centroide (dispersion interna).
- d_ij = distancia entre los centroides i y j.
- R_ij = (s_i + s_j) / d_ij  (similitud: alta si clusters anchos y cercanos).
- DB = (1/k) * suma_i max_{j != i} R_ij
- Limitacion (docs sklearn): usa distancias a centroides, asi que se restringe a espacio euclidiano.
- Uso: `davies_bouldin_score(X, labels)`. Hay que LLAMARLA con X y las etiquetas; sin parentesis devuelve la funcion, no un numero.
- Contraste: silhouette y calinski_harabasz = mayor es mejor; davies_bouldin = menor es mejor.

## Sources

- [davies_bouldin_score — scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.davies_bouldin_score.html)
- [2.3 Clustering — scikit-learn](https://scikit-learn.org/stable/modules/clustering.html)

## Por que Silhouette/Calinski tienen pico en K=3 y Davies-Bouldin un valle

- Silhouette y Calinski-Harabasz premian separacion/compactacion: mejor = valor MAS ALTO -> se busca el pico.
- Davies-Bouldin es un cociente dispersion interna / distancia entre centroides (un "error"): mejor = valor MAS BAJO -> se busca el valle.
- En el dataset de la clase los 3 coinciden en K=3 (silhouette 0.85, calinski ~20500, DB ~0.2) porque hay 3 grupos reales. K=2 junta grupos; K>3 parte grupos reales y los clusters quedan pegados.
- Regla: pico para silhouette/calinski, valle para davies-bouldin. Coincidir con el elbow (K=3) refuerza la eleccion.

Ref: `02-Topics/Clustering-KMeans.md — Elegir K`
