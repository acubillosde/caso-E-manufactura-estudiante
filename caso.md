# Cintra — Una historia de metal fatigado, señales tempranas y decisiones a tiempo

Caso narrativo extendido con dinámicas organizacionales y decisiones basadas en datos

*Caso E del curso · Sector: manufactura / mantenimiento predictivo vía sensores IoT*

> **Exhibits de este caso:** las cifras del Acto II y del plan analítico
> están extraídas directamente de
> `datasets-sinteticos/mantenimiento-predictivo-manufactura/mantenimiento_predictivo.csv`
> y `eventos_falla.csv`, documentadas en
> `exhibits/01-parque-de-maquinas-y-fallas.md`,
> `exhibits/02-fallas-por-linea-la-pregunta-incomoda.md`,
> `exhibits/03-senales-por-tipo-de-falla.md` y
> `exhibits/04-el-feedback-loop-roto.md`.

---

## Acto I — El origen: una promesa

Esteban Solano llevaba doce años como Gerente de Planta en Cintra
cuando aprobó, por fin, instrumentar las veinte máquinas de las cuatro
líneas de producción con sensores IoT. Estaba cansado de que el
mantenimiento por calendario tratara igual a una máquina nueva que a
una con quince años de desgaste. Contrató a Valentina Rueda, ingeniera
de datos con experiencia en series de tiempo industriales, para liderar
el análisis. Juntos lanzaron el programa en 2023 con una promesa
sencilla: *«Vamos a mantener cada máquina cuando lo necesite, no cuando
el calendario lo diga»*.

En el primer trimestre, el sistema pareció funcionar mejor de lo
esperado: `linea_1` casi no reportaba fallas. En el segundo trimestre,
cuando la gerencia corporativa pidió replicar "lo que estaba
funcionando en `linea_1`" a las demás líneas, Valentina hizo una
pregunta que nadie había hecho en voz alta: «¿`linea_1` falla menos, o
`linea_1` es la línea donde menos se está reportando lo que realmente
pasa?» Esteban no tenía una respuesta inmediata — y esa fue la primera
señal de que el problema podía no ser solo técnico.

### Escena 1 — El correo que detona el trimestre

**Asunto: «Falla en MAQ-011 (Línea 1): el modelo no alertó — pero
mantenimiento ya sabía que llevaba semanas con vibración anómala»**

El correo lo mandó el supervisor de turno de `linea_1`, después de que
un CNC (`MAQ-011`) fallara sin que el sistema de alertas dijera nada.
En la reunión de emergencia, un técnico de mantenimiento reveló algo
que cambió el tono de toda la conversación: «Yo sabía que esa máquina
vibraba raro desde hace como tres semanas. La ajusté un par de veces a
mano. Nunca pensé que había que reportarlo si no se había detenido».
Esteban llamó a Valentina esa misma tarde. «¿El modelo falló, o nunca
tuvo la información para no fallar?». Valentina no defendió el modelo
de inmediato: «Si nadie registró esas tres semanas de ajustes
informales, el modelo entrenó como si `MAQ-011` hubiera estado sana
hasta el día que falló. No es que el modelo se equivocara — es que le
dimos una historia incompleta».

## Acto II — El tablero político: métricas, egos y realidades

Sala de planta, miércoles 7:00 a.m. Esteban y el equipo de Producción a
un lado; Valentina y Datos al otro; al fondo, el jefe de mantenimiento
de turno y Finanzas de Planta, revisando el costo del último trimestre.

El tablero —reproducido en `exhibits/01-parque-de-maquinas-y-fallas.md`
y `exhibits/02-fallas-por-linea-la-pregunta-incomoda.md`— mostraba: 38
fallas registradas en 90 días sobre 20 máquinas; apenas 4.1% de las
lecturas dentro de una ventana de degradación detectable; y la
comparación que ya todos habían visto en el correo de la mañana:
`linea_1` con 1.50 fallas por máquina frente a 2.40 en `linea_3` — una
diferencia que podía significar máquinas más sanas, o simplemente menos
reportadas.

