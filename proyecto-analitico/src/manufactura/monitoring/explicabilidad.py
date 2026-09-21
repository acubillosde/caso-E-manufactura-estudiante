"""Reporte de explicabilidad (SHAP) del modelo de vida útil restante (RUL).

El modelo es un `GradientBoostingRegressor` sobre cinco señales de
sensores; `shap.TreeExplainer` explica cada predicción como una suma de
contribuciones **en horas de vida útil restante**: una contribución
negativa acerca la falla estimada, una positiva la aleja.

Este módulo genera un reporte Markdown con:

1. Las señales que más pesan globalmente en la RUL estimada.
2. Las máquinas con menor RUL estimada (las más urgentes) y las "tres
   razones" de cada una -- un punto de partida para el jefe de
   mantenimiento, no una orden de intervención.
3. Un desglose **por línea de producción**: en qué señales se apoya el
   modelo en cada línea. El caso pregunta si `linea_1` "falla menos" o
   "reporta menos"; si el modelo se apoya en señales distintas en esa
   línea que en las demás, es una pista de que su historia de datos es
   distinta -- no una prueba.

Se conecta con `monitoring.drift`: ese módulo responde "¿cambiaron las
señales de los sensores?", este responde "¿en qué se apoya el modelo
vigente para estimar la RUL?".
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import shap

from manufactura.data.loader import cargar_eventos_falla, cargar_lecturas
from manufactura.features.build_features import (
    columnas_features,
    construir_matriz_rul,
    construir_tipo_falla_ventana,
)

RUTA_REPORTES = Path(__file__).resolve().parent.parent.parent.parent / "reportes"

NOMBRES_LEGIBLES = {
    "temperatura_c": "Temperatura (°C)",
    "vibracion_mm_s": "Vibración (mm/s)",
    "presion_bar": "Presión (bar)",
    "rpm": "Velocidad (RPM)",
    "horas_operacion_acumuladas": "Horas de operación acumuladas",
}


def _top_features_individuales(
    shap_row: np.ndarray, features: list[str], n: int = 3
) -> list[tuple[str, float]]:
    """Devuelve las `n` features con mayor |valor SHAP| de una fila, como (nombre, valor).

    Usa `np.argsort(-np.abs(shap_row))[:n]` para el orden.
    """
    # TODO: implementa según lo documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def generar_reporte(
    modelo,
    version_modelo: str,
    config: dict[str, Any],
    n_muestra: int = 200,
    n_casos_individuales: int = 3,
) -> Path:
    """Genera el reporte de explicabilidad en Markdown y lo guarda en `reportes/`.

    Explica las lecturas dentro de la ventana de degradación -- las
    únicas donde el RUL está definido.

    Pasos:
    1. `cargar_lecturas` + `cargar_eventos_falla`, luego
       `construir_tipo_falla_ventana` y `construir_matriz_rul` para
       obtener `X` (conserva el índice original de las lecturas: úsalo
       para recuperar `machine_id` y `linea_produccion` de cada fila).
       Nombres de señales con `columnas_features(config)`.
    2. Toma una muestra de `X` (`n_muestra`, `random_state=42`) y calcula
       los valores SHAP con `shap.TreeExplainer(modelo)`. Es un
       regresor: `valores` ya es 2D (muestras, features), en horas.
    3. Importancia global: media de `|valores|` por señal, descendente.
    4. `rul_predicha = modelo.predict(muestra)`; toma las
       `n_casos_individuales` lecturas con MENOR RUL estimada (las más
       urgentes).
    5. Arma el Markdown con tres secciones: "Señales que más pesan";
       "Máquinas con menor RUL estimada -- tres razones por lectura"
       (con `machine_id` y línea; negativo = acerca la falla, positivo =
       la aleja; si la RUL estimada es negativa -el regresor no está
       acotado a 0-, indícalo como falla inminente); y "En qué señal se apoya el modelo, por línea de
       producción" (media de |SHAP| agrupada por `linea_produccion`, la
       señal más influyente por línea y cuántas lecturas de la muestra
       cayeron en ella). Aclara que una señal distinta en una línea es
       una pista, no una prueba.
    6. Guarda en `RUTA_REPORTES / f"reporte_explicabilidad_{fecha}.md"`
       (fecha UTC `%Y-%m-%d`; crea `RUTA_REPORTES` si no existe) y
       devuelve la ruta.

    Returns
    -------
    La ruta (`Path`) del archivo Markdown generado.
    """
    # TODO: implementa los 6 pasos documentados arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
