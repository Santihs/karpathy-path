---
tags: [course, hubia-ml-2026, tarea]
tarea: 2
entrega: 2026-12-06
estado: en-curso
---

# Tarea 2 — Modelos supervisados (Breast Cancer)

Notebook en Colab → al terminar bajar a esta carpeta como `HUBIA103_TAREA2.ipynb`.
Entregable: informe PDF (`informe.tex` → `informe.pdf`, base: `../tarea-1/informe.tex`).

Refs: [[ML-Classification-Metrics]] · [[Decision-Trees-Ensembles]] · [[Logistic-Regression]] · `../../code/HUBIA_103_Ensemble_methods.ipynb` · `unidad-1.pdf` p.19–28 · `unidad-2.pdf` p.2–40

## TODO

### 0. Setup
- [x] Abrir Colab, pegar celda de definiciones del profe
- [x] Imports

### 1. Explorar datos
- [x] Cargar `load_breast_cancer()`
- [x] Shape, `target_names`, conteo por clase, rangos de features
- [x] Clase 0 = ___ · Clase 1 = ___ · Balance: ___
- [x] ¿Qué error cuesta más, FN o FP? → métrica prioritaria: ___

### 2. Split
- [x] `train_test_split` con `random_state` + `stratify`

### 3. Función `evaluar`
- [ ] fit train → predict test → accuracy / precision / recall / F1
- [ ] Decidir `pos_label`

### 4. Regresión logística (baseline)
- [ ] ¿Escalado? ¿scaler ajustado solo con train? (Pipeline)
- [ ] Métricas

### 5. Árbol de decisión
- [ ] Métricas test
- [ ] Comparar train vs test → ¿overfitting?

### 6. Random Forest
- [ ] Hipótesis antes de correr: ___
- [ ] Métricas

### 7. Gradient Boosting
- [ ] Métricas
- [ ] (Opcional) GridSearchCV `n_estimators` × `max_depth`

### 8. Comparación
- [ ] Tabla modelo × métricas
- [ ] Matriz de confusión del mejor

### 9. Informe PDF
- [ ] Copiar estructura de tarea 1
- [ ] Secciones: intro, dataset, metodología, resultados, discusión, conclusión
- [ ] Compilar PDF y entregar en Classroom

## Log / hallazgos
- Clase 0 = malignant (212), 1 = benign (357). Positiva = maligno (`pos_label=0`), métrica prioritaria = recall.
- `average='micro'` en binario → todo = accuracy. Usar binary + pos_label.
- LogReg sin escalar → ConvergenceWarning; Pipeline(StandardScaler, LogReg).
- Resultados (Colab, test): LogReg 0.9883 (1 FN/1 FP) · Árbol 0.9181 (7/7, train 1.0) · RF 0.9357 (6/5) · GB 0.9474 (6/3).
- Paciente 13: FN de LogReg y GB → caso atípico (P(malig)≈0.15).
- Experimento escalado (`experiments/HUBIA103_TAREA2_scaling.ipynb`): árboles predicciones idénticas; LogReg sin escalar 0.9474 / 7 FN.
- Informe: `informe.tex` → `informe.pdf`, figs en `figs/` (generadas localmente; matrices con números de Colab).

## Dudas
<!-- > [!duda] ... -->