— «Llevamos un trimestre pensando que `linea_1` es nuestro caso de
éxito, y resulta que puede ser nuestro peor punto ciego», dijo el jefe
de mantenimiento. — «El modelo no puede aprender de una falla que nunca
se registró como falla», respondió Valentina. Finanzas de Planta cerró
la ronda: «Antes de pedir más presupuesto para sensores o para
modelos, necesito entender si el problema es que la tecnología no
alcanza, o que la gente no está reportando lo que ve». Esteban zanjó:
«Decisión el viernes. Y antes de eso, quiero saber si esto es un
problema técnico, uno organizacional, o los dos a la vez — porque la
solución no es la misma».

### Alternativas (y por qué duelen)

**SensIQ** — proveedor establecido de sensores y software de
mantenimiento predictivo, con presencia en la mitad de las plantas del
sector. Le duele a Cintra porque ofrece una solución "llave en mano"
que la gerencia corporativa podría preferir si concluye que el
problema es solo tecnológico — sin resolver, de fondo, el mismo vacío
de comunicación planta-datos que Cintra tiene hoy con cualquier
proveedor.

**MaquinasDelValle** — integrador que ofrece mantenimiento predictivo
"gratis" cuando se compra equipo nuevo. Le duele porque presiona a
Cintra a justificar por qué construir capacidad propia vale la pena
frente a algo que parece no costar nada, aunque ate a la planta a un
solo proveedor de equipos y no resuelva el problema de fondo del
feedback de planta.

**El mantenimiento preventivo por calendario** — el statu quo. Es el
competidor más difícil de desplazar: tiene el peso de la costumbre, y
—como reveló el incidente de `MAQ-011`— al menos era predecible en su
simplicidad, aunque ineficiente.

Cintra no podía competir en presupuesto con un proveedor establecido,
pero sí en **conocimiento específico de sus propias máquinas y su
propia gente** — si lograba, por fin, que ese conocimiento de planta
llegara a donde se construían los modelos.

## Acto III — Dos caminos, dos roles (el estudiante decide)

Este caso te invita a vivir la historia desde dos perspectivas
simultáneas que chocan y se complementan.

**Rol A — Gerente de Planta (Esteban):** debes decidir si el problema
detrás del incidente de `MAQ-011` es técnico, organizacional, o ambos;
sostener la confianza del equipo de piso en cualquier sistema nuevo; y
asignar el presupuesto del próximo trimestre entre tecnología y cambio
de proceso, sabiendo que la gerencia corporativa ya quiere replicar
"lo de `linea_1`" en las demás líneas.

**Rol B — Ingeniera de Datos (Valentina):** debes construir, en dos
sprints, evidencia de qué tan completo (o incompleto) es el registro de
fallas que alimenta cualquier modelo, diseñar un mecanismo para que el
conocimiento de campo del equipo de mantenimiento llegue a los datos de
entrenamiento, y evitar prometer una mejora de modelo que en realidad
depende de datos que hoy no existen.

### La fricción sana (y necesaria) entre Planta y Datos

El jefe de mantenimiento quiere que se reconozca que su equipo ya sabe
mucho de las máquinas — antes de que alguien les pida "reportar más" sin
explicarles para qué. Valentina quiere que ese conocimiento se
convierta en datos utilizables, no solo en anécdotas de pasillo.
Finanzas de Planta exige ver, en números, si el problema es de
tecnología o de proceso antes de aprobar cualquier gasto. Seguridad
Industrial (HSE) tiene interés en que cualquier cambio de proceso no
incremente el riesgo de que un técnico intervenga una máquina sin
seguir el protocolo de seguridad. La gerencia corporativa quiere una
frase simple: *«¿Por qué `linea_1` parece funcionar mejor, y podemos
replicarlo, o es un espejismo?»*

## Acto IV — El registro también tiene memoria: contexto y sesgo

El historial de fallas de Cintra contaba una historia que el tablero,
por sí solo, no explicaba (Exhibit 2). `linea_1` no necesariamente
tenía máquinas más sanas — tenía, según el propio equipo de
mantenimiento reconoció después del incidente, una cultura de
resolver problemas "sobre la marcha" sin reportarlos como eventos
formales, mientras que `linea_3` —con supervisión más estrecha— sí
documentaba cada intervención. El Exhibit 4 hizo evidente algo más
sutil: las 38 fallas registradas coinciden exactamente, una por una,
con un reinicio del contador de horas de operación — cada falla generó
una intervención formal — pero el dataset no dice nada sobre las
intervenciones informales que nunca llegaron a ser "falla". Un modelo
entrenado con este historial no está aprendiendo "qué hace que una
máquina falle" de forma neutral — está aprendiendo "qué hace que
`linea_3` reporte una falla", que no es exactamente lo mismo.

