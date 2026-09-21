"""Pruebas de `manufactura.features.build_features`."""
from __future__ import annotations

import pandas as pd
import pytest

from manufactura.features.build_features import (
    COLUMNAS_NO_FEATURE,
    calcular_umbral_adaptativo,
    columnas_features,
    construir_matriz_rul,
    construir_tipo_falla_ventana,
)


def test_construir_tipo_falla_ventana_marca_ventana_de_degradacion(df_lecturas, df_eventos, config):
    con_ventana = construir_tipo_falla_ventana(df_lecturas, df_eventos, config)
    assert con_ventana["tipo_falla_ventana"].notna().any()
    # Fuera de la ventana de 72h, no debe haber marca.
    assert con_ventana.loc[con_ventana["horas_para_siguiente_falla"].isna(), "tipo_falla_ventana"].isna().all()


def test_construir_matriz_rul_solo_incluye_ventana_de_degradacion(df_lecturas, config):
    X, y = construir_matriz_rul(df_lecturas, config)
    assert len(X) == len(y) == df_lecturas["horas_para_siguiente_falla"].notna().sum()
    assert X.isna().sum().sum() == 0


def test_ninguna_columna_prohibida_es_feature(config):
    assert not (COLUMNAS_NO_FEATURE & set(columnas_features(config)))


def test_calcular_umbral_adaptativo_detecta_degradacion(df_lecturas, df_eventos, config):
    con_ventana = construir_tipo_falla_ventana(df_lecturas, df_eventos, config)
    maquina = con_ventana[con_ventana["machine_id"] == "MAQ-001"]

    resultado = calcular_umbral_adaptativo(maquina, config)
    assert resultado["horas_en_ventana_real"] > 0
    assert resultado["detecciones_correctas"] > 0
