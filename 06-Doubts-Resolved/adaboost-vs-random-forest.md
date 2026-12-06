---
tags: [course, hubia-ml-2026, ensemble, phase-0]
date: 2026-11-30
source: clase 03 HubIA (05-Projects/hubia-ml-2026/clases/03-2026-11-30.md)
---

# AdaBoost: ¿qué es y en qué se diferencia de Random Forest?

## Idea común
Los dos son **métodos ensemble**: combinan muchos modelos simples (típicamente árboles chicos) para predecir mejor que uno solo.

## La diferencia de fondo

| | Random Forest (bagging) | AdaBoost (boosting) |
|---|---|---|
| Cómo se entrenan los modelos | **En paralelo**, independientes | **En secuencia**, cada uno depende del anterior |
| Datos de cada modelo | Muestra con reemplazo (bootstrap) del train | Todo el train, pero con **pesos**: los ejemplos mal clasificados pesan más en la siguiente ronda |
| Modelos base | Árboles profundos (fuertes, con mucha varianza) | Clasificadores **débiles** (en sklearn por defecto: tocón = árbol de `max_depth=1`) |
| Cómo se combinan | Voto simple (o promedio) | Voto **ponderado** por la calidad de cada clasificador |
| Qué reduce | **Varianza** (promediar errores independientes) | **Sesgo** (cada modelo corrige lo que falló el anterior) |

## Lectura de la slide (las 3 tablas con ✓ y ✗)
- Ronda 1 (alfa_1): el árbol acierta una fila (✓) y falla otra (✗).
- Ronda 2 (alfa_2): la fila que falló ahora **pesa más**, el nuevo árbol se concentra en ella.
- Ronda 3 (alfa_3): ya acierta ambas.
- Cada clasificador i recibe un peso alfa_i = (1/2) * ln((1 - e_i) / e_i), con e_i = su error ponderado. Poco error → alfa grande → su voto cuenta más. Error 50% (azar) → alfa = 0. Error > 50% → alfa negativo.
- Predicción final: suma ponderada de los votos de todos los débiles, `sign(sum alfa_i * h_i(x))`.

Ejemplo con números: e = 0.2 → alfa = 0.5 * ln(0.8/0.2) = 0.5 * ln 4 ≈ 0.69. e = 0.4 → alfa = 0.5 * ln 1.5 ≈ 0.20. El de 20% de error vota ~3.4 veces más fuerte.

## Aplicación de la clase: Haar Cascade (no "hard cascade")
Detección de rostros (Viola-Jones): muchísimos clasificadores débiles (patrones claro/oscuro rectangulares) elegidos con AdaBoost y encadenados en **etapas**. Si una subventana falla una etapa (F) se descarta al instante, solo las que pasan todas (T) se marcan como cara. Por eso es rápido: la mayoría de las ventanas se descartan en las primeras etapas baratas.

## Código (notebook de la clase)
`AdaBoostClassifier()` y `RandomForestClassifier()` se usan igual (`fit` / `predict`). Con iris y test_size=0.3, accuracy en test del orden de 0.87–0.89 en la corrida del notebook, sin diferencia significativa (test de 45 filas, cada fila ≈ 2.2 puntos).

## Fuentes
- scikit-learn, Ensemble methods: https://scikit-learn.org/stable/modules/ensemble.html (averaging reduce varianza; boosting construye secuencialmente y reduce sesgo)
- scikit-learn, AdaBoostClassifier: https://scikit-learn.org/1.5/modules/generated/sklearn.ensemble.AdaBoostClassifier.html (pesos de muestra, tocón por defecto)
- Fórmula de alfa: de la slide de la clase; no verificada contra el paper original (Freund & Schapire) en esta sesión.

Ref: `02-Topics/Decision-Trees-Ensembles.md — Boosting (AdaBoost, Gradient Boosting)`
