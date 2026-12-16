# Preguntas abiertas

- J39: `smoke.py` reasigna `default_rng` en cada `run` sin restaurar el valor original. Las llamadas afectadas comparten el generador y consumen su estado secuencialmente. Queda por comprobar el riesgo de dependencia del orden y de reproducibilidad, el alcance del efecto, el aislamiento del RNG y la restauración del estado original.

## Pendientes vigentes desde la jornada 32 · V3.1

- **Criterios de fidelidad de FedBalancer en J59.** Verificar pérdidas individuales, índices y antigüedad; reproducir cuotas OT/UT, redondeo y escasez con estratos vacíos y empates de pérdida. Contrastar igualdad en el plazo, primer máximo de DDL-E, límites de los ratios y aceptación de épocas parciales. Contabilizar inferencia, cómputo, comunicación y descarte en el reloj común. La [ficha J35](notes/semana7/semana_07_dia_05.md) recoge los casos de contraste.

- **Criterio obligatorio de aceptación de FedNova en J54.** Con los mismos pesos y desplazamientos, la implementación deberá reproducir la actualización original con pasos locales desiguales: 9.872 y 4.971 en los [dos ejercicios de referencia](notes/semana7/semana_07_dia_04.md). Una prueba limitada a SGD con idéntico número de pasos positivos, pesos activos de suma uno y escala igual a los pasos comunes oculta la discrepancia: $c_i=p_i$ y el divisor adicional de Flower vale uno.

- **FedNova en J54.** ¿Qué componente admite reutilización fiel y atribuida en Windows/CPU dentro de tres horas? Contrastar el contador de pasos de SGDClassifier por clasificador y los pesos de activos con el objetivo declarado antes de comparar MEC+FedAvg y MEC+FedNova con planificación idéntica. [Estudio J34](notes/semana7/semana_07_dia_04.md).

- **Fidelidad de Oort e integración.** ¿Cómo documentar el efecto de las pérdidas medias normalizadas, el denominador y orden del bono, el corte por posiciones y el *pacer* multiplicativo sobre la selección? ¿Cómo distinguir preseleccionados, registrados en el historial y participantes con carga positiva, y comprobar en cada ronda las cantidades solicitada, ajustada, asignada y ejecutada por clase? [Contraste de J33](notes/semana7/semana_07_dia_03.md).

- **Integración de MEC y ECMTC.** Para el caso inviable de 8 tareas y plazo de 5 s, ECMTC devolvió `([0, 0], inf, inf)` sin excepción. ¿Cómo registrar la inviabilidad y verificar costes finitos, suma, cargas y plazo antes de consumir el vector? Preservar el distinto orden de los costes de MEC y ECMTC y verificar los desempates numéricos al trabajar con perfiles estimados. [Contraste ejecutado en J32](notes/semana7/ecmtc.md).

- **Tutor.** ¿Qué escenarios experimentales propondrá el tutor? ¿Confirma un diseño exclusivamente síncrono y un presupuesto temporal global $T$? ¿Qué plazo por ronda aplica, si procede?
- **Métodos y memoria.** ¿Qué métodos entrarán en la comparación definitiva tras las pruebas de fidelidad, licencia y coste de FedNova y FedBalancer? ¿Cómo se reestructurará el índice de la memoria y cuál será su versión definitiva?
- **Protocolo.** ¿Cómo se fijarán el horizonte, el reloj virtual y su calibración? Quedan por definir la medición del tiempo físico y de CPU, los costes incluidos, las particiones, las semillas emparejadas y los criterios de comparación.
- **Piloto.** Falta reproducir la traza, cotejar durante la integración y validación el coste interno de Oort adaptado con el reloj común, en particular el uso del mismo ancho de banda numérico como bits/s y bytes/s y validar el alcance científico de la comparación. Véanse el [alcance vigente](scope.md) y la [nota técnica](notes/semana7/semana_07_dia_01.md).

## Historial de preguntas anteriores a V3.0

