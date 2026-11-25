# Preguntas abiertas

- ¿En qué condiciones una agregación con pasos locales desiguales introduce sesgos de objetivo o convergencia?
- ¿Qué resuelve exactamente FedNova, y qué problemas quedan fuera de sus supuestos?
- ¿Cómo medir de forma justa coste real de CPU frente al tiempo virtual de una federación síncrona?
- ¿Qué tamaños de dataset/modelo y número de clientes caben en Ryzen 3 3100 con 16 GB RAM?
- ¿Existe una contribución mínima que no replique variantes publicadas?
- ¿Qué protocolo y conjunto mínimo de baselines aprobará el tutor?

## Preguntas para José María — envío previsto el lunes 30/11/2026

**Destinatario:** José María Moyano Murillo (`jmoyano1@us.es`).

**Estado:** preparadas durante el día 4; **no enviadas ni respondidas** a fecha de elaboración de esta actualización. Existe un recordatorio para el lunes 30/11/2026. Estas preguntas no deben tratarse como decisiones del tutor.

1. **Delimitación del problema.** ¿Conviene estudiar específicamente clientes que ejecutan diferentes cantidades de pasos locales dentro de una misma ronda síncrona, manteniendo inicialmente controladas las demás fuentes de heterogeneidad?
2. **Métodos de referencia.** ¿Considera adecuado empezar revisando FedAvg, FedProx y FedNova, o recomienda otros métodos de agregación más relevantes para este escenario?
3. **Contribución científica.** ¿Sería suficiente una evaluación experimental sistemática que identifique condiciones en las que los métodos existentes funcionan mejor o peor, o espera necesariamente una modificación algorítmica justificada?
4. **Diseño experimental.** ¿Sería razonable comenzar con datos IID y después incorporar distribuciones non-IID para estudiar por separado los efectos del trabajo local desigual y de la heterogeneidad estadística?
5. **Medición de eficiencia.** Si los experimentos se ejecutan mediante simulación en una única máquina, ¿considera válido utilizar un modelo de tiempo simulado para representar clientes con distintas velocidades computacionales, distinguiéndolo del tiempo físico medido?

**Prioridad de la consulta:** 1, 2 y 3 fijan el alcance y la naturaleza del TFG; 4 y 5 determinan opciones metodológicas.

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

**Documentos vinculados:** `research/scope.md`, `research/decisions.md`, `research/notes/2026-11-26-fedavg.md`, `research/notes/2026-11-27-consolidacion-semana1.md`.
