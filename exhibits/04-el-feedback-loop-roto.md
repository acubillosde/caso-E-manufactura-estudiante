# Exhibit 4 — La evidencia concreta del feedback loop roto

Fuente: `mantenimiento_predictivo.csv`, comparando `machine_id` y
`timestamp` de cada evento de falla contra los reinicios de la columna
`horas_operacion_acumuladas`.

## Lo que el dataset sí registra

| Hallazgo | Valor |
|---|---:|
| Fallas totales | 38 |
| Reinicios de `horas_operacion_acumuladas` detectados | **38** |
| Correspondencia falla ↔ reinicio | **100% (1 a 1)** |

Cada vez que ocurre una falla, hay una intervención de mantenimiento —
eso es exactamente lo que se esperaría: alguien fue, corrigió la
máquina, y el contador de horas de operación se reinició.

## Lo que el dataset NO registra

- **Qué se hizo exactamente** en cada intervención correctiva (¿se
  cambió una pieza? ¿se ajustó algo temporalmente? ¿se documentó la
  causa raíz?).
- **Si el diagnóstico de campo del equipo de mantenimiento coincidió**
  con el `tipo_falla` que las señales de sensor habrían sugerido
  (Exhibit 3).
- **Ningún evento de "casi-falla"** — una intervención informal que
  evitó una falla formal, pero que dejó exactamente el mismo tipo de
  señal de advertencia en los sensores sin que nadie la etiquetara
  como tal.

## Lectura para el caso

El dataset documenta el momento exacto y el tipo de cada una de las 38
fallas — eso ya es más de lo que muchas plantas reales logran
consolidar. Pero no documenta nada de lo que pasó *entre* el momento en
que un sensor empezó a mostrar una señal anómala y el momento en que la
falla se registró formalmente. Si el equipo de mantenimiento resuelve
informalmente un problema detectado a tiempo por un técnico
experimentado —sin que quede registrado como "falla" ni como "alerta
atendida"— ese conocimiento nunca llega al equipo de datos, y el modelo
entrenado solo con estas 38 fallas nunca aprende de esa intervención
exitosa. **Esta es la base cuantitativa y estructural del "feedback
loop roto"** que dispara la tensión central del caso: no es que el
pipeline de datos esté mal construido — es que hay un tipo de
información (el conocimiento de campo del equipo de mantenimiento) que
ningún pipeline técnico, por sí solo, puede capturar si nadie diseña
explícitamente cómo debe fluir esa información desde planta hacia
datos.