- ¿En qué condiciones una agregación con pasos locales desiguales introduce sesgos de objetivo o convergencia?
- ¿Qué resuelve exactamente FedNova, y qué problemas quedan fuera de sus supuestos?
- ¿Cómo medir de forma justa coste real de CPU frente al tiempo virtual de una federación síncrona?
- ¿Qué tamaños de dataset/modelo y número de clientes caben en Ryzen 3 3100 con 16 GB RAM?
- ¿Existe una contribución mínima que no replique variantes publicadas?
- ¿Qué protocolo y conjunto mínimo de baselines aprobará el tutor?

## Preguntas para José María — envío previsto el lunes 30/11/2026

**Destinatario:** José María Moyano Murillo (`jmoyano1@us.es`).

**Estado actualizado a 30/11/2026:** preparadas durante el día 4; el último estado documentado era **no enviadas ni respondidas**. El envío estaba previsto para el lunes 30/11/2026, pero no consta su realización ni respuesta en el repositorio. Estas preguntas no deben tratarse como decisiones del tutor.

1. **Delimitación del problema.** ¿Conviene estudiar específicamente clientes que ejecutan diferentes cantidades de pasos locales dentro de una misma ronda síncrona, manteniendo inicialmente controladas las demás fuentes de heterogeneidad?
2. **Métodos de referencia.** ¿Considera adecuado empezar revisando FedAvg, FedProx y FedNova, o recomienda otros métodos de agregación más relevantes para este escenario?
3. **Contribución científica.** ¿Sería suficiente una evaluación experimental sistemática que identifique condiciones en las que los métodos existentes funcionan mejor o peor, o espera necesariamente una modificación algorítmica justificada?
4. **Diseño experimental.** ¿Sería razonable comenzar con datos IID y después incorporar distribuciones non-IID para estudiar por separado los efectos del trabajo local desigual y de la heterogeneidad estadística?
5. **Medición de eficiencia.** Si los experimentos se ejecutan mediante simulación en una única máquina, ¿considera válido utilizar un modelo de tiempo simulado para representar clientes con distintas velocidades computacionales, distinguiéndolo del tiempo físico medido?

**Prioridad de la consulta:** 1, 2 y 3 fijan el alcance y la naturaleza del TFG; 4 y 5 determinan opciones metodológicas.

**Seguimiento actualizado al día 21:** el estudiante confirma el envío del seguimiento el **07/12/2026**. No se ha consultado el mensaje ni se acredita que reproduzca literalmente las cinco preguntas; siguen siendo la referencia preparada. Respuesta y validación pendientes. El envío previsto para el 30/11 conserva su estado histórico; próximo seguimiento previsto 21/12/2026, sin reunión confirmada.

## Cuestiones técnicas para la revisión bibliográfica y el diseño

- **FedNova:** ¿qué problema y objetivo de optimización aborda exactamente en su artículo original? ¿Qué supuestos utiliza y qué limitaciones presenta? No inferirlo solo por el nombre del método.
- **Pasos/épocas:** ¿cómo se define una cantidad comparable de trabajo cuando los clientes difieren en número de muestras y tamaño del minibatch?
- **Aislamiento de variables:** ¿qué factores deben mantenerse constantes al analizar por separado pasos desiguales, velocidad de hardware, *quantity skew*, datos non-IID y comunicaciones?
- **Agregación:** ¿en qué escenarios se modifica el comportamiento de FedAvg al cambiar pasos locales y cuándo, si procede, aparecen sesgos de optimización?
- **Convergencia:** ¿qué criterio de parada, presupuestos de cómputo y métricas permiten comparar métodos de manera justa?
- **Tiempo virtual:** ¿qué parámetros cuantifican velocidad y comunicación de cada cliente? ¿Cómo se contrastará la plausibilidad del simulador y se hará un análisis de sensibilidad?
- **Reproducibilidad:** ¿qué semillas, particiones, configuraciones y registros harán replicables los resultados en CPU?
- **Factibilidad:** ¿qué número de clientes, datasets y modelos es viable antes de comprometer un protocolo definitivo?
- **Contribución mínima:** ¿qué resultados negativos, caracterizaciones de regímenes o modificaciones no triviales están aún abiertos y no reproducen trabajos previos?

## Seguimiento de respuestas del tutor

