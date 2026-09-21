# Proyecto analítico — Caso E: mantenimiento predictivo (manufactura)

Resuelve el "Plan analítico técnico" (Sprint 1 y Sprint 2) de
[`caso.md`](../caso.md) como un paquete Python modular. Mismo principio
que [`caso-A-banca-estudiante/proyecto-analitico`](../../caso-A-banca-estudiante/proyecto-analitico/):
el notebook (`notebooks/01-eda-exploratorio.ipynb`) solo explora y
comunica; toda la lógica de negocio vive en `src/manufactura/`.

## Qué tiene de distinto: MinIO aguas arriba, no aquí

Las lecturas de sensores se originan como CSV en MinIO (un objeto por
máquina, bucket `raw-manufactura`) y llegan a
`curated_manufactura.lecturas_features` ya corregidas por
`infra-curso-mlops/infra/etl-raw-a-curated/manufactura.py` (incluida la corrección
Fahrenheit→Celsius de las máquinas con PLC mal calibrado). **Este
proyecto no habla con MinIO**: `data/loader.py` solo lee de Postgres,
igual que los demás casos -- MinIO es responsabilidad exclusiva del
generador de datos y del ETL, fuera del alcance de `proyecto-analitico`.

`lecturas_features` no incluye `tipo_falla` (variable de fuga: saber por
adelantado el tipo de falla no es una señal disponible en producción);
`eventos_falla` sí la incluye -- ahí es legítima, porque es el registro
post-hoc del incidente.

```mermaid
flowchart TD
    subgraph N1["Nivel 1"]
        DATA["src/manufactura/data/loader.py<br/>curated_manufactura (Postgres)"]
        FEAT["src/manufactura/features/build_features.py<br/>ventana de degradación, matriz RUL"]
        TRAIN["src/manufactura/models/train.py<br/>GradientBoostingRegressor + MLflow"]
        PRED["src/manufactura/models/predict.py"]
    end
    subgraph N2["Nivel 2"]
        CLI["cli.py<br/>cargar / entrenar / validar / monitorear-drift"]
        VALID["src/manufactura/validation/checks.py<br/>anti-leakage, completitud del feedback, por línea"]
        TEST["tests/"]
    end
    subgraph N3["Nivel 3"]
        DAG["pipelines/dag_reentrenamiento.py"]
        DRIFT["src/manufactura/monitoring/drift.py<br/>Evidently"]
        REG["MLflow Model Registry"]
    end
    NB["notebooks/01-eda-exploratorio.ipynb<br/>SOLO exploración (Sprint 1)"]

    DATA --> FEAT --> TRAIN --> PRED
    FEAT --> VALID
    TEST -.valida.-> FEAT
    TEST -.valida.-> VALID
    CLI --> DATA
    CLI --> TRAIN
    CLI --> VALID
    CLI --> DRIFT
    DAG --> CLI
    TRAIN --> REG
    NB --> DATA
    NB --> FEAT

    style NB fill:#fef3e0,stroke:#e0a02c
    style N1 fill:#eaf2fb,stroke:#2980b9
    style N2 fill:#eafaf1,stroke:#27ae60
    style N3 fill:#fbeaea,stroke:#c0392b
```

## Instalación

```bash
cd proyecto-analitico
pip install -e ".[dev]"
```

## Antes de ejecutar: Postgres Y MinIO deben estar arriba

```bash
cd ../../infra-curso-mlops/infra/docker
cp .env.example .env
docker compose up -d   # incluye el servicio minio, además de warehouse

cd ../../../curso-mlops/datasets-sinteticos/mantenimiento-predictivo-manufactura
export $(grep -v '^#' ../../../infra-curso-mlops/infra/docker/.env | xargs)
python generar_dataset_mantenimiento.py     # sube lecturas a MinIO + eventos a raw_manufactura
python ../../../infra-curso-mlops/infra/etl-raw-a-curated/manufactura.py   # MinIO -> staging/curated (Postgres)
```

## Cómo ejecutar

```bash
jupyter lab notebooks/01-eda-exploratorio.ipynb   # el único notebook permitido

python cli.py cargar
python cli.py entrenar --tracking-uri sqlite:///mlflow.db --registrar
python cli.py validar
python cli.py monitorear-drift --guardar-html reportes/drift.html
```

**Nota metodológica del modelo de RUL:** se entrena y evalúa sobre el
mismo conjunto -- una cota optimista, útil aquí para comparar el
desempeño ENTRE líneas de producción (Sprint 2, Exhibit 2), no como
métrica final de un modelo de producción real (que separaría train/test
por máquina).

## Cómo testear

```bash
pytest tests/ -v
```

No requieren la bodega real ni MinIO (`tests/conftest.py` simula
lecturas y eventos con la forma exacta de `curated_manufactura`).

## Orquestación con Airflow

```bash
pip install -e ".[airflow]"
ln -s $(pwd)/pipelines/dag_reentrenamiento.py \
    ../../infra-curso-mlops/infra/docker/airflow/dags/dag_reentrenamiento_manufactura.py
```

El DAG (`reentrenamiento_rul_manufactura`) no promueve el modelo si el
desempeño no es comparable entre `linea_1` y `linea_3` -- la evidencia
que el Gerente de Planta necesita antes de decidir si escalar el piloto
a las demás líneas.
