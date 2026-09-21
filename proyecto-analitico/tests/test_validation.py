"""Pruebas de `manufactura.validation.checks`."""
from __future__ import annotations

import pandas as pd
import pytest

from manufactura.features.build_features import columnas_features
from manufactura.validation.checks import (
    auditar_correspondencia_fallas_reinicios,
    comparar_desempeno_por_linea,
    verificar_sin_leakage,
)


def test_verificar_sin_leakage_pasa_con_columnas_correctas(config):
    verificar_sin_leakage(columnas_features(config), config)  # no debe lanzar


@pytest.mark.parametrize("colada", ["tipo_falla_ventana", "falla", "horas_para_siguiente_falla", "machine_id"])
def test_verificar_sin_leakage_falla_por_columna_prohibida(colada, config):
    with pytest.raises(AssertionError, match="ANTI-LEAKAGE"):
        verificar_sin_leakage(columnas_features(config) + [colada], config)


def test_auditar_correspondencia_fallas_reinicios(df_lecturas, df_eventos):
    resultado = auditar_correspondencia_fallas_reinicios(df_lecturas, df_eventos)
    assert resultado["fallas_totales"] == len(df_eventos)
    assert resultado["correspondencia_1a1"]  # el fixture fuerza un reinicio exacto por falla


def test_comparar_desempeno_por_linea(config):
    error_absoluto = pd.Series([1.0, 1.2, 1.1, 5.0, 5.2, 4.8])
    lineas = pd.Series(["linea_1", "linea_1", "linea_1", "linea_3", "linea_3", "linea_3"])

    resultado = comparar_desempeno_por_linea(error_absoluto, lineas, config)
    assert resultado["diferencia_relativa"] > 0
    assert not resultado["desempeno_comparable"]  # linea_3 es ~4-5x peor que linea_1