| Fecha de respuesta | Pregunta | Respuesta o indicación verificable | Consecuencia para el proyecto | Estado |
|---|---|---|---|---|
| Pendiente | 1–5 | Sin respuesta registrada | No cambiar el alcance por ahora | Abierto |

**Documentos vinculados:** `research/scope.md`, `research/decisions.md`, `research/notes/semana1/2026-11-26-fedavg.md`, `research/notes/semana1/2026-11-27-consolidacion-semana1.md`.

## Seguimiento tras la semana 2 — 30/11/2026

La siguiente distinción refleja avances documentales, no acredita aprendizaje personal completado ni respuestas del tutor.

| Tema | Qué está documentado | Qué queda abierto |
|---|---|---|
| Objetivo y participación | Diferencia entre pesos globales y pesos de agregación de participantes. | ¿Qué política de selección y aceptación permite una comparación justa y cómo se tratará su posible sesgo? |
| Pasos y épocas | Relación con tamaño de datos, minibatch y último lote, bajo una actualización por lote. | ¿Qué unidad y presupuesto se fijarán para comparar métodos, y qué registros medirán el trabajo real? |
| Deriva e inconsistencia | Ejemplos cuadráticos y distinción entre aproximación por gradientes iniciales y dinámica exacta. | ¿Qué supuestos y límites establecen los artículos originales de FedAvg, SCAFFOLD y FedNova, y qué queda fuera de ellos? |
| Tiempo y calidad | Modelos idealizados de ronda y distinción entre tiempo de pared, CPU y virtual; primer alcance de un umbral común. | ¿Cómo calibrar velocidades y comunicación, definir costes y umbrales y tratar casos que no alcancen la calidad dentro del presupuesto? |
| Aislamiento de factores | Matriz propuesta IID aproximado/non-IID × trabajo igual/desigual. | ¿Qué controles y particiones se aprobarán, y cómo separar velocidad heterogénea con trabajo igual del trabajo desigual? |

**Fuente:** `research/notes/semana2/semana_02_dia_05.md`, §§3–10, con trazabilidad a los días 1–4. FedNova y SCAFFOLD solo tienen lectura introductoria documentada; la lectura detallada de estos y de FedAvg sigue pendiente. La matriz de literatura aún no contiene fichas. Continúan abiertas la contribución mínima, la factibilidad CPU y todas las decisiones experimentales; no se deduce una propuesta original de los ejercicios.

## Consolidación de cuestiones al día 15 — 02/12/2026

Se conservan todas las preguntas anteriores y las cinco destinadas al tutor. Las referencias candidatas de la matriz no son fichas de publicaciones revisadas: son tres identificaciones indirectas mediante Yang. El [día 15](notes/semana3/semana_03_dia_05.md), §§8 y 11–15, concreta los siguientes pendientes sin responderlos artificialmente.

| Grupo de cuestiones | Continuidad con lo anterior y precisiones pendientes |
|---|---|
| Trabajo desigual y objetivos | ¿En qué condiciones FedAvg modifica la dinámica respecto al objetivo deseado? ¿Cómo separa FedNova dirección y escala, qué supuestos y limitaciones tienen las normalizaciones existentes y cómo se relacionan deriva e inconsistencia? Mantener la revisión original pendiente. |
| Capacidad y calibración | ¿Cómo representar velocidades efectivas y elegir su distribución y escala absoluta? ¿Usar extremos, CV u otros descriptores? ¿Cómo calibrar tiempo virtual y analizar sensibilidad frente a mediciones, red y carga? |
| Presupuestos, calidad y ajuste | ¿Qué baselines corresponden a cada comparación y cómo dar ajuste comparable? ¿Cómo fijar umbrales, métricas conjuntas tiempo-calidad y parada antes de experimentar? ¿Cómo registrar calidad bajo presupuesto y objetivos no alcanzados? |
| Información, participación y espera | ¿Qué metadatos o estados extra requiere cada método? ¿Cómo tratar cero pasos, participación parcial y selección? ¿Coinciden los clientes agregados y los que determinan la barrera, o hay timeouts que añaden costes? |
| Interacciones y atribución | ¿Cómo separar velocidad, volumen, pasos y distribución de datos? ¿Qué controles de trabajo total permiten interpretar B frente a C? ¿Qué cambia al introducir non-IID conservando comparables los demás factores? |
| Contribución y tutor | ¿Qué contribución sencilla y justificable queda tras revisar antecedentes: caracterización empírica o modificación? ¿Qué alcance, candidatos, protocolo, métricas, simulación y naturaleza de contribución debe validar el tutor? |

