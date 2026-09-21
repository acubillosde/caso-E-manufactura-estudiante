# Cintra (caso-E-manufactura) — progresión de madurez MLOps

## Ramas (acumulativas -- cada una nace de la anterior)

- `nivel-0-manual` -- notebook único, sin ninguna herramienta de MLOps.
- `nivel-1-semiautomatizado` -- proyecto modular + MLflow + DVC.
- `nivel-2-cicd` -- + orquestación con Airflow y tests automatizados.
- `nivel-3-gobernanza` -- + monitoreo de drift y explicabilidad.

Compara cualquier par con `git diff <rama-A> <rama-B>` para ver exactamente qué cambia al subir de nivel.

## Nivel 0 — Manual

Este es el **Nivel 0** del modelo de madurez de MLOps. Todo vive en un solo notebook: `proyecto-analitico/notebooks/00-analisis-manual.ipynb` entrena un `GradientBoostingRegressor` que estima la vida útil restante (RUL) de cada máquina, lo "despliega" guardando un `.pkl`, y muestra tres cosas: el error medido sobre los datos de entrenamiento es mucho más halagador que el de "producción" (que apenas mejora a un modelo ingenuo), el error no es parejo entre líneas, y el registro de fallas tampoco. Sin tracking, sin versionado, sin controles, deliberadamente.

> **Nota de extracción:** este repo asume `curso-mlops` e `infra-curso-mlops` clonados como hermanos (mismo directorio padre) -- ver sus propios READMEs para el detalle de cada dependencia externa (`datasets-sinteticos/`, el stack de Postgres/Airflow/MLflow).
