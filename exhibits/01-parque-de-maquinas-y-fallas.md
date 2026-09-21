# Exhibit 1 — El parque de máquinas y las fallas registradas (Acto II)

Fuente: `datasets-sinteticos/mantenimiento-predictivo-manufactura/mantenimiento_predictivo.csv`
y `eventos_falla.csv` (20 máquinas, 4 líneas, 90 días de lecturas
horarias — 43,200 filas). Cifras calculadas directamente sobre los
CSV.

## El parque de máquinas

| Línea | Tipos de máquina | N máquinas |
|---|---|---:|
| `linea_1` | `cnc` (2), `motor_induccion` (2) | 4 |
| `linea_2` | `cnc` (2), `compresor` (2), `motor_induccion` (1) | 5 |
| `linea_3` | `bomba_centrifuga` (1), `cnc` (2), `compresor` (2) | 5 |
| `linea_4` | `bomba_centrifuga` (2), `compresor` (1), `motor_induccion` (3) | 6 |

## Fallas totales y su tipo

| Métrica | Valor |
|---|---:|
| Fallas totales registradas en 90 días | **38** |
| Filas dentro de la ventana de degradación (24–72h previas a una falla) | 1,777 de 43,200 (**4.1%**) |

| `tipo_falla` | N ocurrencias |
|---|---:|
| `desalineacion` | 11 |
| `desgaste_rodamiento` | 10 |
| `fuga_presion` | 9 |
| `sobrecalentamiento` | 8 |

## Lectura para el caso

- 38 fallas en 43,200 lecturas horarias es una señal extremadamente
  rara (0.09% de las filas). El 95.9% restante de los datos es
  "máquina sana" — un desbalance típico de mantenimiento predictivo que
  obliga a decidir cómo reformular el problema (ventanas etiquetadas,
  no solo clasificación fila por fila).
- Con apenas 38 eventos de verdad terreno en total, **cada falla que
  no se registra correctamente pesa mucho más** que en un dataset con
  miles de eventos — un solo evento de falla sin buen registro puede
  cambiar el desempeño medido de un modelo. Esto es el trasfondo
  cuantitativo de por qué la calidad del *feedback* desde planta hacia
  datos es tan crítica en este caso (ver Exhibit 2 y Exhibit 4).