Estas preguntas consolidan efectos de FedAvg, formalización de FedNova, deriva, límites de normalización, modelado y distribución de capacidades, calibración, presupuestos, métricas y umbrales, información adicional, participación, interacción estadística, baselines y contribución. Continúan abiertas; no se inventan evidencia ni respuestas del tutor. Se mantiene el seguimiento previsto para el **07/12/2026**.

## Precisiones tras la revisión exploratoria del día 16 — 02/12/2026

La [matriz](papers/literature-matrix.csv) contiene ahora seis registros: tres candidatas indirectas conservadas y tres fichas de originales con revisión preliminar aprobada y estudio técnico individual pendiente. Este estado actualiza el seguimiento documental, sin reescribir los estados históricos anteriores. Se mantienen las preguntas generales; solo se añaden estas precisiones, recuperadas en el [apunte del día 16](notes/semana4/semana_04_dia_01.md):

| Cuestión concreta | Estudio pendiente |
|---|---|
| FedAvg: ¿cómo se relacionan el conjunto seleccionado y el sumatorio sobre K del algoritmo 1, y cuál es la convención operativa de ponderación con participación parcial? | Prioridad del día 17: original, normalización e implementación de referencia; actualizar la ficha tras revisión. |
| FedProx: ¿qué efectos proceden del término proximal y cuáles de conservar trabajo parcial, y qué cambia entre el muestreo teórico y el experimental? | Precisar durante el día 18, sin atribuir conjuntamente los mecanismos a una única causa. |
| FedNova: ¿qué política adicional de asignación del presupuesto local debe especificarse además de normalizar actualizaciones, y cómo se compararía bajo un presupuesto común? | Día 19 y diseño posterior; no confundir consistencia, convergencia por rondas y eficiencia temporal física o simulada. |

Las tres continúan abiertas. La cuota restante de OpenAlex tampoco es verificable con las operaciones probadas; es una limitación operativa, no una pregunta científica. El cierre documental no selecciona baselines ni contribución y no sustituye la evaluación personal o la validación del tutor.

## Seguimiento tras el estudio técnico de FedAvg — 04/12/2026, día 17

Se actualiza el estado de las cuestiones existentes, sin duplicarlas. La [nota del día 17](notes/semana4/semana_04_dia_02.md), §§5 y 15, caracteriza matemáticamente las tres reglas parciales y el contraejemplo de insesgadez; el texto de FedSGD apoya la normalización entre participantes. **Sigue pendiente qué convención se ejecutó históricamente en todos los experimentos.** La ficha de FedAvg de la matriz tiene estudio técnico y revisión preliminar aprobados, con implementación y reproducción pendientes.

Las cuestiones generales de presupuestos, semillas, repeticiones, incertidumbre, calibración temporal y factibilidad CPU continúan abiertas; los detalles no verificados se consultan en §15 de la nota, sin repetir aquí su inventario. No se infiere que IID iguale exactamente las funciones locales ni que una reducción de rondas pruebe menor tiempo.

La cuestión ya registrada sobre separar proximalidad, retención de trabajo parcial y muestreo en FedProx pasa a ser prioridad del día 18. Su estudio previsto incluye mu, inexactitud local, condiciones de convergencia y comparación con FedAvg; se conserva como tarea futura, no realizada en el cierre. La preparación completa figura en §16.5 de la nota.

Autoevaluación individual, protocolo definitivo, validación del tutor y contribución científica siguen pendientes. Las valoraciones externas de los documentos no responden las preguntas del tutor ni acreditan dominio del estudiante; se mantiene el seguimiento previsto para el 07/12/2026 sin respuesta registrada.

## Seguimiento tras el estudio técnico de FedProx — 04/12/2026, día 18

