---
tags: [phase-1, knn, hubia]
status: learning
first_learned: 2026-11-24
last_reviewed: 2026-12-05
confidence: 3/5
---

# K vecinos más cercanos (KNN)

Contexto: HubIA ML 2026 · clase 02.

## Idea
- Para un punto nuevo: distancia a **todos** los puntos de train, tomar los K más cercanos y hacer voto mayoritario.
- No paramétrico: no aprende pesos, guarda los datos.

## Distancia euclidiana
- d(a,b) = sqrt(Σ (a_i - b_i)^2) = norma del vector diferencia ||a-b|| (ver [[Coding-the-Matrix-Inner-Product]]).
- Sensible a escala → normalizar features antes.

## Doubts Resolved
- [[06-Doubts-Resolved/knn-para-que-sirve-y-visualizacion]]

## Ver también
- [[Decision-Trees-Ensembles]] · [[Clustering-KMeans]]
