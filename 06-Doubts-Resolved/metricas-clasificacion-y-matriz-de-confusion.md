---
tags: [course, hubia-ml-2026, metricas, phase-0]
date: 2026-11-30
source: clase 03 HubIA (05-Projects/hubia-ml-2026/clases/03-2026-11-30.md)
---

# Ejemplo TP/FP/FN/TN, matriz de confusión y para qué sirve

## 1. El ejemplo de la slide (4 filas, binario)
Convención: 1 = positivo (+), 0 = negativo (-).

| y (real) | y_hat (pred) | Caso |
|---|---|---|
| 1 | 1 | **TP**: dije positivo y era positivo |
| 0 | 1 | **FP**: dije positivo pero era negativo (falsa alarma) |
| 1 | 0 | **FN**: dije negativo pero era positivo (se me escapó) |
| 0 | 0 | **TN**: dije negativo y era negativo |

TP = FP = FN = TN = 1. Resultados:

- Accuracy = (TP + TN) / total = 2/4 = **0.5**. Fracción de aciertos, sin distinguir tipos de error.
- Precision = TP / (TP + FP) = 1/2 = **0.5**. De todo lo que **predije** positivo, ¿cuánto era realmente positivo? (mira la fila de predicción 1)
- Recall = TP / (TP + FN) = 1/2 = **0.5**. De todo lo que **era** positivo, ¿cuánto encontré? (mira la columna real 1)
- F1 = 2 * P * R / (P + R) = 2 * 0.25 / 1 = **0.5**. Media armónica de precision y recall: solo es alta si **ambas** lo son.

Todo da 0.5 porque el ejemplo es simétrico. No pasa en general.

Cuándo importa cada una: detector de spam, un FP (mail bueno al spam) es costoso → mirar precision. Detector de cáncer, un FN (enfermo que pasa de largo) es peor → mirar recall.

## 2. La matriz de confusión: ojo con la orientación
Slide: **filas = predicción, columnas = real**:

| | Correcto 1 | Correcto 0 |
|---|---|---|
| Predicción 1 | TP | FP |
| Predicción 0 | FN | TN |

Para el ejemplo: todas las celdas valen 1.

⚠️ **scikit-learn usa la orientación contraria**: `confusion_matrix(y_true, y_pred)` devuelve filas = clase **real**, columnas = clase **predicha** (C[i,j] = muestras de la clase real i predichas como j). En binario sklearn da `[[TN, FP], [FN, TP]]`. Documentación lo confirma y avisa que otras fuentes usan el eje traspuesto. Regla práctica: antes de leer una matriz, mirar qué eje es cuál. (La nota de la clase 02 usa la orientación de sklearn.)

## 3. La matriz 3x3 del notebook (iris, 3 clases)
```
        pred0 pred1 pred2
real 0 [ 17     0     0 ]
real 1 [  0    13     1 ]
real 2 [  0     1    13 ]
```
- Diagonal = aciertos: 17 + 13 + 13 = 43 de 45 → accuracy = 43/45 = **0.9556** (el mismo valor de la clase 02).
- Fuera de la diagonal: 2 errores, y los dos son entre las clases 1 y 2 (versicolor ↔ virginica). La clase 0 (setosa) se separa perfecto.
- Precision de la clase 1 = 13 / (columna 1 = 0+13+1 = 14) = 0.929. Recall de la clase 1 = 13 / (fila 1 = 0+13+1 = 14) = 0.929.

## 4. ¿Para qué sirve en este caso?
Accuracy dice "95.6%" pero **no dice dónde falla**. La matriz dice: falla solo entre clases 1 y 2, nunca toca la 0. Eso orienta qué hacer (más datos o features que distingan 1 de 2) y detecta clases que el modelo ignora cuando hay desbalance.

## 5. Por qué precision = recall = f1 = accuracy con `average='micro'`
Micro-average suma TP, FP y FN de **todas** las clases antes de dividir. En clasificación multiclase de una sola etiqueta, cada error es a la vez un FP (para la clase predicha) y un FN (para la clase real), por lo que FP total = FN total y las cuatro métricas colapsan al mismo número: 43/45. Con `macro` o `weighted` ya diferirían.

## Fuentes
- scikit-learn confusion_matrix: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html
- Slides de la clase (ejemplo y matriz).
- Punto 5: razonamiento propio a partir de la definición de micro-average; no verificado contra la doc en esta sesión.

Ref: `02-Topics/ML-Classification-Metrics.md — Matriz de confusión`