La [nota del día 18](notes/semana4/semana_04_dia_03.md), §§4–6 y 10–14, caracteriza documentalmente proximalidad, aceptación de parciales, inexactitud y los dos esquemas de muestreo. La pregunta anterior sobre cuánto aporta cada mecanismo sigue abierta empíricamente: no hay implementación ni reproducción. Los ejemplos de punto fijo son didácticos y no demuestran novedad.

| Cuestión existente o precisión | Qué sigue por comprobar |
|---|---|
| Participación y agregación | Reemplazo, probabilidades de inclusión y normalización tras descartes; no trasladar la teoría al esquema experimental sin justificarlo. |
| Trabajo parcial e inexactitud | Cómo produce parciales la implementación con E=1, cómo medir gamma y qué relación operativa tiene con trabajo; U[1,E] no resuelve por sí sola el caso E=1. |
| Convergencia y ajuste | Cómo justificar expectativas con selección/tolerancias aleatorias; relación mu/eta, límites de adaptación de mu y presupuesto comparable de ajuste. |
| Reproducción y datos | Precisiones de Sent140, generación de tamaños, semillas y repeticiones; inventario completo sin duplicar en §14.5 de la nota. |
| Calidad y tiempo | Reproducir el promedio de exactitud reportado bajo sus criterios; no asumir presupuestos iguales ni ahorro temporal. Calibración y factibilidad CPU continúan abiertas. |

Las cuestiones sobre normalización, consistencia y presupuesto local se retomarán en el día 19: objetivos en §16.6 de la nota, sin comenzar FedNova en este cierre. La comparación con FedAvg/FedProx y sus ejemplos no selecciona baselines ni protocolo.

Se mantienen autoevaluación, implementación/reproducción, tutor y contribución pendientes. Las valoraciones 9,6/10 y 9,8/10 corresponden al informe y propuesta de FedProx; no certifican competencias. El seguimiento del tutor del 07/12/2026 sigue sin envío o respuesta acreditados.

## Seguimiento tras el estudio técnico de FedNova — 04/12/2026, día 19

La comparación de [FedAvg](notes/semana4/semana_04_dia_02.md), [FedProx](notes/semana4/semana_04_dia_03.md) y [FedNova](notes/semana4/semana_04_dia_04.md) delimita una orientación preliminar: estudiar el compromiso entre asignación de trabajo local, consistencia del objetivo y eficiencia temporal. Las prioridades siguientes ordenan la búsqueda posterior para evitar duplicar soluciones existentes. Su resolución previa en la literatura y la contribución definitiva están por determinar.

| Prioridad preliminar | Cuestiones por investigar |
|---|---|
| Alta | Asignación adaptativa de pasos locales, presupuestos temporales de ronda, escalado global adaptativo, heterogeneidad computacional dinámica y tiempo hasta alcanzar una calidad objetivo. |
| Secundaria | Deriva local residual, correlación entre capacidad y distribución de datos, participación parcial informativa, clientes con cero pasos y costes adicionales de comunicación. |

**Pendientes de FedNova.** Precisar el muestreo de los experimentos sintéticos, cero pasos, extracciones repetidas, escala dependiente de la selección y discretización de presupuestos aleatorios. Verificar semillas, checkpoints y correspondencia del código público con ejecuciones históricas. Quedan abiertas las cotas para solvers generales y el telescopado con escala variable. La comprobación de (69) y (142) queda acotada a la auditoría técnica de §6.6 y no se eleva a prioridad de investigación.

**Pendientes científicos y académicos.** Autoevaluación individual, implementación, reproducción experimental, factibilidad en CPU, calibración temporal, selección de baselines, protocolo, validación metodológica del tutor y contribución definitiva. El seguimiento del tutor del 07/12/2026 sigue sin envío o respuesta acreditados.

## Seguimiento tras el cierre de la semana 4 — 07/12/2026, día 20

La [nota del día 20](notes/semana4/semana_04_dia_05.md), §§15, 17 y 18, conserva el antecedente directo y las cinco preguntas abiertas. La orientación sigue siendo el compromiso entre trabajo local, consistencia del objetivo y tiempo hasta calidad.

