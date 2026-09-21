"""Chequeos de calidad -- cada uno mapeado a un requisito explícito de `caso.md`.

1. `verificar_sin_leakage` -- `tipo_falla` solo se conoce en el momento
   exacto de la falla, no puede ser feature de entrada (Sprint 2).
2. `auditar_correspondencia_fallas_reinicios` -- Sprint 1: verificar la
   correspondencia exacta entre fallas y reinicios de
   `horas_operacion_acumuladas` (Exhibit 4) -- lo que el dataset SÍ
   registra vs. lo que el equipo de mantenimiento hace informalmente y
   nunca queda documentado.
3. `comparar_desempeno_por_linea` -- Sprint 2: ¿el modelo tiene
   desempeño comparable en `linea_1` y `linea_3` durante el piloto?

TODO (estudiante): implementa las tres funciones de abajo. Corre
`pytest tests/test_validation.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import pandas as pd

from manufactura.features.build_features import COLUMNAS_NO_FEATURE, columnas_features


def verificar_sin_leakage(columnas_modelo: list[str], config: dict[str, Any]) -> None:
    """Ninguna columna de `COLUMNAS_NO_FEATURE` debe aparecer en `columnas_modelo`."""
    # TODO: si la intersección entre COLUMNAS_NO_FEATURE y
    # set(columnas_modelo) no está vacía, levanta AssertionError.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def auditar_correspondencia_fallas_reinicios(lecturas: pd.DataFrame, eventos: pd.DataFrame) -> dict[str, Any]:
    """Cada falla formal debería generar un reinicio de `horas_operacion_acumuladas`
    (una intervención registrada). Lo que el dataset NO puede decir es
    cuántas intervenciones informales nunca llegaron a ser "falla" --
    eso es precisamente lo que el protocolo de reporte de Sprint 2 debe
    capturar (ver `caso.md`).

    Returns
    -------
    Diccionario con `fallas_totales`, `reinicios_detectados` y
    `correspondencia_1a1` (bool).
    """
    # TODO: ordena lecturas por machine_id y timestamp, calcula la
    # diferencia consecutiva de horas_operacion_acumuladas por máquina, y
    # cuenta cuántas veces esa diferencia es negativa (un reinicio). Compara
    # ese conteo contra el número de eventos.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def comparar_desempeno_por_linea(
    error_absoluto: pd.Series, lineas: pd.Series, config: dict[str, Any]
) -> dict[str, Any]:
    """Compara el error medio del modelo de RUL entre las líneas del piloto
    (`config["validacion"]["lineas_piloto"]`, típicamente linea_1 vs linea_3).

    Returns
    -------
    Diccionario con `comparacion` (DataFrame por línea), `diferencia_relativa`
    (o `None` si no hay al menos dos líneas del piloto presentes) y
    `desempeno_comparable` (bool -- define tú mismo qué diferencia
    relativa consideras aceptable y documenta por qué).
    """
    # TODO: agrupa (error_absoluto, linea) por línea, calcula error medio
    # y conteo, filtra a las líneas de config["validacion"]["lineas_piloto"]
    # presentes, y calcula la diferencia relativa entre la de mayor y menor
    # error. Si no hay al menos dos líneas del piloto presentes, devuelve
    # diferencia_relativa=None y desempeno_comparable=None.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
