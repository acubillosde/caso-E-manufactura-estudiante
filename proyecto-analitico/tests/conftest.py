"""Fixtures compartidas: config real + DataFrames sintéticos con la forma exacta
de `curated_manufactura.{lecturas_features,eventos_falla}`."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from manufactura.config import cargar_config

MAQUINAS = ["MAQ-001", "MAQ-002", "MAQ-003", "MAQ-004"]
LINEAS = {"MAQ-001": "linea_1", "MAQ-002": "linea_1", "MAQ-003": "linea_3", "MAQ-004": "linea_3"}
TIPOS_FALLA = ["sobrecalentamiento", "desgaste_rodamiento"]


@pytest.fixture
def config():
    return cargar_config()


@pytest.fixture
def df_lecturas_y_eventos():
    rng = np.random.default_rng(5)
    horas = pd.date_range("2024-01-01", periods=24 * 30, freq="h")

    filas = []
    eventos = []
    for maquina in MAQUINAS:
        horas_op = 0.0
        proxima_falla_idx = rng.integers(200, len(horas) - 50)
        tipo_falla = rng.choice(TIPOS_FALLA)
        fecha_falla = horas[proxima_falla_idx]
        eventos.append(
            {"machine_id": maquina, "timestamp": fecha_falla, "tipo_maquina": "bomba", "tipo_falla": tipo_falla}
        )

        for i, ts in enumerate(horas):
            horas_hasta_falla = (fecha_falla - ts).total_seconds() / 3600
            en_degradacion = 0 <= horas_hasta_falla <= 72
            vibracion = rng.normal(2.0, 0.2) + (2.0 if en_degradacion else 0.0)
            horas_op += 1
            if i == proxima_falla_idx:
                horas_op = 0.0  # reinicio tras la intervención

            filas.append(
                {
                    "timestamp": ts,
                    "machine_id": maquina,
                    "tipo_maquina": "bomba",
                    "linea_produccion": LINEAS[maquina],
                    "temperatura_c": rng.normal(65, 3),
                    "vibracion_mm_s": vibracion,
                    "presion_bar": rng.normal(5, 0.3),
                    "rpm": rng.normal(1500, 50),
                    "horas_operacion_acumuladas": horas_op,
                    "falla": 1 if i == proxima_falla_idx else 0,
                    "horas_para_siguiente_falla": horas_hasta_falla if en_degradacion else np.nan,
                }
            )

    return pd.DataFrame(filas), pd.DataFrame(eventos)


@pytest.fixture
def df_lecturas(df_lecturas_y_eventos):
    return df_lecturas_y_eventos[0]


@pytest.fixture
def df_eventos(df_lecturas_y_eventos):
    return df_lecturas_y_eventos[1]