| Prioridad preliminar | Cuestión por resolver |
|---|---|
| Antecedente directo | Revisión formal de Zeng et al. (2022), DOI `10.1155/2022/6887040`. El §3.4, la ec. (12) y el algoritmo 2 ya combinan predicción temporal, asignación individual de épocas y FedNova. Distinguir esa propuesta de la evaluación del predictor en §4. |
| Asignación y normalización | Precisar literatura que combina presupuestos temporales con normalización y escala global adaptativa, y estudiar capacidad dinámica, deriva residual y participación informativa. Mantener como candidatos FedaGrac, FedShuffle, ADEL-FL y los restantes del §9 de la nota. |
| Comparabilidad | Examinar el efecto de correlacionar capacidad y datos, y cómo seleccionar y aceptar actualizaciones bajo presupuestos controlados. La evidencia disponible en tiempo hasta calidad distingue perfiles sintéticos, trazas y banco físico. Los criterios provisionales se registran en [decisiones](decisions.md). |
| Reproducción | Averiguar el redondeo de los ensayos principales de FedEff y qué costes de inicialización se contabilizaron. Identificar la revisión exacta del código de FedBalancer y aclarar umbrales, cadencia de evaluación y ejecuciones que no alcanzaron el objetivo. |

Continúan pendientes las autoevaluaciones individuales, implementación, reproducción experimental, factibilidad en CPU, calibración temporal, selección definitiva de baselines, protocolo, contribución y validación del tutor. El seguimiento del 07/12/2026 sigue sin envío ni respuesta acreditados; el plan prevé el siguiente seguimiento el 21/12/2026.

## Actualización del día 21 — 07/12/2026

El estado anterior corresponde al cierre de semana 4. Ahora el estudiante confirma seguimiento enviado el 07/12, con respuesta y validación pendientes. La [nota del día 21](notes/semana5/semana_05_dia_01.md), §§5–15, registra diez candidatos y seis incorporaciones selectivas. Las fichas no son estudios técnicos completos. Zeng y FedaGrac son las lecturas del día 2.

| Cuestión existente | Precisión pendiente tras el cribado |
|---|---|
| Antecedente directo | Zeng ya combina asignación temporal y FedNova. ¿Qué evalúa del sistema federado, además del predictor, y cómo resuelve cero épocas, redondeo y red? No reivindicar la combinación básica como original. |
| Corrección de actualizaciones | ¿Cómo separar calibración de FedaGrac, aproximación de FedLGA y normalización de FedNova bajo participantes, trabajo, escala y ajuste comparables? Auditar estados, garantías y costes antes de implementar. |
| Participación y consistencia | ¿Qué información exige FedACS sobre solver y entrega, cómo se estima y qué pasa con estimaciones imperfectas o correlación capacidad–datos? |
| Unidades y temporalidad | ¿Cómo comparar minibatches/capas de ADEL-FL con pasos completos? ¿Qué pesos agrega TALLOP? Distinguir cómputo acumulado, cronometraje de plataforma y tiempos modelados; fijar umbrales, evaluación y objetivos no alcanzados. |
| Trazabilidad | Confirmar existencia del PDF de Zeng antes de su lectura técnica y versiones exactas de adjuntos locales antes de estudiar cada artículo. Registrar discrepancia de título FedACS v4 y versiones ADEL-FL v2/TALLOP v1 en Zotero. Revisar desde Zotero la expresión matemática del abstract de FedACS y reexportar, sin editar BibTeX manualmente. Sus fuentes remotas están verificadas; el BibTeX no prueba los adjuntos. |

La contribución, el protocolo, las semillas/repeticiones, la factibilidad CPU y la aprobación del tutor siguen abiertos. Mantener los cuatro candidatos secundarios de la nota para contraste posterior; la búsqueda selectiva no establece un vacío científico validado.

**Cierre documental aceptado:** el usuario aprueba la auditoría del día 21 como APTO CON PENDIENTES DOCUMENTADOS (0 críticas, 0 importantes, 3 menores). La respuesta del tutor y la validación científica continúan pendientes. Las anclas de puntuación y la conservación de parámetros/IDs se incorporan como mejoras para futuras evaluaciones y búsquedas, sin reconstruir resultados históricos no conservados; detalle en §§8.1 y 17 de la nota. La próxima jornada se dedica a Zeng y FedaGrac, con verificación previa de adjuntos.