«Prioricemos con los datos, sí», dijo Esteban en el cierre del Acto II,
ya solo con Valentina en la sala, «pero si el modelo aprende que
`linea_1` es la línea sana solo porque ahí se reporta menos, vamos a
terminar invirtiendo menos justo donde el punto ciego es más grande».

## Acto V — Tres estrategias y sus consecuencias internas

El memo de alternativas llegó el jueves, como pidió Esteban. Elegir no
era solo un ejercicio técnico ni solo uno organizacional: exigía
decidir cuánto del problema de `MAQ-011` era arreglable con tecnología
y cuánto solo se resolvía cambiando cómo planta y datos se hablan entre
sí.

**A) Arreglar el pipeline de datos, sin cambiar la organización**
Mejorar la calidad y frecuencia de la ingesta de datos de sensores,
automatizar la detección de anomalías con los datos ya disponibles
(Exhibit 3), sin tocar el proceso de reporte de mantenimiento.
*Entrega:* pipeline más robusto y alertas más tempranas para las
fallas que sí quedan registradas.
*Implicación organizacional:* resuelve el problema técnico visible,
pero dado el hallazgo del Exhibit 4, **no resuelve el punto ciego real**
— el modelo seguirá sin ver las intervenciones informales del tipo que
causó el incidente de `MAQ-011`. Es la opción más rápida de justificar
ante la gerencia corporativa, pero probablemente no evite que se
repita el mismo tipo de incidente.

**B) Rediseñar el flujo de comunicación planta-datos, sin invertir en
más tecnología**
Crear un proceso simple y obligatorio para que el equipo de
mantenimiento registre cualquier ajuste o intervención informal —no
solo las fallas formales— en un formato que el equipo de datos pueda
usar, sin ningún cambio en la infraestructura de sensores o modelos
existente.
*Entrega:* un historial de eventos mucho más rico (near-misses,
ajustes preventivos informales), sin gasto adicional en tecnología.
*Implicación organizacional:* depende enteramente de que el equipo de
piso adopte el nuevo proceso — sin un rol dedicado a sostenerlo, tiende
a abandonarse en las primeras semanas de presión operativa; no mejora
por sí sola la capacidad técnica de detección temprana.

**C) Inversión combinada: pipeline mejorado + nuevo rol de "traductor"
planta-datos**
Mejorar el pipeline de datos (como en A) **y** crear un rol dedicado
—un ingeniero de confiabilidad que reporta tanto a Planta como a
Datos— responsable de traducir el conocimiento de campo del equipo de
mantenimiento en información estructurada que alimente el modelo, y de
traducir las alertas del modelo en acciones que el equipo de piso
entienda y confíe.
*Entrega:* la única de las tres opciones que ataca simultáneamente el
problema técnico (Exhibit 3) y el organizacional (Exhibit 4).
*Implicación organizacional:* mayor costo e inversión inicial que A o
B por separado; exige que la gerencia corporativa entienda que
replicar "lo de `linea_1`" sin este rol puede estar replicando un
punto ciego, no una mejor práctica.

## Dinámicas organizacionales: roles, incentivos y RACI

El boceto acordado para el piloto de 90 días, empezando por `linea_1` y
`linea_3` en paralelo (para comparar directamente ambas hipótesis del
Exhibit 2):

| Rol | Dueño de qué |
|---|---|
| Esteban — Gerente de Planta | Dueño del resultado de negocio: costo de mantenimiento y confiabilidad real (no solo reportada) de cada línea. |
| Valentina — Ingeniera de Datos | Dueña del método: calidad del pipeline, diseño de la métrica de detección temprana. |
| Jefe de Mantenimiento | Dueño de la adopción: que el equipo de piso reporte intervenciones informales, no solo fallas formales. |
| Finanzas de Planta | Dueña del ROI y de distinguir gasto en tecnología de gasto en proceso. |
| Seguridad Industrial (HSE) | Dueño del riesgo físico de cualquier cambio en el protocolo de intervención. |

**RACI del piloto (resumen):**

