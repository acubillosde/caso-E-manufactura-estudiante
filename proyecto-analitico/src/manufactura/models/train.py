"""Entrenamiento del modelo de RUL (Sprint 2, Estrategia C del plan técnico).

NOTA metodológica explícita: entrena y evalúa sobre el mismo conjunto --
una cota optimista, útil aquí para comparar relativamente el desempeño
ENTRE líneas de producción (Sprint 2, Exhibit 2), no como métrica final
de un modelo de producción. Un entregable real separaría train/test por
máquina.

TODO (estudiante): implementa `entrenar`. Corre
`pytest tests/test_models.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import mlflow
import mlflow.sklearn
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor

from manufactura.data.loader import cargar_eventos_falla, cargar_lecturas
from manufactura.features.build_features import construir_matriz_rul, construir_tipo_falla_ventana


def entrenar_modelo_base(X: pd.DataFrame, y: pd.Series, config: dict[str, Any]):
    """Instancia y ajusta el `GradientBoostingRegressor` de la Estrategia C sobre
    (X, y), con los parámetros de `config["modelos"]["estrategia_c_rul"]`.

    Función pública (no solo un detalle interno de `entrenar`): `cli.py
    validar` también la usa para ajustar el modelo con el que compara el
    desempeño por línea de producción, sin duplicar esta lógica.
    """
    # TODO: instancia un GradientBoostingRegressor con los parámetros de
    # config["modelos"]["estrategia_c_rul"]["parametros"] y ajústalo sobre (X, y).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def entrenar(
    config: dict[str, Any],
    tracking_uri: str | None = None,
    registrar: bool = False,
    engine=None,
) -> dict[str, Any]:
    """Entrena el GradientBoostingRegressor de la Estrategia C y lo loguea en MLflow.

    Returns
    -------
    Diccionario con, al menos, `run_id`, `error_absoluto_medio_horas` y
    `comparacion_por_linea` (dict con `error_medio`/`n_lecturas` por línea).
    """
    # TODO, en orden:
    # 1. Resuelve tracking_uri desde config si no se dio; configura mlflow
    #    (set_tracking_uri, set_experiment con config["modelos"]["experimento_mlflow"]).
    # 2. Carga lecturas y eventos_falla, construye tipo_falla_ventana con
    #    construir_tipo_falla_ventana, y arma (X, y) con construir_matriz_rul.
    # 3. Dentro de un mlflow.start_run(): entrena con entrenar_modelo_base,
    #    calcula el error absoluto (predicciones vs. y), y compáralo por
    #    linea_produccion (necesitas la columna linea_produccion de las
    #    mismas filas que quedaron en X/y -- ver cómo construir_matriz_rul
    #    filtra por TARGET no nulo).
    # 4. Loguea parámetros/métricas (incluido el error medio por línea) y
    #    el modelo con mlflow.sklearn.log_model (registered_model_name
    #    solo si `registrar`). Devuelve el resumen documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
