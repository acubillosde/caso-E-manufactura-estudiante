"""Wrapper de Evidently AI para el reporte de drift de las señales de sensores.

Debe dividir el histórico de lecturas por la mediana de `timestamp` --
primera mitad como referencia, segunda como actual -- para vigilar si
las señales de entrada del modelo cambian de distribución a lo largo
del tiempo, más allá de las ventanas de degradación puntuales que ya
cubre `features.calcular_umbral_adaptativo`.

TODO (estudiante): implementa las cuatro funciones de abajo.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
from evidently.metric_preset import DataDriftPreset
from evidently.report import Report

from manufactura.features.build_features import columnas_features


def particionar_referencia_actual(lecturas: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Divide por la mediana de `timestamp` -- primera mitad como referencia,
    segunda como actual."""
    # TODO: calcula la mediana de lecturas["timestamp"] y divide en dos
    # DataFrames.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def generar_reporte_drift(df_referencia: pd.DataFrame, df_actual: pd.DataFrame, config: dict[str, Any]) -> Report:
    """Corre `DataDriftPreset` de Evidently sobre las columnas de features del modelo."""
    # TODO: construye un Report(metrics=[DataDriftPreset()]) y córrelo
    # limitado a las columnas de columnas_features(config).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def evaluar_drift(df_referencia: pd.DataFrame, df_actual: pd.DataFrame, config: dict[str, Any]) -> dict[str, Any]:
    """Corre el reporte y lo reduce a lo que el pipeline necesita para decidir.

    Returns
    -------
    Diccionario con `share_of_drifted_columns`, `dataset_drift_detectado`,
    `umbral`, `alerta_disparada` (bool) y `reporte`.
    """
    # TODO: llama generar_reporte_drift, extrae "DatasetDriftMetric" de
    # reporte.as_dict()["metrics"], y compara contra
    # config["monitoreo"]["drift_share_umbral"].
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def guardar_reporte_html(reporte: Report, ruta_salida: str | Path) -> Path:
    """Guarda el reporte como HTML."""
    # TODO: crea el directorio padre si no existe, guarda con
    # reporte.save_html(...), y devuelve la ruta como Path.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
