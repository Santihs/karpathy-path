---
tags: [phase-0, phase-1, course, hubia-ml-2026]
status: in_progress
started: 2026-11-17
finished: null
---

# Curso: Taller de Machine Learning HubIA 2026

Curso externo del Hub Boliviano de Inteligencia Artificial (HubIA). Complementa
Phase 0/1 del roadmap: lo que se vea aquí se conecta con `02-Topics/` y, cuando
esté sólido, se convierte en cards Anki (`04-Quiz-Bank/karpathy/`).

## Logística

- Inicio: martes 2026-11-17, 19:00 (sesiones síncronas; enlace llega el mismo día).
- Materiales y actividades evaluativas: Google Classroom.
- Grupo de avisos: WhatsApp "Taller de Machine Learning HubIA 2026".

## Clases

| # | Fecha | Tema | Nota | Topics enlazados |
|---|-------|------|------|------------------|
| 01 | 2026-11-17 | Unidad 1: regresión lineal/logística, GD, métricas | [[clases/01-2026-11-17]] | [[Logistic-Regression]] |
| 02 | 2026-11-24 | Unidad 2: KNN, árboles de decisión, ensemble | [[clases/02-2026-11-24]] | [[KNN]] · [[Decision-Trees-Ensembles]] · [[ML-Classification-Metrics]] |
| 03 | 2026-11-30 | Ensemble, métricas, GridSearchCV | [[clases/03-2026-11-30]] | [[Decision-Trees-Ensembles]] · [[ML-Classification-Metrics]] |
| 04 | 2026-12-01 | Clustering: K-Means, elbow, silhouette, DBSCAN | [[clases/04-2026-12-01]] | [[Clustering-KMeans]] |

## Actividades evaluativas

| Actividad | Entrega | Estado | Archivo |
|-----------|---------|--------|---------|
| Tarea 1: regresión logística (iris) | 2026-11 | entregada | `tareas/tarea-1/` |
| Tarea 2: modelos supervisados (breast cancer) | 2026-12-06 | en curso | `tareas/tarea-2/` |

## Dónde vive cada cosa

```
05-Projects/hubia-ml-2026/
  clases/NN-fecha.md      ← nota cruda por clase (slides, dudas inline, ejercicios)
  code/                   ← notebooks de clase
  tareas/tarea-N/         ← notebook + informe.tex/pdf
02-Topics/                ← conceptos limpios por tema (lo único que quiron indexa)
06-Doubts-Resolved/       ← una duda por archivo, con línea Ref: → encabezado de topic
04-Quiz-Bank/karpathy/    ← cards (Anki), con Ref:
03-Daily-Logs/fecha.md    ← qué se hizo ese día, horas, próximo paso
```

Regla: `clases/` es el borrador; `02-Topics/` es la versión limpia. quiron solo
ve `02-Topics/` (conceptos = encabezados) y solo enlaza una duda si su `Ref:`
apunta a un encabezado existente.

## Cómo documentar (flujo)

**Durante la clase:** escribir crudo en `clases/NN-YYYY-MM-DD.md` (copiado de `clases/_template.md`).
Borrar los callouts de ejemplo del template o completarlos.

**Al cerrar la clase (~10 min):**
1. Conceptos nuevos → crear/actualizar la nota en `02-Topics/` y enlazarla en la tabla de Clases.
2. Cada duda resuelta → `06-Doubts-Resolved/<slug>.md` terminando en
   `` Ref: `02-Topics/<Nota>.md — <Encabezado>` ``.
3. Log diario `03-Daily-Logs/YYYY-MM-DD.md` (enlaza la clase, registra horas en progress.json).
4. quiron (desde `C:/SANTIAGO/quiron`, vault con forward slashes):
   ```
   uv run quiron capture-scan --vault "C:/SANTIAGO/karpathy-path"
   uv run quiron seed         --vault "C:/SANTIAGO/karpathy-path"
   uv run quiron doctor       --vault "C:/SANTIAGO/karpathy-path"   # objetivo: 0 dangling / 0 unlinked doubts
   ```

**Al cerrar cada unidad:** cards en `04-Quiz-Bank/karpathy/` solo para lo sólido
(`/quiron-cards-decide`), con `Ref:` al topic.

Código de ejercicios → `code/`; tareas → `tareas/tarea-N/`.

## Pendientes de mantenimiento (2026-12-05)

- [ ] Logs diarios faltantes de clases 01–03 (2026-11-17, 11-24, 11-30) + horas en progress.json.
- [ ] quiron: `capture-scan` ignora `_template*` (hoy el template de daily-logs genera 3 capturas falsas).
- [ ] `/quiron-cards-decide`: 21 conceptos sin decisión (13 de HubIA).
- [ ] `/quiron-cards-audit`: 25 cards flagged (álgebra lineal / probabilidad).
- [ ] Clases 03–04: completar título `[Tema]` y secciones vacías.
