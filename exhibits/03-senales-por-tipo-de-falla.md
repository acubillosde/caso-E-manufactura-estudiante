# Exhibit 3 — Qué señal se mueve antes de cada tipo de falla (insumo del Sprint 1)

Fuente: `mantenimiento_predictivo.csv`. Se comparó el promedio de cada
señal en la ventana de degradación (24–72h previas a la falla) contra
el promedio "sano" (`baseline`) de las mismas máquinas que
eventualmente sufrieron ese tipo de falla.

| `tipo_falla` | Temperatura (°C) base → ventana | Vibración (mm/s) base → ventana | Presión (bar) base → ventana |
|---|---:|---:|---:|
| `sobrecalentamiento` | 61.9 → **68.2** (+6.3) | 1.78 → 2.15 (+0.37) | 5.63 → 5.41 |
| `desgaste_rodamiento` | 63.0 → 61.5 | 1.81 → **2.71** (+0.90) | 4.98 → 5.29 |
| `desalineacion` | 66.2 → 64.9 | 1.97 → **2.72** (+0.75) | 3.23 → 3.17 |
| `fuga_presion` | 67.5 → 65.9 | 2.08 → 2.25 | 4.24 → **3.73** (−0.51) |

## Lectura para el caso

- **La vibración sube antes de casi cualquier tipo de falla** —es la
  señal más universal de alerta temprana, consistente con lo que
  describe el diccionario de datos del dataset.
- **La temperatura solo se dispara de forma clara antes de
  `sobrecalentamiento`** — usarla como alerta genérica para todos los
  tipos de falla generaría muchas falsas alarmas.
- **La presión cae de forma clara solo antes de `fuga_presion`** — una
  señal específica, no genérica.
- Estos promedios mezclan máquinas de distinto `tipo_maquina`
  (compresor, CNC, motor de inducción, bomba centrífuga), cada una con
  un rango normal de operación distinto. Un modelo real no debería
  comparar valores crudos entre tipos de máquina sin normalizar primero
  por la línea base de cada equipo — una máquina puede estar en
  ventana de degradación con una vibración de 3.0 mm/s mientras que
  para otra ese mismo valor es completamente normal.
