"""Construcción de las señales del plan analítico técnico del Caso E.

Única definición de `construir_tipo_falla_ventana`/`construir_matriz_rul`
del proyecto -- la usan `models.train`, `validation.checks` y el
notebook de EDA.

TODO (estudiante): implementa las cuatro funciones de abajo siguiendo el
Sprint 1/2 de `caso.md` (ventanas de degradación por Exhibit 1/3; RUL
sobre las señales de sensores) y `config/config.yaml`. Corre
`pytest tests/test_features.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

TARGET = "horas_para_siguiente_falla"

# tipo_falla(_ventana) es la variable de fuga explícita del caso (solo se
# conoce en el momento exacto de la falla); machine_id/timestamp/
# tipo_maquina/linea_produccion son identificadores o metadata, no
# señales; falla es el flag binario que tampoco debe ser feature del
# modelo de RUL.
COLUMNAS_NO_FEATURE = {
    "machine_id", "timestamp", "tipo_maquina", "linea_produccion",
    "falla", "tipo_falla_ventana", TARGET,
}


def construir_tipo_falla_ventana(
    lecturas: pd.DataFrame, eventos: pd.DataFrame, config: dict[str, Any]
) -> pd.DataFrame:
    """Marca cada lectura con el tipo de falla que la sigue dentro de la ventana
    de degradación (Sprint 1, Exhibit 1/3) -- SOLO para EDA y para el
    baseline de Estrategia A. Nunca debe usarse como feature del modelo
    de RUL (ver `COLUMNAS_NO_FEATURE`).

    Usa `config["features"]["horas_ventana_degradacion"]` como tamaño de
    la ventana hacia atrás desde cada evento de falla.
    """
    # TODO: para cada evento de eventos, marca en `lecturas` (columna
    # nueva "tipo_falla_ventana") las filas de la MISMA máquina cuyo
    # timestamp caiga dentro de la ventana [timestamp_evento - horas_ventana,
    # timestamp_evento], con el tipo_falla de ese evento.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def columnas_features(config: dict[str, Any]) -> list[str]:
    """Lista de señales de entrada del modelo de RUL (Sprint 2: temperatura,
    vibración, presión, rpm, horas de operación acumuladas)."""
    # TODO: lee la lista de señales desde config["features"].
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def construir_matriz_rul(lecturas: pd.DataFrame, config: dict[str, Any]) -> tuple[pd.DataFrame, pd.Series]:
    """Devuelve (X, y) solo con las filas dentro de la ventana de degradación
    (`horas_para_siguiente_falla` definido) -- fuera de esa ventana el RUL
    no está determinado y no tiene sentido como target de regresión.

    Debe fallar con `ValueError` si alguna columna de `columnas_features`
    tiene nulos dentro de esa ventana.
    """
    # TODO: filtra lecturas a las filas con TARGET no nulo, verifica que
    # las columnas de columnas_features(config) no tengan nulos ahí
    # (ValueError si las tienen), y devuelve (X, y).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def calcular_umbral_adaptativo(
    lecturas_maquina: pd.DataFrame, config: dict[str, Any], columna_senal: str = "vibracion_mm_s"
) -> dict[str, Any]:
    """Estrategia A (Sprint 1): umbral = media + k*desv. estándar de la propia
    máquina en su historial "sano" (`tipo_falla_ventana` nulo).

    `k` viene de `config["validacion"]["umbral_adaptativo_desviaciones"]`.

    Returns
    -------
    Diccionario con `umbral`, `horas_en_ventana_real`,
    `detecciones_correctas` y `falsas_alarmas`.
    """
    # TODO: calcula el umbral sobre las filas "sanas" (tipo_falla_ventana
    # nulo) de esta máquina, marca alertas donde columna_senal lo supere,
    # y cuenta detecciones correctas (alerta Y en ventana real) vs.
    # falsas alarmas (alerta Y NO en ventana real).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
