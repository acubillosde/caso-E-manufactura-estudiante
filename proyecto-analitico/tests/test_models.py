"""Pruebas de `manufactura.models.train`/`predict` -- sin bodega ni servidor MLflow real."""
from __future__ import annotations

import pytest

from manufactura.features.build_features import columnas_features
from manufactura.models.predict import predecir
from manufactura.models.train import entrenar


@pytest.fixture(autouse=True)
def _mockear_carga_de_datos(monkeypatch, df_lecturas, df_eventos):
    monkeypatch.setattr("manufactura.models.train.cargar_lecturas", lambda config, engine=None: df_lecturas)
    monkeypatch.setattr("manufactura.models.train.cargar_eventos_falla", lambda config, engine=None: df_eventos)


@pytest.fixture
def tracking_uri_local(tmp_path):
    return f"sqlite:///{tmp_path / 'mlflow.db'}"


def test_entrenar_produce_metricas_por_linea(config, tracking_uri_local):
    resumen = entrenar(config, tracking_uri=tracking_uri_local)
    assert resumen["error_absoluto_medio_horas"] >= 0
    assert "linea_1" in resumen["comparacion_por_linea"] or "linea_3" in resumen["comparacion_por_linea"]


def test_predecir(df_lecturas, config):
    from sklearn.ensemble import GradientBoostingRegressor
    from manufactura.features.build_features import construir_matriz_rul

    X, y = construir_matriz_rul(df_lecturas, config)
    modelo = GradientBoostingRegressor(random_state=42).fit(X, y)

    resultado = predecir(modelo, df_lecturas, config)
    assert len(resultado) == len(df_lecturas)
    assert "horas_para_siguiente_falla_predicho" in resultado.columns