## 08/12/2026 — cierre documental del día 22

Resuelta la identificación local de ambos PDF y caracterizados los mecanismos en la [nota técnica](notes/semana5/semana_05_dia_02.md). Siguen abiertas la ejecución con cero épocas, la escala y los pesos parciales de Zeng, y la variante de FedaGrac usada en las figuras. En el día 3 se contrastarán plazos, aceptación de parciales y definición del reloj. Pendientes factibilidad CPU, autoevaluación personal sin realizar, protocolo, definición de la contribución y respuesta del tutor.

## 08/12/2026 — pendientes tras el cierre del día 23

Quedan por verificar el commit y el coste inicial de FLASH, la simetría de ADEL-FL con lotes enteros y la factibilidad CPU. La [nota del día 23](notes/semana5/semana_05_dia_03.md) conserva los detalles. Sigue pendiente la respuesta del tutor y la autoevaluación personal.

## 08/12/2026 — pendientes tras el cierre del día 24

La [nota del día 24](notes/semana5/semana_05_dia_04.md) localiza la escala, los supuestos de entrega y la prueba de FedACS, la interfaz de gradiente de FedLGA y el caso de cero pasos en FedShuffleGen. Quedan por contrastar el CV con desacuerdo entre direcciones, la sensibilidad a errores de predicción con trabajo observado o estimado en el normalizador y la factibilidad, reproducción y protocolo. Autoevaluación personal y respuesta del tutor pendientes.

## 08/12/2026 — preguntas preparadas en el día 25

Las [siete preguntas para el tutor](notes/semana5/semana_05_dia_05.md#4-preguntas-preparadas-para-el-tutor) tratan el tipo de contribución, la normalización adaptativa, la robustez de las predicciones, el diseño factorial, los baselines, el reloj virtual en CPU y el alcance mínimo del protocolo. Están preparadas, sin envío ni respuesta. Sigue pendiente la respuesta al seguimiento enviado el 07/12/2026. También quedan pendientes la factibilidad, la reproducción, la autoevaluación personal y la integración del borrador en la plantilla académica.

## 08/12/2026 — precisiones del día 26

Las [preguntas del día 26](notes/semana6/semana_06_dia_01.md#7-preguntas-para-el-tutor-y-cumplimiento) concretan dos decisiones para tutoría: si basta caracterizar la sensibilidad conjunta de E, y si F aporta evidencia adicional a FedStop al cruzar una política por capacidad y plazo con la agregación bajo un reloj síncrono. Quedan por acordar el comparador fijo, la calibración, los presupuestos, las semillas y las condiciones de entrega. Pendientes de envío y validación.

## 09/12/2026 — seis bloques remitidos al tutor

Enviados el 09/12/2026 según el estudiante, todos pendientes de respuesta. El texto exacto figura en la [propuesta remitida](notes/semana6/Propuesta_TFG_y_preguntas_tutoria.md).

1. **Interés científico de E.** Valorar su relevancia frente a FedNova, FedACS y FedAU.
2. **Naturaleza de la contribución.** Valorar si basta una caracterización matemática y experimental rigurosa, si conviene una variante propia y si son aceptables resultados negativos bien justificados.
3. **Valoración de F y elección.** Contrastar el valor del factorial frente a sus antecedentes y elegir una línea principal.
4. **Métodos de referencia.** Acordar FedAvg y FedNova y valorar FedProx y los métodos específicos pertinentes.
5. **Simulación temporal y calibración.** Valorar perfiles de velocidad y tiempo virtual, y acordar qué calibración permite sustentar conclusiones.
6. **Alcance y exigencias de validación.** Acordar datasets, arquitecturas, clientes, heterogeneidad, semillas, métricas y exigencias de validación y reproducibilidad.

Las preguntas anteriores quedan como historial de preparación. Continúan como cuestiones internas la reserva C y sus señales de dispersión y desacuerdo, los detalles de comparadores, escalas y estimadores, la indexación de trazas, las reglas sobre parciales y cero pasos, las rondas vacías, la cadencia y las ejecuciones sin cruce. Las cuestiones técnicas anteriores conservan su estado mientras no haya respuesta o evidencia nueva.
