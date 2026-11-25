---
tags: [phase-1, logistic-regression, classification, hubia]
status: learning
first_learned: 2026-11-23
last_reviewed: 2026-11-24
confidence: 3/5
---

# Regresión logística (clasificación)

Contexto: HubIA ML 2026 · Tarea 1 (iris). Visual: `07-Visuals/iris-logistic-overview-2026-11-23.html`.

## Pipeline (igual para cualquier clasificador sklearn)
cargar → `train_test_split` (solo divide, no ajusta) → `fit` (solo train) → `predict(X_test)` → accuracy + matriz de confusión.

- `shuffle=True` es crítico: `y` de iris viene ordenado (50×0, 50×1, 50×2).
- Sin `random_state` el split cambia en cada corrida → pesos y accuracy no reproducibles.
- `stratify=y` mantiene la proporción de clases en train/test.

## Clasificación ≠ regresión: métricas
- Etiquetas 0/1/2 son **categorías**, no cantidades → MSE y R² no tienen sentido (dependen de la numeración arbitraria).
- `model.score()` de un clasificador sklearn devuelve **accuracy**, no R².
- Métricas correctas: `accuracy_score`, `confusion_matrix`.

## Qué aprende el modelo
$$\text{score}_k = \mathbf{w}_k \cdot \mathbf{x} + b_k \quad\Rightarrow\quad X_{(n\times4)} W^\top_{(4\times3)} + \mathbf{b} = \text{scores}_{(n\times3)}$$
softmax → 3 probabilidades por fila → argmax → **una predicción por fila** (no una para toda la matriz).

- `coef_` shape (3,4): fila = receta de una especie. Signo = vota a favor/en contra; |valor| = importancia.
- En iris los pesos grandes están en las features del pétalo (coincide con el scatter).

## Frontera de decisión: plano, no S
- La sigmoide es monótona: $\sigma(z) > 0.5 \iff z > 0$. La frontera es $\mathbf{w}\cdot\mathbf{x}+b=0$ → **plano/recta**.
- La S curva la **confianza** (perpendicular al plano), no la **ubicación** de la frontera.
- Plano = qué clase; S = qué tan seguro. Puntos cerca del plano = dudosos (ahí caen los errores).
- Frontera curva requiere meter no-linealidad **dentro** del score (PolynomialFeatures, redes neuronales).

## Multiclase: de dónde salen los planos
Frontera entre clases $i,j$: $\text{score}_i = \text{score}_j \iff (\mathbf{w}_i-\mathbf{w}_j)\cdot\mathbf{x} + (b_i-b_j) = 0$ → restar filas de `coef_`.
3 especies en fila → 2 planos relevantes (setosa|versicolor, versicolor|virginica); setosa|virginica nunca se tocan.

## Visualización
- Un scatter 2D muestra solo 2 de 4 features (vista parcial); el modelo usa las 4.
- Dibujar fronteras requiere modelo auxiliar con 2–3 features (`DecisionBoundaryDisplay`, planos en plotly).
- Regresión: la recta pasa *por* los puntos. Clasificación: el plano pasa *entre* ellos (pared).

## Resultado tarea 1
Accuracy test ≈ 0.978 (44/45). El único error: versicolor predicha como virginica, en la zona de solapamiento del pétalo.

## Doubts Resolved
- (pendiente)
