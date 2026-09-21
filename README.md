# Cintra (caso-E-manufactura) — progresión de madurez MLOps

## Ramas (acumulativas -- cada una nace de la anterior)

- `nivel-0-manual` -- notebook único, sin ninguna herramienta de MLOps.
- `nivel-1-semiautomatizado` -- proyecto modular + MLflow + DVC.
- `nivel-2-cicd` -- + orquestación con Airflow y tests automatizados.
- `nivel-3-gobernanza` -- + monitoreo de drift y explicabilidad.

Compara cualquier par con `git diff <rama-A> <rama-B>` para ver exactamente qué cambia al subir de nivel.

## Nivel 1 — Semi-automatizado (agregado sobre Nivel 0)

La lógica se migró a un paquete modular (`proyecto-analitico/src/manufactura/{features,models,validation}/`), instalable e importable. `models/train.py` ya registra cada corrida en MLflow (`cli.py entrenar --registrar`) -- eso viene incluido en el proyecto analítico. Lo genuinamente nuevo en este nivel es **DVC**: `nivel1-versionado-dvc.ipynb` versiona el dataset de lecturas con el mismo comando que usarías en la raíz de este repo.

**Versionar es una decisión de gobernanza:** si una máquina falla sin aviso, poder reconstruir con qué lecturas e hiperparámetros se entrenó el modelo vigente ese día es lo que separa una explicación de una conjetura. Además, el proyecto lee de la bodega gobernada, donde `data_scientist_manufactura` no recibe `tipo_falla` (la variable de fuga que en el Nivel 0 solo se evitaba por disciplina individual).

> **Nota de extracción:** este repo asume `curso-mlops` e `infra-curso-mlops` clonados como hermanos (mismo directorio padre) -- ver sus propios READMEs para el detalle de cada dependencia externa (`datasets-sinteticos/`, el stack de Postgres/Airflow/MLflow).
