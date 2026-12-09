# Semana 6, día 5 — Propuesta remitida y cierre semanal

- **Jornada 30/121.** Fecha prevista según V2.1, **01/01/2027**. Fecha efectiva **09/12/2026**.
- **Estado.** Jornada y semana 6 cerradas documentalmente con veredicto **APTO CON PENDIENTES DOCUMENTADOS**. La selección definitiva de la contribución sigue pendiente de valoración con el tutor.

## 1. Propuesta remitida

El estudiante confirma el envío a José María Moyano Murillo el 09/12/2026 con el asunto «Seguimiento del TFG y propuesta de investigación». Se archiva una [copia exacta de la propuesta y sus seis preguntas](Propuesta_TFG_y_preguntas_tutoria.md). Estado: **enviado, pendiente de respuesta**. La comunicación presenta E como propuesta principal y F como alternativa. C sigue como reserva metodológica interna. Se comunicó la intención de comenzar la implementación una vez concretada la línea de investigación. El [registro de comunicaciones](../../../MEMORIA_PROYECTO_TFG.md#seguimiento-de-la-semana-6) distingue el envío del seguimiento anterior.

## 2. Recursos, límites y criterios de éxito

| Aspecto | Alcance preliminar |
|---|---|
| Contribución mínima | Desarrollar una sola línea. Para E, caracterizar en un caso controlado cómo los errores de trabajo y entrega afectan los pesos, la masa y el sesgo vectorial, y evaluar los escenarios más informativos en un entorno reproducible. Si se elige F, estudiar la interacción del diseño 2 × 2 con presupuestos comparables y variantes emparejadas. |
| Ampliaciones opcionales | Añadir escenarios, particiones o métodos de referencia específicos si responden a la pregunta elegida y el piloto confirma la factibilidad. FedProx y los métodos específicos pendientes de acordar con el tutor. |
| Recursos y límites | Equipo previsto Ryzen 3 3100 y 16 GB de RAM, GPU por verificar. Prioridad a simulación local en CPU con modelos pequeños. Quedan por validar el entorno experimental, la memoria y el coste por réplica. El alcance se limita a federación síncrona y trabajo local desigual. |
| Simulación sintética | Verificar casos calculables de los divisores, entrega y escala con entradas controladas. Las deducciones ya verificadas algebraicamente sirven de referencia para esas pruebas futuras. |
| Piloto | Comprobar baselines, repetibilidad y factibilidad en CPU. Estimar coste, calibrar el reloj y revisar sensibilidad a los perfiles de capacidad y red antes de fijar el protocolo. |
| Experimentación principal | Ejecutar el protocolo de la candidata elegida con bloques independientes y variantes emparejadas. Separar comparaciones a igual tiempo, trabajo y rondas y cuantificar incertidumbre. |
| Medición y riesgos | Registrar tiempo físico de pared, tiempo de CPU, segundos virtuales de la federación y trabajo en pasos o ejemplos como magnitudes distintas. Controlar correlación capacidad–datos, entregas informativas, presupuestos desiguales y selección retrospectiva. |
| Éxito | Pregunta respaldada por la literatura, supuestos y límites explícitos, baselines verificados, resultados reproducibles y conclusiones proporcionadas a la incertidumbre. Una mejora frente a los baselines es un resultado posible, ajeno al criterio de éxito. |

## 3. Balance de la semana 6

- [Día 26](semana_06_dia_01.md). Cribado de oportunidades. E estudia robustez a errores de trabajo y entrega, F la interacción entre asignación y agregación, y C queda como reserva. A y B se conservan como comparadores y D queda descartada provisionalmente como contribución principal.
- [Día 27](semana_06_dia_02.md). Modelo de pasos, velocidades y tiempo de ronda síncrona. Se distinguen barrera completa y plazo, y se separan los relojes físico y virtual.
- [Día 28](semana_06_dia_03.md). Preguntas, hipótesis candidatas, métricas y amenazas a la validez. Se distingue la identidad de pesos de E de los contrastes empíricos y se define la inferencia por bloques para F.
- [Día 29](semana_06_dia_04.md). Verificadas algebraicamente la compensación de errores, las fronteras para dos clientes equiponderados, la descomposición del sesgo vectorial y la varianza del control escalar. La relevancia experimental queda abierta.
- **Día 30.** Propuesta y seis bloques de preguntas remitidos. Se documentan recursos, límites, éxito y seguimiento. Se verificaron 24 publicaciones con IDs únicos en la [matriz](../../papers/literature-matrix.csv) y 26 claves únicas en [BibTeX](../../../references/references.bib), con 24 coincidencias literales y dos referencias generales. Sigue pendiente el texto íntegro de *Diagnosing Step-Count Amplification*.

**Pendientes.** Respuesta del tutor y elección de una candidata. Quedan abiertos baselines, estimadores, calibración, trazas, protocolo de entrega, presupuestos, métrica primaria, tratamiento de rondas vacías y ejecuciones sin cruce, y factibilidad. Las [preguntas de tutoría y cuestiones internas](../../questions.md#09122026--seis-bloques-remitidos-al-tutor) mantienen su trazabilidad.

**Seguimiento.** 30/121 jornadas completadas documentalmente, **24,79 %** y **90/363 horas equivalentes planificadas**. El cierre se realizó con **23 días naturales de adelanto**. El PDF V2.1 sigue como referencia interna y conserva el **10/05/2027** como fecha límite. El envío anticipa una actividad de la semana 7, cuya jornada sigue abierta y cuyo objetivo se contabiliza una sola vez. El tutor dispone de su propio cronograma inicial. La comunicación sitúa el trabajo al final de la definición de la propuesta, antes de implementar.

**Auditoría final.** Se verificaron los tres objetivos V2.1, la coherencia del balance y del seguimiento, y los recuentos bibliográficos. La comprobación directa del original facilitado y su copia dio el mismo SHA-256 (`01da10ee6e07d36c6c8e5e5028837c374ed6643b6059da1367ce0e8cccaed9c1`). Se conservan cinco líneas con espacios finales y una línea en blanco al final como excepción deliberada de preservación del archivo enviado. El envío anticipa la propuesta del primer objetivo de la jornada 31 y la solicitud de valoración científica y metodológica del segundo. Quedan por verificar el informe quincenal y la cobertura de originalidad y viabilidad, y por registrar una decisión o una vía de contingencia. La originalidad sigue pendiente de determinar. No se detectaron hallazgos críticos, altos o medios de validez.