| Actividad | Responsable (R) | Aprobador (A) | Consultado (C) | Informado (I) |
|---|---|---|---|---|
| Recomendar estrategia A/B/C | Valentina (Datos) | Esteban (Planta) | Jefe de Mantenimiento, Finanzas | HSE |
| Diseñar el protocolo de reporte de intervenciones informales | Jefe de Mantenimiento + Valentina | Esteban | HSE | Finanzas |
| Definir el rol de "traductor" planta-datos (si se elige C) | Esteban | Esteban | Valentina, Jefe de Mantenimiento | Finanzas |
| Monitoreo y validación de que `linea_1` vs. `linea_3` se comparan de forma justa | Valentina | Esteban | Jefe de Mantenimiento | Finanzas, HSE |

A diferencia de un caso donde el problema es puramente técnico, aquí el
Jefe de Mantenimiento es **Responsable** directo de una actividad
central del piloto — sin su adopción del nuevo protocolo de reporte,
ninguna de las tres estrategias produce mejor evidencia que la que ya
existe hoy.

## Cultura: seguridad psicológica y reporte de intervenciones informales

Esteban instauró una regla el mismo día del incidente de `MAQ-011`:
*«Nadie va a ser señalado por no haber reportado un ajuste informal
antes de hoy — pero desde hoy, reportarlo es parte del trabajo, no un
paso extra que se salta bajo presión»*. Cintra sostiene, además de la
revisión semanal de incidentes de seguridad ya existente por cultura de
HSE, una **revisión quincenal de "casi-fallas"** —intervenciones
informales que el nuevo protocolo captura— donde Datos y Mantenimiento
revisan juntos si esas señales habrían sido detectables a tiempo.

## Microescenas: correos, chats y notas internas

— **Chat de un técnico de mantenimiento:** «Llevo diez años acá.
Cuando algo suena raro, lo ajusto. Nunca nadie me pidió que lo
anotara en ningún lado, y la verdad no sabía que eso le serviría a
alguien más».

— **Correo de Finanzas de Planta:** «Antes de aprobar la inversión
combinada (Estrategia C), necesito ver cuánto cuesta el nuevo rol de
traductor planta-datos frente al costo de un incidente como el de
`MAQ-011` si se repite en una máquina crítica. Adjunto el costo
estimado de la última parada no programada como referencia».

— **Nota de Seguridad Industrial (HSE):** «Cualquier cambio en el
protocolo de intervención debe seguir garantizando que un técnico no
intervenga una máquina en caliente sin las medidas de seguridad
actuales — un mejor reporte de datos no puede convertirse en una
excusa para intervenir más rápido y con menos cuidado».

— **Nota de la gerencia corporativa:** «Queremos replicar el modelo de
`linea_1` en las demás líneas este semestre. Necesitamos saber si eso
es una buena idea antes de anunciarlo en el próximo reporte a la
junta».

## Plan analítico técnico (rol de Datos): dos sprints

**Sprint 1 (2 semanas): diagnóstico de la calidad del dato de falla +
baseline técnico**
- *EDA:* ventanas de degradación por `tipo_maquina` (Exhibit 1); fallas
  por línea y por máquina, documentando explícitamente la ambigüedad
  del Exhibit 2 (¿confiabilidad real o subregistro?); comportamiento de
  cada señal (`temperatura_c`, `vibracion_mm_s`, `presion_bar`, `rpm`)
  por `tipo_falla` (Exhibit 3).
- *Auditoría de completitud del feedback:* verificar la correspondencia
  exacta entre fallas y reinicios de `horas_operacion_acumuladas`
  (Exhibit 4) y documentar, por línea, qué proporción de la operación
  del equipo de mantenimiento queda fuera de cualquier registro
  estructurado.
- *Modelo:* umbrales adaptativos por `tipo_maquina` como baseline
  (Estrategia A), calibrados solo con los datos disponibles —
  documentando explícitamente sus límites dado el Exhibit 4.
- *Entrega:* reporte para Esteban que separe, con evidencia, "esto lo
  arregla el pipeline" de "esto solo lo arregla un cambio de proceso".

**Sprint 2 (3 semanas): diseño del protocolo de retroalimentación +
validación del rol de traductor**
- *Diseño de datos, no solo de modelo:* especificar el esquema
  estructurado que el equipo de mantenimiento usaría para registrar
  intervenciones informales (tipo de ajuste, señal que la motivó, si se
  documentó a tiempo o después del hecho) — el entregable técnico más
  importante de este sprint no es un modelo, es un formulario bien
  diseñado.
