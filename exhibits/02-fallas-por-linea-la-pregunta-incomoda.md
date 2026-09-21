# Exhibit 2 — Fallas por línea: ¿más confiable, o menos reportada?

Fuente: `eventos_falla.csv` cruzado con `mantenimiento_predictivo.csv`.

## Fallas registradas por línea de producción

| Línea | N máquinas | Fallas registradas (90 días) | Fallas por máquina |
|---|---:|---:|---:|
| `linea_1` | 4 | **6** | 1.50 |
| `linea_2` | 5 | 9 | 1.80 |
| `linea_3` | 5 | 12 | 2.40 |
| `linea_4` | 6 | 11 | 1.83 |

## Fallas registradas por máquina individual (rango)

| Fallas por máquina en 90 días | N máquinas |
|---|---:|
| 1 falla | 7 máquinas |
| 2 fallas | 8 máquinas |
| 3 fallas | 5 máquinas |

## Lectura para el caso — la pregunta que este caso no responde por ti

`linea_1` tiene la tasa de fallas registradas más baja (1.50 por
máquina) frente a `linea_3` (2.40 por máquina). Hay **dos lecturas
igualmente plausibles** con esta sola tabla:

1. **Lectura técnica optimista:** `linea_1` (motores de inducción y CNC
   más nuevos) es genuinamente más confiable.
2. **Lectura organizacional incómoda:** `linea_1` es la línea con menos
   supervisión directa y donde el equipo de mantenimiento resuelve más
   problemas de forma informal (ajustes rápidos, "eso ya lo arreglé"),
   sin que cada intervención quede registrada como un evento de falla
   formal — de modo que el dato no dice "falla menos", dice
   "**se reporta menos**".

Ninguna de las dos lecturas se puede descartar solo con este archivo.
Es exactamente el tipo de ambigüedad que un Gerente de Planta debe
resolver hablando con el equipo de piso, no solo mirando el dashboard
— y es el corazón de la tensión organizacional del Acto I y el Acto IV
de este caso.
