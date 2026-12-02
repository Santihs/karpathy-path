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
| 01 | 2026-11-17 | Unidad 1: regresión lineal/logística, GD, métricas | [[clases/01-2026-11-17]] | |
| 02 | 2026-11-24 | Unidad 2: KNN, árboles de decisión, ensemble | [[clases/02-2026-11-24]] | |
| 03 | 2026-11-30 | Ensemble, métricas, GridSearchCV | [[clases/03-2026-11-30]] | |
| 04 | 2026-12-01 | (completar) | [[clases/04-2026-12-01]] | |

## Actividades evaluativas

| Actividad | Entrega | Estado | Archivo |
|-----------|---------|--------|---------|

## Cómo documentar (flujo)

1. Durante/después de la clase: copiar `clases/_template.md` → `clases/NN-YYYY-MM-DD.md`.
2. Escribir capturas quiron inline (`> [!concepto]`, `> [!duda]`, `> [!aplicado]`).
3. Conceptos nuevos o que profundizan algo existente → actualizar/crear la nota en `02-Topics/`.
4. Correr quiron desde `../quiron`:
   ```
   uv run quiron capture-scan --vault ../karpathy-path
   uv run quiron today --vault ../karpathy-path
   ```
5. Lo sólido → cards en `04-Quiz-Bank/karpathy/` con `Ref:` a la nota de la clase o al topic.
6. Código de ejercicios/tareas → `05-Projects/hubia-ml-2026/code/`.
