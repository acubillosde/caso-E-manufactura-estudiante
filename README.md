# Cintra (caso-E-manufactura) — progresión de madurez MLOps

## Ramas (acumulativas -- cada una nace de la anterior)

- `nivel-0-manual` -- notebook único, sin ninguna herramienta de MLOps.
- `nivel-1-semiautomatizado` -- proyecto modular + MLflow + DVC.
- `nivel-2-cicd` -- + orquestación con Airflow y tests automatizados.
- `nivel-3-gobernanza` -- + monitoreo de drift y explicabilidad.

Compara cualquier par con `git diff <rama-A> <rama-B>` para ver exactamente qué cambia al subir de nivel.

## Nivel 3 — Gobernanza total (agregado sobre Nivel 2)

Se agregaron dos piezas de gobernanza continua:

- `src/manufactura/monitoring/drift.py` -- envuelve Evidently AI (`DataDriftPreset`) para vigilar si las señales de los sensores cambian de distribución entre la primera y la segunda mitad de los 90 días, con un umbral de alerta configurable (`config['monitoreo']['drift_share_umbral']`). `cli.py monitorear-drift` vuelve a estar disponible (estaba recortado en los niveles 1 y 2).
- `src/manufactura/monitoring/explicabilidad.py` -- reporte SHAP (`TreeExplainer` sobre el regresor de RUL, con contribuciones en **horas**): señales que más pesan, las máquinas más urgentes con sus "tres razones", y un desglose por línea de producción -- la pregunta incómoda del caso es si `linea_1` "falla menos" o "reporta menos", y ver en qué señal se apoya el modelo en cada línea es una pista (no una prueba) sobre si su historia de datos es distinta.

> **Nota de extracción:** este repo asume `curso-mlops` e `infra-curso-mlops` clonados como hermanos (mismo directorio padre) -- ver sus propios READMEs para el detalle de cada dependencia externa (`datasets-sinteticos/`, el stack de Postgres/Airflow/MLflow).
