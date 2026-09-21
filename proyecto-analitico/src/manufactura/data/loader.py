"""Conexión a la bodega y lectura de `curated_manufactura.{lecturas_features,eventos_falla}`.

Se conecta con el rol `data_scientist_manufactura` (ver
`curso-mlops/infra/gobernanza-accesos.md`): `lecturas_features` no
incluye `tipo_falla` (variable de fuga); `eventos_falla` sí la incluye
-- ahí es legítima, porque es el registro post-hoc del incidente, no una
lectura de sensor en tiempo real.

Las lecturas de sensores se originaron en MinIO y llegaron aquí ya
corregidas por el ETL (`infra-curso-mlops/infra/etl-raw-a-curated/manufactura.py`) -- este
módulo no habla con MinIO directamente, solo con Postgres.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

RUTA_ENV_DEFAULT = Path(__file__).resolve().parents[5] / "infra-curso-mlops" / "infra" / "docker" / ".env"


def construir_engine(config: dict[str, Any], ruta_env: str | Path = RUTA_ENV_DEFAULT) -> Engine:
    if Path(ruta_env).exists():
        load_dotenv(ruta_env)
    wh = config["warehouse"]
    host = os.environ.get(wh["host_env"], wh["host_default"])
    port = os.environ.get(wh["port_env"], wh["port_default"])
    db = os.environ.get(wh["db_env"], wh["db_default"])
    password = os.environ.get(wh["password_env"])
    if not password:
        raise RuntimeError(
            f"No se encontró la variable de entorno {wh['password_env']}. "
            f"Revisa que {ruta_env} exista y la defina."
        )
    return create_engine(f"postgresql+psycopg2://{wh['usuario']}:{password}@{host}:{port}/{db}")


def cargar_lecturas(config: dict[str, Any], engine: Engine | None = None) -> pd.DataFrame:
    wh = config["warehouse"]
    engine = engine or construir_engine(config)
    tabla = f"{wh['esquema']}.{wh['tabla_lecturas']}"
    df = pd.read_sql(f"SELECT * FROM {tabla}", engine, parse_dates=["ts"])
    if df.empty:
        raise ValueError(f"{tabla} está vacía. Revisa que el generador y el ETL ya hayan corrido.")
    return df.rename(columns={"ts": "timestamp"})


def cargar_eventos_falla(config: dict[str, Any], engine: Engine | None = None) -> pd.DataFrame:
    wh = config["warehouse"]
    engine = engine or construir_engine(config)
    tabla = f"{wh['esquema']}.{wh['tabla_eventos']}"
    df = pd.read_sql(f"SELECT * FROM {tabla}", engine, parse_dates=["ts"])
    return df.rename(columns={"ts": "timestamp"})
