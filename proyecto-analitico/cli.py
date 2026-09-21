"""CLI del proyecto analítico del Caso E -- el mismo punto de entrada que usa el DAG.

Uso:
    pip install -e .
    python cli.py cargar
    python cli.py entrenar --registrar
    python cli.py validar
    python cli.py monitorear-drift
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer

from manufactura.config import RUTA_CONFIG_DEFAULT, cargar_config
from manufactura.data.loader import cargar_eventos_falla, cargar_lecturas
from manufactura.features.build_features import columnas_features, construir_matriz_rul, construir_tipo_falla_ventana
from manufactura.models.train import entrenar as entrenar_modelo, entrenar_modelo_base
from manufactura.monitoring.drift import evaluar_drift, guardar_reporte_html, particionar_referencia_actual
from manufactura.validation.checks import (
    auditar_correspondencia_fallas_reinicios,
    comparar_desempeno_por_linea,
    verificar_sin_leakage,
)

app = typer.Typer(help=__doc__)


@app.command()
def cargar(config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config")) -> None:
    """Lee `curated_manufactura.{lecturas_features,eventos_falla}` y muestra un resumen."""
    config = cargar_config(config_path)
    lecturas = cargar_lecturas(config)
    eventos = cargar_eventos_falla(config)
    typer.echo(f"{len(lecturas)} lecturas de sensores, {len(eventos)} eventos de falla")
    typer.echo(f"Máquinas: {lecturas['machine_id'].nunique()}, líneas: {sorted(lecturas['linea_produccion'].unique())}")


@app.command()
def entrenar(
    tracking_uri: Optional[str] = typer.Option(None),
    registrar: bool = typer.Option(False),
    config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config"),
) -> dict:
    """Entrena el modelo de RUL y lo loguea en MLflow."""
    config = cargar_config(config_path)
    resumen = entrenar_modelo(config, tracking_uri=tracking_uri, registrar=registrar)
    typer.echo(resumen)
    return resumen


@app.command()
def validar(config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config")) -> dict:
    """Corre los tres chequeos de `validation.checks`."""
    config = cargar_config(config_path)
    verificar_sin_leakage(columnas_features(config), config)
    typer.echo("OK: sin variables de fuga en las features del modelo de RUL.")

    lecturas = cargar_lecturas(config)
    eventos = cargar_eventos_falla(config)
    resultado_auditoria = auditar_correspondencia_fallas_reinicios(lecturas, eventos)
    typer.echo(f"Auditoría de completitud del feedback: {resultado_auditoria}")

    lecturas_con_ventana = construir_tipo_falla_ventana(lecturas, eventos, config)
    X, y = construir_matriz_rul(lecturas_con_ventana, config)
    lineas = lecturas_con_ventana.dropna(subset=["horas_para_siguiente_falla"])["linea_produccion"]

    modelo = entrenar_modelo_base(X, y, config)
    error_absoluto = (modelo.predict(X) - y).abs()

    resultado_lineas = comparar_desempeno_por_linea(error_absoluto, lineas, config)
    typer.echo(f"Comparación por línea: {resultado_lineas['comparacion']}")
    typer.echo(f"Diferencia relativa entre líneas del piloto: {resultado_lineas['diferencia_relativa']}")

    resultado = {
        "correspondencia_fallas_reinicios": resultado_auditoria["correspondencia_1a1"],
        "desempeno_comparable_entre_lineas": resultado_lineas["desempeno_comparable"],
    }
    typer.echo(f"Validación completa: {resultado}")
    return resultado


@app.command("monitorear-drift")
def monitorear_drift(
    guardar_html: Optional[Path] = typer.Option(None),
    config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config"),
) -> dict:
    """Corre Evidently sobre una partición temporal 50/50 de las lecturas."""
    config = cargar_config(config_path)
    lecturas = cargar_lecturas(config)
    df_referencia, df_actual = particionar_referencia_actual(lecturas)

    resultado = evaluar_drift(df_referencia, df_actual, config)
    if guardar_html:
        ruta = guardar_reporte_html(resultado["reporte"], guardar_html)
        typer.echo(f"Reporte guardado en {ruta}")

    resumen = {
        "share_of_drifted_columns": resultado["share_of_drifted_columns"],
        "dataset_drift_detectado": resultado["dataset_drift_detectado"],
        "alerta_disparada": resultado["alerta_disparada"],
    }
    typer.echo(resumen)
    return resumen


if __name__ == "__main__":
    app()
