"""Inferencia: predice horas para la siguiente falla (RUL) sobre lecturas nuevas.

TODO (estudiante): implementa `cargar_modelo` y `predecir`. Corre
`pytest tests/test_models.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import mlflow.sklearn
import pandas as pd

from manufactura.features.build_features import columnas_features


def cargar_modelo(nombre_registro: str, alias_o_version: str = "campeon", tracking_uri: str | None = None):
    """Carga un modelo del MLflow Model Registry por alias o versión."""
    # TODO: si se da tracking_uri, configúralo; construye la URI correcta
    # según si alias_o_version es un número o un texto, y cárgala con
    # mlflow.sklearn.load_model.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def predecir(modelo, lecturas: pd.DataFrame, config: dict[str, Any]) -> pd.DataFrame:
    """Puntúa lecturas nuevas -- no requiere que estén dentro de una ventana
    de degradación conocida (a diferencia del entrenamiento).

    Returns
    -------
    DataFrame con `machine_id`, `timestamp` y
    `horas_para_siguiente_falla_predicho`.
    """
    # TODO: construye X con columnas_features(config), puntúa con
    # modelo.predict, y arma el DataFrame de salida documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