- *Modelo:* regresión sobre `horas_para_siguiente_falla` (RUL) usando
  las señales del Exhibit 3, con validación explícita de si el nuevo
  registro de intervenciones informales (piloto en `linea_1`) mejora la
  detección temprana frente al histórico incompleto.
- *Política anti-leakage:* `tipo_falla` solo se conoce en el momento
  exacto de la falla — no puede usarse como feature de entrada para
  predecir la falla misma.
- *Comparación justa entre líneas:* evaluar el desempeño del modelo por
  separado en `linea_1` y `linea_3` durante el piloto, para responder
  con evidencia la pregunta del Exhibit 2.
- *Entrega:* tablero técnico (detección temprana, falsas alarmas, por
  línea) + el protocolo de reporte validado con el equipo de
  mantenimiento, listo para la decisión de escalar a las demás líneas.

## Tu decisión (doble): negocio y técnica

**Como Gerente de Planta:** elige la estrategia A/B/C, decide si
replicar "lo de `linea_1`" a las demás líneas ahora o esperar los
resultados del piloto comparativo, y redacta el mensaje que se lleva a
la gerencia corporativa explicando por qué.

**Como Ingeniera de Datos:** selecciona el baseline frente al modelo de
detección temprana según la evidencia del Sprint 1, diseña el
protocolo de reporte de intervenciones informales del Sprint 2, y
define cómo se va a medir si ese protocolo realmente mejora la calidad
del dato de entrenamiento, no solo si "se está usando".

## Epílogo — dos futuros probables

**A) Convergencia:** la Estrategia C se implementa en `linea_1` y
`linea_3` en paralelo; el nuevo protocolo de reporte revela que
`linea_1` sí tenía intervenciones informales no registradas,
comparables en frecuencia a las fallas formales de `linea_3`; con el
nuevo dato, el modelo mejora su detección temprana de forma verificable
en ambas líneas, y la gerencia corporativa aprueba escalar la
Estrategia C —pipeline y traductor— a las cuatro líneas, no solo
replicar `linea_1` a ciegas.

**B) Disonancia:** se elige solo la Estrategia A (arreglar el pipeline
sin cambiar la organización); el modelo mejora de forma medible sobre
los datos históricos disponibles — pero tres meses después, otro
incidente como el de `MAQ-011` ocurre en `linea_2`, porque el equipo de
mantenimiento nunca cambió su forma de reportar. El pipeline funcionó
exactamente como se diseñó; el problema que causó el incidente nunca
estuvo ahí. Se activa una revisión que añade el componente
organizacional de la Estrategia B al pipeline ya mejorado, y se
redefine el RACI para que el Jefe de Mantenimiento participe desde el
diseño de cualquier futura mejora técnica, no solo en su adopción
final.

## Material para clase (trabajo en equipo)

**Equipo 1 (Gerencia de Planta):** redacta el mensaje que Esteban
presenta a la gerencia corporativa explicando si se debe replicar "lo
de `linea_1`" de inmediato o esperar el piloto comparativo, con
justificación basada en el Exhibit 2.

**Equipo 2 (Datos):** presenta el diagnóstico de completitud del dato
de falla (Exhibits 1, 3 y 4) y el diseño del protocolo de reporte de
intervenciones informales.

**Equipo 3 (Finanzas):** construye la sensibilidad de costo entre las
tres estrategias, incluyendo el costo estimado de un incidente como el
de `MAQ-011` si se repite en una máquina crítica.

**Equipo 4 (Mantenimiento/Planta):** define, desde la perspectiva del
equipo de piso, qué necesitaría el protocolo de reporte para que
realmente se use bajo presión operativa, y qué papel jugaría un
"traductor" planta-datos en su trabajo diario.

## Guía de evaluación

1. Coherencia entre la decisión de negocio (estrategia elegida, ritmo
   de réplica a otras líneas) y la evidencia técnica que la respalda,
   citando los exhibits correspondientes.
2. Manejo del riesgo (sesgo de subregistro por línea, leakage de
   `tipo_falla`) y realismo sobre qué puede resolver la tecnología
   sola frente a qué requiere cambio organizacional.
3. Diseño del piloto: métricas de detección temprana, protocolo de
   retroalimentación planta-datos, y criterio explícito de cuándo
   escalar a otras líneas.
4. Narrativa: ¿puede un técnico de mantenimiento entender por qué
   ahora se le pide reportar algo que antes nadie le pidió, y confiar
   en que sirve para algo?
