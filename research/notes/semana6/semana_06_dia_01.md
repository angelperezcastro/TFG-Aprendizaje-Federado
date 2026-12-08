# Semana 6, día 1 — Cribado de oportunidades de investigación

- **Jornada 26/121.** Fecha prevista en el plan V2.1, p. 11: **28/12/2026**. Fecha efectiva: **08/12/2026**, con 20 días naturales de adelanto. La fecha prevista se recupera del [cierre de la semana 5](../semana5/semana_05_dia_05.md#5-pendientes-y-traspaso).
- **Estado.** Jornada cerrada documentalmente con veredicto **APTO CON PENDIENTES DOCUMENTADOS**. El estudiante comunica la revisión externa y la aprobación provisional de la priorización. La originalidad y la validación del tutor siguen pendientes.
- **Objetivos previstos.** Clasificar las limitaciones de los métodos revisados, seleccionar dos oportunidades para seguir estudiándolas y descartar como aportación novedosa las formulaciones ya cubiertas. La selección de E y F es provisional y no obliga a implementar ambas.
- **Autoevaluación.** Omitida por decisión expresa del estudiante. Dominio personal sin evaluar.

## 1. Clasificación de limitaciones

| Clase | Evidencia y límites |
|---|---|
| Inconsistencia del objetivo y escala | FedAvg pondera por muestras, pero los desplazamientos acumulan trabajo desigual. FedNova corrige el peso relativo inducido por el solver bajo sus supuestos y aplica una escala común. Con participación parcial, la correspondencia con los pesos globales exige examinar selección y entrega. FedShuffleGen caracteriza el objetivo sustituto para su familia de reglas. |
| Deriva de trayectorias | FedProx modifica el problema local. SCAFFOLD, FedaGrac y FedLin modifican las trayectorias mediante correcciones o tasas locales. FedLGA aproxima la contribución incompleta en el servidor. Quedan cuestiones de estado auxiliar, coste, interfaces y reproducción. |
| Asignación, aceptación y selección | Zeng y FedEff asignan épocas. FedCS selecciona por recursos, FedBalancer combina filtrado de datos y plazo, y ADEL-FL usa contribuciones parciales por capa. TALLOP combina trabajo y compresión. AdaComm adapta el intervalo común de comunicación. Estos mecanismos pueden cambiar simultáneamente trabajo y representación estadística. |
| Entrega y participación informativas | FedACS corrige la influencia esperada bajo su modelo de trabajo, entrega y muestreo. FedAU estima pesos de participación y vincula su error con convergencia. Luo et al. usan costes y cantidades estadísticas estimados para muestrear. El acoplamiento entre trabajo, dirección y entrega exige una esperanza conjunta. |
| Medición y reproducibilidad | Rondas, épocas, pasos, ejemplos, cómputo acumulado, tiempo de pared y tiempo virtual son magnitudes distintas. FLASH usa tiempo virtual. El banco Android de FedBalancer combina latencias físicas y cierre de ronda simulado. FedACS, tabla II, reporta cómputo acumulado. Siguen pendientes presupuestos comparables, calibración, semillas, incertidumbre y tratamiento de objetivos no alcanzados. |

El detalle de las 18 fichas previas está en la [matriz](../../papers/literature-matrix.csv), el [balance semanal](../semana5/semana_05_dia_05.md) y el [borrador del estado del arte](../semana5/estado_del_arte_borrador.md). Se considera cubierto, dentro de sus supuestos, normalizar por trabajo efectivo, asignar épocas por tiempo previsto y aplicar FedNova, y corregir por muestreo el caso base de FedACS. Quedan parcialmente cubiertas la sensibilidad temporal y las interacciones con la entrega. La equivalencia de un diseño experimental con F y la cobertura exacta de E y C siguen abiertas.

## 2. Trazabilidad de la búsqueda

Consultas del 08/12/2026. El cribado se concentró en fuentes capaces de refutar las propuestas y se contrastó con originales accesibles.

| Fuente | Consulta o recorrido | Resultado |
|---|---|---|
| OpenAlex | `FedNova AND ("adaptive local" OR "local epochs")` en título, resumen y palabras clave. | 6 registros, cribados después por título. Se recuperó la ficha completa W7224875690 de *Diagnosing Step-Count Amplification*. |
| OpenAlex | `"federated learning" AND "unknown participation"` | 2 registros, FedAU y FAST. FedAU se verificó en el texto para E. |
| OpenAlex | `"federated learning" AND "gradient conflict" AND aggregation` | 31 registros, primeros 5 recuperados. La búsqueda abarca mecanismos de ponderación ajenos al divisor por trabajo. |
| OpenAlex | Citantes de FedACS, W4417094049 | 6 registros. Sus títulos no identificaron el contraste previsto frente a observado. |
| arXiv | `(abs:FedNova AND (abs:adaptive OR abs:allocation)) OR (ti:"federated learning" AND abs:"unknown participation")` | 4 registros periféricos. FedStop apareció en la ampliación por texto completo. |
| arXiv | `(ti:"federated" AND (abs:"adaptive weighting" OR abs:"server step size")) AND (abs:"gradient" OR abs:"extrapolation")` | 11 registros, primeros 6 recuperados. Se contrastaron directamente FedAdp y FedExP. |
| Web y fuentes primarias | Consultas por título y por `FedNova deadline ablation adaptive epochs FedAvg`, `predicted versus actual local steps deadline normalization`, `FedACS imperfect delivery probability` y `local steps exponent FedNova adaptive normalization` | Localización de FedStop, de la nota de trabajo futuro de FedACS y del original editorial de Zeng. La búsqueda del exponente produjo resultados de otras clases de normalización. |

La búsqueda fue dirigida, con límites de recuperación y de acceso. Los resultados vacíos y el texto íntegro inaccesible en un antecedente cercano impiden cerrar la cobertura.

## 3. Antecedentes y solapamientos

| Fuente y localizador | Hallazgo y solapamiento | Profundidad |
|---|---|---|
| [Wang et al. (2020), FedNova, §6, fig. 5 y tabla 1](https://arxiv.org/abs/2007.07481) | Cruza ambos agregadores con épocas fijas y aleatorias variables. Esto cubre el cruce general de F. Los presupuestos esperados de trabajo difieren y la aleatoriedad no responde a capacidad o plazo. | Contraste dirigido sobre estudio previo. |
| [Zeng et al. (2022), §3.4, ec. (12), alg. 2 y tablas 6–7](https://onlinelibrary.wiley.com/doi/10.1155/2022/6887040) | La combinación de asignación temporal y FedNova ya está publicada. La evaluación del predictor por época deja abierta la propagación a pesos, convergencia y tiempo hasta calidad. | Contraste dirigido sobre estudio previo. |
| [Xiao, Wang y Anagnostopoulos (2026), FedStop, arXiv:2610.21832v1](https://arxiv.org/html/2610.21832v1) | Fig. 5 y tablas S2–S4: baselines fijos, ablación de agregación en la política adaptativa y permutaciones de presupuestos. Usa pérdida y deriva para detener el trabajo y mide calidad, rondas y épocas. Es el antecedente más próximo a F. | Lectura dirigida de secciones experimentales de un preprint. |
| [Horváth et al. (2022), FedShuffleGen, ec. (31), fig. 4 y apéndices E–F](https://arxiv.org/pdf/2204.13169v3) | Contiene casos extremos y un híbrido publicado. A y B son representables algebraicamente con trayectorias fijas bajo las condiciones del [día 24](../semana5/semana_05_dia_04.md#3-fedshufflegen-y-formulaciones-af). Las garantías de E.1 requieren sus propias hipótesis. | Revisión previa y contraste dirigido. |
| [Shin et al. (2022), FedBalancer, §§3.2–3.3 y 4.6](https://arxiv.org/pdf/2201.01601) | Antecedente temporal para F y E. El filtrado de ejemplos y la aceptación bajo plazo cambian junto al trabajo. | Contraste dirigido sobre estudio previo. |
| [Weng et al. (2026), FedACS v4, §VI, ecs. (25)–(27), nota 3 y tabla II](https://arxiv.org/html/2505.11304v4) | La ec. (26) recupera D con exponente cero. La nota 3 propone estudiar explícitamente el efecto del conocimiento imperfecto de la probabilidad de fallo sobre sesgo de pesos y convergencia. Es un antecedente directo de E. | Contraste dirigido sobre estudio previo. |
| [Wang y Ji (2024), FedAU v3, alg. 2 y teoremas 2–3](https://arxiv.org/pdf/2306.03401v3) · [Luo et al. (2022), algoritmos 1–2 y P3–P4](https://shiqiang.wang/papers/BL_INFOCOM2022.pdf) | FedAU relaciona el error de estimar pesos de participación con convergencia. Luo usa costes estimados en la selección. E debe distinguir participación, entrega condicionada y trabajo. | Contraste dirigido de mecanismos. |
| [Wu y Wang, FedAdp, arXiv:2012.00661v2, alg. 1](https://arxiv.org/pdf/2012.00661v2) · [Jhunjhunwala, Wang y Joshi, FedExP, arXiv:2301.09604v2, alg. 1](https://arxiv.org/pdf/2301.09604v2) | FedAdp adapta los pesos relativos por ángulo, mientras que FedExP adapta la tasa global. Delimitan C. | Lectura dirigida de algoritmos. |
| [Ping Luo et al. (2024), FedVeca, DOI 10.1109/TPDS.2024.3454203, algoritmos 1–2 y ec. (16)](https://doi.org/10.1109/TPDS.2024.3454203) | Adapta los pasos y la escala global con su propia agregación. Solapamiento parcial con F y antecedente para distinguir asignación de normalización en C. | Lectura dirigida del original. |
| [Behfar y Mortier (2026), DOI 10.1145/3812836.3814772](https://www.repository.cam.ac.uk/items/d127f0fe-f1b6-479e-8d89-250790032953) | La correlación entre datos y disponibilidad motiva un control para E. | Ficha institucional de la versión publicada y resumen. |
| [Rajalakshmi, Nirmala y Renuka Devi (2026), DOI 10.1109/I-SMAC70384.2026.11747791](https://doi.org/10.1109/I-SMAC70384.2026.11747791) · [W7224875690](https://openalex.org/W7224875690) | El resumen describe heterogeneidad estadística y presupuestos de épocas por nivel de dispositivo contrastados con FedAvg, FedNova y otros métodos. Afecta a cualquier reivindicación amplia para F. Tablas, trazas y reloj pendientes de verificación. | Identidad, DOI y resumen indexado. Texto íntegro pendiente. |

## 4. E — Robustez a errores de trabajo y entrega

**Formulación y deducción.** Condicionar a la información previa a la ronda. Sea `ωᵢ` el peso objetivo, `pᵢ` la probabilidad por extracción, `Zᵢ` el indicador de entrega tras invitación, `eᵢ=P(Zᵢ=1 | i elegido, historial)`, `sᵢ` el trabajo efectivo del solver y `−ηsᵢdᵢ` el desplazamiento. Para SGD simple con tasa común y constante, `sᵢ` cuenta pasos. En otros solvers se debe usar el coeficiente de acumulación pertinente. Fijar `α`, estimaciones previas positivas y elegir

$$
p_i=\frac{\omega_i/(\widehat e_i\widehat s_i^{1-\alpha})}{\sum_j\omega_j/(\widehat e_j\widehat s_j^{1-\alpha})}.
$$

Con `K` extracciones con reemplazo, multiplicidades conservadas, denominador fijo `K` y escala común fijada al condicionar, la masa esperada que multiplica la dirección media es proporcional a `pᵢeᵢsᵢ/bᵢ^α`. Esto requiere trabajo fijo tras condicionar y separabilidad entre la entrega y la dirección en media. Para recuperar masa de todo cliente con peso positivo se requiere soporte efectivo positivo. Al sustituir el muestreo:

$$
r_i^{\mathrm{obs}}=\frac{e_i}{\widehat e_i}\left(\frac{s_i}{\widehat s_i}\right)^{1-\alpha},
\qquad
r_i^{\mathrm{prev}}=\frac{e_i}{\widehat e_i}\frac{s_i}{\widehat s_i}.
$$

El peso relativo en la actualización esperada es `ωᵢrᵢ/Σⱼωⱼrⱼ`. La masa total, el normalizador de muestreo y la escala común determinan también la magnitud del paso. Si todos los factores residuales son iguales, desaparece la distorsión relativa y la magnitud aún puede variar. Con `α=0` ambos divisores coinciden. Con `α=1` observar trabajo elimina su error multiplicativo en los pesos relativos bajo las condiciones indicadas. Tampoco es la esperanza de un cociente calculado sobre las entregas realizadas.

**Trabajo aleatorio y entrega informativa.** El divisor $B_i$ es $S_i$ en la variante de trabajo observado y $\widehat s_i$ en la de trabajo previsto. Sea $A_i$ el evento de actualización válida tras la entrega, con $S_i>0$ en este modelo. La contribución esperada del cliente $i$ por extracción, salvo tasa y signo, es $p_i\,\mathbb E[C_i\mid i\text{ elegido},\mathcal H]$, con

$$
C_i=\begin{cases}
S_i B_i^{-\alpha}D_i, & \text{si ocurre } A_i \text{ y } B_i>0,\\
0, & \text{en los demás casos.}
\end{cases}
$$

La contribución nula fuera del dominio es una convención del modelo analítico. El tratamiento experimental de las actualizaciones entregadas con cero pasos queda pendiente. Bajo un plazo, los pasos realizados, la entrega y la dirección pueden depender del mismo estado. Incluso con divisor observado y `α=1`, queda la media direccional condicionada a una entrega válida con divisor positivo. Por ejemplo, en dos estados equiprobables el rápido entrega dirección `+1` y el lento vence el plazo, con dirección potencial `−1`. Conocer `eᵢ=1/2` y duplicar el peso recupera masa, pero solo se observa `+1`. Reducir la distorsión relativa no garantiza insesgadez vectorial, ausencia de deriva ni mejora de convergencia.

**Pendientes de protocolo.** Distinguir disponibilidad, invitación y entrega tras intento. Un historial de mensajes recibidos mezcla esos eventos. La deducción no se traslada directamente a muestreo sin reemplazo, deduplicación, normalización por éxitos ni escala dependiente de recibidos. Quedan por definir cero pasos, ronda vacía y estimaciones cercanas a cero. La inversión de probabilidades pequeñas puede elevar la varianza. Si un cliente con peso positivo nunca entrega, su contribución es irrecuperable en esa ronda.

**Mínimo defendible.** Contrastar ambos factores frente a una referencia exacta en un caso controlado. Comparar ambos divisores con cuatro condiciones de error: ninguno, solo trabajo, solo entrega y ambos. Añadir un escenario acoplado por plazo. Medir distorsión relativa, masa del paso, calidad a presupuesto fijo y tiempo virtual hasta calidad. La pregunta general sobre error de entrega ya figura en FedACS, §VI, nota 3. La aportación candidata es caracterizar conjuntamente los dos errores y la diferencia entre divisores bajo supuestos verificables, incluso con resultados negativos. Coste bajo para álgebra y simulación de pesos, medio con entrenamiento, hasta ocho ejecuciones por réplica y escenario antes de reutilizar controles idénticos.

## 5. F — Interacción temporal 2 × 2

| Asignación | Convencional | Normalizada |
|---|---|---|
| Fija heterogénea, con pasos prefijados por cliente | FedAvg | FedNova |
| Adaptativa, basada en capacidad y plazo | FedAvg | FedNova |

La interacción propuesta para una métrica prefijada es

$$
I_Y=(Y_{a,N}-Y_{a,A})-(Y_{f,N}-Y_{f,A}).
$$

Cada bloque comparte partición, inicialización y traza **exógena** de capacidad y red. La política puede cambiar las entregas realizadas. Comparar primariamente calidad a igual tiempo virtual y, como control separado, resultados a igual trabajo total. Los dos presupuestos responden a preguntas distintas y pueden ser incompatibles. Registrar también tiempo físico en CPU, trabajo ejecutado, comunicación, espera y ejecuciones sin cruce de umbral.

**Pendientes de protocolo.** Queda por decidir si las trazas de capacidad y red se indexan por tiempo virtual absoluto o por ronda, cómo se contabiliza el coste temporal de intentos fallidos y parciales, la cadencia de evaluación, la escala global de cada agregador y el control de la correlación entre capacidad y distribución de datos. Si las rondas duran distinto entre políticas, compartir el estado de la ronda $r$ puede asignar ese estado a instantes virtuales diferentes. La incertidumbre se calculará a partir de un contraste factorial de cuatro celdas por bloque independiente de semilla y traza. La réplica es el bloque completo.

**Control algebraico.** Si todos los clientes agregados ejecutan los mismos `s>0` pasos, con SGD simple, misma tasa, desplazamientos y pesos, y FedNova usa escala efectiva `s`, el divisor `s` se cancela y los agregados coinciden. Esta asignación homogénea sirve como control de equivalencia. La referencia principal candidata es la asignación fija heterogénea.

**Evidencia en contra y a favor.** De la tabla 1 de FedNova se reconstruye para SGD simple una interacción descriptiva de `(73,22−64,22)−(66,31−60,68)=3,37` puntos de exactitud. La tabla compara regímenes con distinto trabajo esperado y no proporciona la covarianza para inferencia emparejada. Zeng cubre la celda adaptativa + normalizada. FedShuffle cubre un híbrido y comparaciones por trabajo. FedStop incluye los ingredientes de las cuatro celdas, emparejamiento y controles de presupuesto, con parada basada en pérdida y deriva. Su tabla S3 presenta una diferencia de −1,57 puntos en exactitud media de agregación ordinaria frente a normalización por pasos en la variante adaptativa de ley de potencias, con intervalo emparejado del 95 % [−3,55, +0,41]. Las variantes geométrica y de ley de potencias no deben mezclarse para construir un mismo contraste. Falta verificar si existe un equivalente con asignación por capacidad y plazo, trazas exógenas emparejadas y reloj de barrera síncrona.

**Mínimo defendible.** Publicar las cuatro celdas, efectos simples y contraste emparejado con incertidumbre para una política temporal concreta y un presupuesto común. Un contraste cercano a cero es informativo. Coste medio: cuatro entrenamientos por bloque semilla–traza y escenario. El control de igual trabajo puede requerir otro bloque. El reloj virtual se debe calibrar y reportar aparte del tiempo de ejecución en CPU.

## 6. Comparación y decisión provisional

Cada nota va de 0 a 10. Pesos: novedad 30 %, relevancia 25 %, CPU 20 %, validación 15 % y simplicidad 10 %. Son juicios razonados. Un antecedente equivalente impide reivindicar novedad con independencia del total.

| Idea | Novedad | Relevancia | CPU | Validación | Simplicidad | Total | Justificación |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| E | 6 | 10 | 8 | 8 | 6 | 7,70 | Precedentes de errores aislados, encaje directo, simulación ligera y predicciones refutables. La dependencia y la escala añaden complejidad. |
| F | 4 | 10 | 8 | 9 | 8 | 7,45 | FedNova y FedStop limitan la novedad. Interacción temporal central, cuatro trayectorias asumibles en un modelo pequeño y contraste claro. Reloj y aceptación requieren cuidado. |
| C | 5 | 9 | 8 | 6 | 6 | 6,85 | Cobertura exacta del exponente variable pendiente. Relevante y barato por ronda. Selección de la regla, ajuste y control de escala dificultan validación. |
| A | 1 | 7 | 10 | 8 | 10 | 6,25 | Extremos conocidos y mezcla representable. Control pertinente, con desplazamientos reutilizables, extremos verificables y expresión simple. |
| B | 1 | 8 | 9 | 8 | 9 | 6,20 | Potencia fija representable. Control directo de C y E, barrido económico y pesos deducibles. Escala y cero pasos requieren definición. |
| D | 2 | 8 | 6 | 5 | 5 | 5,05 | Caso base en FedACS y extensión próxima. Relevante, con mayor coste de simulación y validación por soporte, multiplicidad y varianza. |

**E** queda primera por su pregunta refutable sobre los dos errores y el divisor. **F** queda segunda con el alcance temporal estrecho del §5. **C** se conserva como alternativa metodológica. Su regla candidata es `αᵣ=h(CV(sᵣ))`, con divisor `sᵢ^αᵣ`. Con pesos iguales y pasos `(1,3)`, el CV poblacional es 0,5. A escala común, con direcciones `(1,1)` ambos extremos dan 1 y con `(1,−1)` dan −1/2 y 0. Por ello, el CV por sí solo no justifica la regla. Añadir desacuerdo es una extensión que debe compararse con exponentes fijos y puede introducir dependencia entre pesos y direcciones. FedAdp adapta ponderación por ángulo, FedExP la escala global, y FedVeca y Zeng la asignación de pasos o épocas. **A y B** se conservan como comparadores. **D** queda descartada provisionalmente como contribución principal.

## 7. Preguntas para el tutor y cumplimiento

1. ¿Acepta una caracterización de E con condiciones de validez y resultados negativos como posible contribución empírica?
2. ¿Es suficiente el valor incremental de F sobre FedStop si se estudia una política por capacidad y plazo con reloj virtual común?
3. ¿Qué calibración en CPU, métrica primaria y tratamiento de objetivos no alcanzados espera?
4. ¿Es apropiada la asignación fija heterogénea como comparador principal de F?
5. ¿Cuántas semillas, trazas y escenarios IID y non-IID considera necesarios? ¿Qué fuentes de error de E deben controlarse primero?

| Tarea prevista | Estado real |
|---|---|
| Clasificar limitaciones | Documentada con evidencias y límites de inferencia. |
| Seleccionar dos oportunidades | E y F priorizadas provisionalmente con aprobación documental del estudiante. Validación científica y tutorial pendientes. |
| Descartar oportunidades cubiertas | A y B quedan como comparadores, D se descarta provisionalmente como contribución principal y se excluyen las reivindicaciones de novedad que duplican las combinaciones publicadas. El cribado exacto de E, F y C sigue abierto. |
| Consolidar bibliografía | Seis fichas nuevas conciliadas con las claves exportadas por Better BibTeX, conservando las versiones consultadas y el nivel de lectura. |

La matriz contiene 24 fichas, 15 columnas y 24 IDs únicos. La [exportación Better BibTeX](../../../references/references.bib) contiene 26 claves únicas: 24 coinciden literalmente con la matriz y las dos restantes corresponden a las referencias generales de Yang et al. y Luzón et al. Las seis incorporaciones se cotejaron por identificador DOI o arXiv, título y autoría.

**Reauditoría final frente a `ce94c1d`.** Resueltos los cuatro hallazgos de la auditoría anterior: conciliación bibliográfica (alto), dominio del divisor aleatorio en E (medio), emparejamiento e incertidumbre en F (medio) y registro de búsqueda de OpenAlex (bajo). La reauditoría no detectó incidencias nuevas. Se comprobó el cumplimiento documental de los tres objetivos del plan y se cierra la jornada con **26/121 jornadas documentadas (21,49 %)**.

Quedan pendientes el texto íntegro de *Diagnosing Step-Count Amplification*, el protocolo, la factibilidad en CPU, la reproducción y la respuesta del tutor. Las preguntas están preparadas, sin envío acreditado. Esta jornada no incluye implementación ni experimentos.
