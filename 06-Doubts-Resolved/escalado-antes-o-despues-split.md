---
tags: [phase-1, course, hubia-ml-2026, preprocessing, data-leakage]
date_resolved: 2026-12-05
sources: [https://scikit-learn.org/stable/common_pitfalls.html#data-leakage, https://scikit-learn.org/stable/modules/preprocessing.html#standardization-or-mean-removal-and-variance-scaling]
---

# ¿Escalar todo? ¿Antes o después del train/test split?

Origen: Tarea 2 (breast cancer). `LogisticRegression` (lbfgs) dio `ConvergenceWarning` porque las features tienen rangos muy distintos.

## Respuesta
- Se escalan **todas las columnas (features)**, pero el scaler **aprende (fit) solo de las filas de train**.
- Orden: split → `scaler.fit(X_train)` → `transform(X_train)` y `transform(X_test)` → `model.fit` → `model.predict`.
- Escalar antes del split = **data leakage**: la media/std incluyen al test, el modelo "lo vio" y las métricas salen optimistas.
- StandardScaler por columna: $z = (x - \mu_{train}) / \sigma_{train}$.

## Ejemplo (casas)
Columna `m2`: train = 50, 100, 150 → μ=100, σ≈40.8. Test = 300.
- train escalado: −1.22, 0, +1.22
- test escalado: (300−100)/40.8 ≈ +4.9 → usa μ, σ de **train**.
Si se escalara antes del split, μ = (50+100+150+300)/4 = 150: el 300 del test movió la media.

## Contras de escalar
- Riesgo de leakage si se hace mal.
- `coef_` queda en unidades de desviación estándar (pero comparables entre features).
- Hay que aplicar el mismo scaler a datos nuevos.
- StandardScaler sensible a outliers (`RobustScaler` alternativa).
- Árboles/RF/GB no lo necesitan: cortes por umbral son invariantes a escala monótona.

## Cómo hacerlo sin error
`make_pipeline(StandardScaler(), LogisticRegression())` → `fit(X_train, y_train)` / `predict(X_test)`. El pipeline hace fit_transform en train y solo transform en test; dentro de `GridSearchCV` escala por fold.

## Sources
- scikit-learn — Common pitfalls: Data leakage (https://scikit-learn.org/stable/common_pitfalls.html#data-leakage)
- scikit-learn — Preprocessing: Standardization (https://scikit-learn.org/stable/modules/preprocessing.html)

Ref: `02-Topics/ML-Classification-Metrics.md — Train/test split`
