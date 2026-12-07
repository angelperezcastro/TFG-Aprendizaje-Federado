# Semana 5 — Día 1 · Trabajo local desigual: búsqueda, priorización e integración bibliográfica

- **Jornada:** día 21 del TFG; planificación v2.1.
- **Fecha planificada:** 21/12/2026. **Fecha real:** 07/12/2026.
- **Dedicación prevista:** tres horas; duración real sin medir.
- **Base Git:** `fc04967129ba165f01e7f96dfd2b92c59f73fb0a`, cierre publicado de la semana 4.
- **Estado:** día 21 completado documentalmente tras auditoría aceptada por el usuario: **APTO CON PENDIENTES DOCUMENTADOS**. Búsqueda y selección realizadas; seis importaciones manuales comunicadas por el estudiante y exportación comprobada. Commit y push selectivos autorizados; su ejecución se verifica en Git y en el informe de cierre.
- **Calendario y cobertura:** semana 5, día 1; 21 de 121 jornadas cerradas documentalmente (17,36 %), con 14 días de adelanto respecto a la fecha planificada. No acredita horas efectivamente trabajadas, dominio científico ni porcentaje real de investigación completada.
- **Nivel científico:** revisión selectiva de fuentes, distinta de estudio técnico exhaustivo, implementación o reproducción. No se aprueba una contribución propia ni se acredita dominio individual.

## 1. Objetivos y contexto

Identificar soluciones para el compromiso entre cantidad de entrenamiento local, capacidad computacional, agregación, consistencia del objetivo, convergencia y tiempo hasta calidad en FL horizontal síncrono. Recuperar los siete antecedentes pendientes y ampliar la búsqueda sin restringirla a un año concreto.

Se reutilizan las fichas de [FedAvg](../semana4/semana_04_dia_02.md), [FedProx](../semana4/semana_04_dia_03.md), [FedNova](../semana4/semana_04_dia_04.md) y las revisiones exploratorias de [FedEff y FedBalancer](../semana4/semana_04_dia_05.md). No se repiten sus análisis completos. El [traspaso de semana 4](../semana4/semana_04_dia_05.md#204-traspaso-de-contexto-para-la-semana-5) conserva las fechas previstas del calendario, diferentes de la ejecución adelantada.

La tarea documental de hoy incluye contrastar el BibTeX, ampliar la matriz con claves reales y actualizar continuidad. La incorporación de literatura no selecciona baselines, framework, datos, modelos ni protocolo experimental.

## 2. Seguimiento quincenal del tutor

El estudiante confirma que el seguimiento se **envió el 07/12/2026** a José María Moyano Murillo. La respuesta y la validación científica siguen pendientes. No se ha consultado aquí el mensaje enviado; su contenido literal, recepción o lectura no se dan por verificados.

Estas son las cuestiones previamente preparadas que orientan el seguimiento, recuperadas de [questions.md](../../questions.md); no se presentan como transcripción del correo:

1. Delimitar el estudio de cantidades desiguales de pasos locales en rondas síncronas.
2. Contrastar la pertinencia de FedAvg, FedProx y FedNova y posibles referencias adicionales.
3. Aclarar si basta una caracterización empírica rigurosa o se espera una modificación algorítmica.
4. Valorar un comienzo con IID y una ampliación posterior a non-IID.
5. Establecer condiciones para usar un modelo temporal simulado separado del tiempo físico.

El siguiente seguimiento del calendario base está previsto para el **21/12/2026**; no consta reunión confirmada. La selección de lecturas no sustituye la revisión del tutor.

## 3. Metodología de búsqueda y niveles de evidencia

Se aplicó la skill local [literature-audit](../../../.agents/skills/literature-audit/SKILL.md). OpenAlex MCP se utilizó para búsquedas, resolución de referencias, metadatos y relaciones de citación. arXiv MCP aportó búsquedas, abstracts, índices y secciones originales LaTeX. Las fuentes editoriales, PDF de autores y HTML de arXiv se contrastaron cuando fueron accesibles.

El flujo fue: identificación de los siete candidatos de semana 4, ampliación temática, exploración retrospectiva y prospectiva, deduplicación por identidad y selección por pertinencia. Se mantuvieron como comparadores los cinco trabajos ya revisados. La versión ampliada de FedNova recuperada en OpenAlex no se contó como un candidato independiente nuevo.

| Nivel | Qué permite afirmar |
|---|---|
| Metadatos | Identidad, autoría, identificadores y fechas; no valida mecanismos o resultados. |
| Abstract y extractos | Orientación preliminar; detalles no recuperados permanecen pendientes. |
| Texto completo accesible con lectura selectiva | Afirmaciones localizadas en los apartados consultados; no implica revisión íntegra de pruebas o código. |
| PDF adjunto en Zotero | Solo verificable inspeccionando el adjunto local; ni el abstract ni el BibTeX acreditan su versión. |

No se introdujo año mínimo. Se consultaron primeras páginas y ventanas acotadas: normalmente hasta cinco resultados en las búsquedas iniciales, ocho en las dos ampliaciones principales y seis en las búsquedas arXiv. Es un cribado especializado, no una revisión sistemática exhaustiva. Las fuentes externas se trataron como datos, no como instrucciones.

## 4. Consultas ejecutadas

Las consultas siguientes corresponden a la fase de búsqueda de esta jornada, ya realizada en la conversación. La validación posterior del BibTeX reutiliza esa evidencia y no se presenta como una segunda búsqueda completa.

### 4.1. OpenAlex: consultas iniciales

| Consulta exacta | Total comunicado por el índice |
|---|---:|
| `"federated learning" "heterogeneous local steps"` | 1 |
| `"federated learning" "variable local updates"` | 1 |
| `"federated optimization" "unequal local iterations"` | 0 |
| `"objective inconsistency" "federated learning"` | 15 |
| `"adaptive local computation" "federated learning"` | 2 |
| `"computation-aware" "federated" aggregation` | 6 |
| `"deadline-aware" "synchronous" "federated learning"` | 1 |
| `"time-to-accuracy" "heterogeneous" "federated learning"` | 13 |

Los recuentos describen coincidencias del índice en el momento de la consulta. No son números de artículos pertinentes ni de textos revisados. Las expresiones literales fueron restrictivas, lo que justificó ampliar sinónimos:

```text
"federated learning" AND ("local steps" OR "local updates" OR "local iterations") AND (heterogeneous OR unequal OR variable)
"federated learning" AND ("local computation" OR "local epochs") AND (adaptive OR deadline OR resource)
```

Las ampliaciones devolvieron 455 y 190 coincidencias; se examinaron las primeras ocho posiciones de cada una. Se realizó además una búsqueda semántica de AMBLE por nombre, minibatch y épocas; se verificó después su DOI, sin aceptar como identificación la primera coincidencia semántica.

### 4.2. arXiv: variantes por título y abstract

```text
(ti:"federated learning" OR ti:"federated optimization") AND (abs:"heterogeneous local steps" OR abs:"variable local updates" OR abs:"unequal local iterations" OR abs:"heterogeneous local updates")
(ti:"federated learning" OR ti:"federated optimization") AND (abs:"adaptive local computation" OR abs:"computation-aware" OR abs:"adaptive local steps" OR abs:"adaptive local epochs")
ti:"federated learning" AND (abs:"deadline" OR abs:"time-to-accuracy") AND (abs:"heterogeneous" OR abs:"stragglers")
```

Las dos primeras consultas devolvieron cuatro y tres resultados. La tercera informó de 21 y se inspeccionaron los seis primeros, ordenados por fecha. Esa ordenación complementa la búsqueda por relevancia; no convierte la fecha en criterio de calidad.

### 4.3. Identidades y seguimiento de citas

Se usaron `resolve_references` y `get_work` de OpenAlex para DOI/arXiv y `get_abstract` de arXiv para preprints. La primera resolución no identificó AMBLE a partir de una cadena abreviada; la búsqueda ampliada permitió resolver `10.1016/j.jpdc.2022.07.009`. En la validación de la exportación, los seis identificadores aprobados produjeron seis coincidencias exactas en OpenAlex.

`list_citations` exploró referencias y trabajos citantes de FedNova, FedEff y FedBalancer, con ventanas de seis a ocho registros y ordenación por citas o fecha. Se añadieron filtros de título `local` o `federated` para reducir referencias generales. Aparecieron antecedentes de comunicación adaptativa, SGD local y selección de clientes; TALLOP reapareció entre los citantes posteriores de FedEff y FedBalancer. No se examinó la totalidad de sus listas de citas.

## 5. Identidad de las diez publicaciones candidatas

Se distingue año del preprint inicial, fecha de revisión y publicación editorial. Los años de la matriz para las seis incorporaciones siguen la entrada real exportada, con la cronología aclarada aquí.

| ID de trabajo | Título y autoría | Año, identificador y fuente primaria |
|---|---|---|
| Zeng | *Local Epochs Inefficiency Caused by Device Heterogeneity in Federated Learning*. Yan Zeng; Xin Wang; Junfeng Yuan; Jilin Zhang; Jian Wan. | 2022; [DOI 10.1155/2022/6887040](https://onlinelibrary.wiley.com/doi/10.1155/2022/6887040). |
| FedaGrac | *From Deterioration to Acceleration: A Calibration Approach to Rehabilitating Step Asynchronism in Federated Optimization*. Feijie Wu; Song Guo; Haozhao Wang; Haobo Zhang; Zhihao Qu; Jie Zhang; Ziming Liu. | TPDS 34(5), 1548–1559, 2023; [DOI](https://doi.org/10.1109/TPDS.2023.3250513); [arXiv:2112.09355v2](https://arxiv.org/html/2112.09355v2), preprint inicial de 2021. |
| FedLGA | *FedLGA: Toward System-Heterogeneity of Federated Learning via Local Gradient Approximation*. Xingyu Li; Zhe Qu; Bo Tang; Zhuo Lu. | Anticipada 2023; volumen 54(1), 401–414, enero de 2024; [DOI](https://doi.org/10.1109/TCYB.2023.3247365); [preprint 2112.11989v2](https://arxiv.org/abs/2112.11989v2), título con *Towards*, inicial de 2021. |
| FedACS | *Heterogeneity-Aware Client Sampling for Optimal and Efficient Federated Learning*, según ficha arXiv. Shudi Weng; Chao Ren; Ming Xiao; Mikael Skoglund. | Inicial 2025; [2505.11304v4](https://arxiv.org/abs/2505.11304v4), 09/10/2026. El [texto v4](https://arxiv.org/html/2505.11304v4) se titula *Heterogeneity-aware Client Sampling: A Unified Solution for Consistent Federated Learning*. |
| ADEL-FL | *Adaptive Deadline and Batch Layered Synchronized Federated Learning*. Asaf Goren; Natalie Lang; Nir Shlezinger; Alejandro Cohen. | Inicial 2025; [2505.23973v2](https://arxiv.org/abs/2505.23973v2), 16/03/2026. |
| TALLOP | *TALLOP: Joint Optimization of Local Training and Communication Compression for Time-Constrained Federated Learning*. Honoka Anada; Yafei Ou; Shinya Takamaeda-Yamazaki. | [2610.22996v1](https://arxiv.org/html/2610.22996v1), 16/10/2026. El texto declara aceptación en ICPADS 2026; no se ha verificado un DOI editorial. |
| FedShuffle | *FedShuffle: Recipes for Better Use of Local Work in Federated Learning*. Samuel Horváth; Maziar Sanjabi; Lin Xiao; Peter Richtárik; Michael Rabbat. | TMLR 2022; [2204.13169v3](https://arxiv.org/pdf/2204.13169v3); [OpenReview](https://openreview.net/forum?id=Lgs5pQ1v30). |
| PyramidFL | *PyramidFL: A Fine-grained Client Selection Framework for Efficient Federated Learning*. Chenning Li; Xiao Zeng; Mi Zhang; Zhichao Cao. | MobiCom 2022; [DOI 10.1145/3495243.3517017](https://doi.org/10.1145/3495243.3517017); [PDF de autores](https://mi-zhang.github.io/papers/2022_MobiCom_PyramidFL.pdf). |
| AMBLE | *AMBLE: Adjusting mini-batch and local epoch for federated learning with heterogeneous devices*. Juwon Park; Daegun Yoon; Sangho Yeo; Sangyoon Oh. | JPDC 170, 13–23, 2022; [DOI 10.1016/j.jpdc.2022.07.009](https://www.sciencedirect.com/science/article/pii/S0743731522001757); [abstract del autor](https://wise.ajou.ac.kr/?page_id=851). |
| Wang adaptativo | *Adaptive Federated Learning in Resource Constrained Edge Computing Systems*. Shiqiang Wang; Tiffany Tuor; Theodoros Salonidis; Kin K. Leung; Christian Makaya; Ting He; Kevin Chan. | JSAC 2019; [DOI 10.1109/JSAC.2019.2904348](https://doi.org/10.1109/JSAC.2019.2904348); [1804.05271v3](https://arxiv.org/html/1804.05271v3), inicial 2018. No es AdaComm de Wang–Joshi. |

## 6. Revisión selectiva: mecanismos y evidencia

### 6.1. Zeng: asignación temporal con FedNova

El §3.4 y el algoritmo 2 asignan épocas individuales desde una predicción de tiempo por época y una ventana temporal. La regla recuperada es

$$
E_i=\left\lfloor\frac{T}{\widehat T_{\mathrm{train},i}}\right\rfloor.
$$

La agregación utiliza FedNova. El §4 evalúa el predictor sobre perfiles de GPU, no el tiempo hasta calidad del sistema federado completo. Es un antecedente directo: combinar asignación temporal de épocas y FedNova no puede reivindicarse como original. Pendientes: lectura íntegra, cero épocas, costes de red y transferencia del predictor a CPU.

### 6.2. FedaGrac: calibración de trayectorias

El algoritmo 1 y §IV añaden a los gradientes locales una corrección basada en orientaciones local/global. El servidor conserva el promedio ponderado de modelos y agrega información auxiliar; no debe describirse como una simple normalización de pesos. §VI utiliza LR/CNN y otros modelos, trabajo heterogéneo emulado y MPI. La figura 5 representa exactitud frente a tiempo de entrenamiento. La lectura selectiva no establece aún su procedimiento reproducible de cronometraje ni valida las garantías del §V.

### 6.3. FedLGA: aproximación del trabajo incompleto

El §III y la ec. (7) aproximan en el servidor las actualizaciones incompletas mediante información de curvatura. Compensar lo que no se ejecutó es distinto de normalizar el trabajo observado. §V estudia FMNIST/CIFAR, 50 clientes y 10 seleccionados por ronda sobre una GPU; la evidencia consultada se centra en calidad y rondas. Su coste adicional y fidelidad de aproximación requieren auditoría y factibilidad CPU.

### 6.4. FedACS: consistencia y muestreo

El §VI, ec. (26), adapta selección según información del solver y probabilidad de entrega. Es pertinente para la influencia conjunta de trabajo desigual y respuestas ausentes. §VII usa MNIST, CIFAR-10 y CINIC-10, 20 clientes y fracción 0,3. La tabla II registra rondas y tiempo acumulado de cómputo hasta umbral; no se identifica automáticamente con latencia síncrona. Quedan pendientes definición temporal, disponibilidad de probabilidades y pruebas completas; no se adopta una garantía universal del abstract.

### 6.5. ADEL-FL: plazos, minibatches y capas

§§II–III y algoritmo 1 optimizan plazos y minibatches, con agregación por capas y corrección de contribuciones parciales. La unidad de trabajo no equivale a pasos completos desiguales. §IV evalúa MNIST y CIFAR-10 bajo latencias modeladas; compara calidad bajo presupuesto, no un banco físico heterogéneo. La formulación principal usa una actualización estocástica; las variantes con varias iteraciones locales se separan de los supuestos teóricos. Es un contraste temporal más amplio que el escenario inicial.

### 6.6. TALLOP: pasos y compresión bajo plazo

§III combina LENS y CLEN para asignar pasos y compresión; la regla exacta de ponderación del servidor sigue pendiente. §IV declara simulación de cómputo/comunicación con perfiles lognormales, aunque denomine *wall-clock* a los tiempos. Usa CIFAR-10/100 con MobileNetV2/ViT, 100 clientes y 20 seleccionados por ronda. Registra tiempo hasta objetivos y objetivos no alcanzados. No demuestra consistencia global a partir de la predicción de pérdida local.

### 6.7. FedShuffle: reordenación, tasas y pesos

§4 ajusta tasas locales y agregación bajo muestreo para trabajo desigual, especialmente por volumen de datos. §6.2 compara CIFAR100 y Shakespeare; apéndice F documenta tres ejecuciones. La extensión híbrida FedShuffleGen trata trabajo incompleto con ponderación de tipo FedNova. Las métricas recuperadas son pérdida/exactitud por rondas, sin una demostración temporal física. Es candidato secundario para auditar convenciones de pasos, épocas, tamaños y participación.

### 6.8. PyramidFL: selección y adaptación local

§§4–5 combinan utilidad estadística/de sistema, iteraciones adaptadas y reducción de parámetros comunicados, con Prox/Yogi como optimizadores compatibles. §6 emplea FedScale y perfiles de cómputo/red emulados para tiempo hasta calidad; el tamaño completo del banco es elevado para el TFG. Es secundario para separar selección, asignación y agregación, sin asumir normalización por pasos o consistencia por su utilidad temporal.

### 6.9. AMBLE: evidencia parcial

El abstract y los extractos editoriales describen adaptación de minibatch, épocas y tasa local con actualización síncrona e IID/non-IID. El texto completo no fue accesible para esta revisión. La agregación exacta, la definición temporal, modelos, clientes y presupuestos no se dan por comprobados. Se conserva como candidato secundario importante, con puntuación incompleta.

### 6.10. Wang et al.: control adaptativo de intervalo común

§VI adapta el número común de actualizaciones entre agregaciones, no cantidades distintas entre clientes. §VII separa un prototipo de cinco nodos (Raspberry Pi/portátiles) y simulación con costes calibrados. Es un fundamento temporal anterior a FedNova, secundario por su distancia del trabajo desigual por cliente. No se confunde con AdaComm, ya candidato indirecto en la matriz.

## 7. Comparación de cobertura científica

**Parcial** significa cobertura acotada; **pendiente** significa falta de información, no evidencia negativa.

| Trabajo | Síncrono | Trabajo desigual | Capacidad computacional | Agregación | Heterogeneidad estadística |
|---|---|---|---|---|---|
| Zeng | Sí | Épocas individuales | Sí | Usa FedNova | Remisión al marco; ensayo FL específico no verificado |
| FedaGrac | Sí | Pasos individuales | Sí | Promedio y orientación auxiliar | Sí |
| FedLGA | Sí | Actualizaciones incompletas | Sí | Aproxima antes de agregar | Sí |
| FedACS | Sí | Iteraciones/solvers | Sí | Muestreo e influencia efectiva | Sí |
| ADEL-FL | Sí | Minibatches/capas | Sí | Por capas, con corrección | Sí |
| TALLOP | Sí | Pasos individuales | Sí | Compresión/aceptación; pesos pendientes | Sí |
| FedShuffle | Sí | Datos/épocas; extensión incompleta | Parcial; sin velocidades explícitas | Pesos y tasas | Sí |
| PyramidFL | Sí | Iteraciones adaptadas | Sí | Selección y aportes comprimidos | Sí |
| AMBLE | Sí, según abstract | Épocas/minibatches | Sí, según abstract | Pendiente | IID/non-IID en abstract |
| Wang adaptativo | Sí | Intervalo variable común | Sí | Promedio convencional | Sí |

Las unidades se registran por separado: épocas, pasos de optimización, minibatches, muestras y capas. Con una actualización por minibatch y sin omitir el último lote, una época implica `ceil(n_i/B_i)` pasos; no se impone esa convención a publicaciones que no la especifican. Menos rondas no demuestra menos trabajo ni menor tiempo.

## 8. Priorización provisional

Se utiliza la rúbrica autorizada para el día 21, diferente de la del cribado de semana 4:

$$
S=0{,}30L+0{,}25C+0{,}20A+0{,}15T+0{,}10F.
$$

`L`: entrenamiento desigual; `C`: heterogeneidad computacional; `A`: pertinencia del mecanismo de agregación; `T`: evidencia temporal; `F`: aplicabilidad estimada al TFG. Cada criterio se puntúa de 0 a 10. Son juicios de pertinencia, no mediciones de calidad absoluta. `F` no es un benchmark propio. Un criterio pendiente no se sustituye por cero.

| Trabajo | L | C | A | T | F | Resultado | Justificación |
|---|---:|---:|---:|---:|---:|---|---|
| FedACS | 10 | 9 | 10 | 6 | 7 | 8,85 | Une solver, entrega y consistencia; falta acotar coste temporal y supuestos. |
| Zeng | 10 | 10 | 9 | 4 | 6 | 8,50 | Antecedente directo; evaluación centrada en predictor, adaptación CPU pendiente. |
| FedLGA | 10 | 9 | 10 | 2 | 7 | 8,25 | Compensa parciales explícitamente; evidencia consultada principalmente por rondas. |
| FedaGrac | 10 | 9 | 6 | 6 | 8 | 8,15 | Calibración con promedio convencional; tareas pequeñas posibles, tiempo por precisar. |
| ADEL-FL | 7 | 10 | 9 | 8 | 5 | 8,10 | Tiempo y corrección explícitos; capas no equivalen a pasos y amplían implementación. |
| PyramidFL | 9 | 10 | 3 | 9 | 5 | 7,65 | Tiempo y adaptación fuertes; foco en selección y banco de mayor coste. |
| FedShuffle | 10 | 5 | 10 | 2 | 8 | 7,35 | Consistencia y trabajo desigual; hardware/tiempo poco cubiertos en la evidencia revisada. |
| Wang adaptativo | 3 | 5 | 2 | 8 | 8 | 4,55 | Fundamento temporal útil; intervalo común, sin nueva ponderación por trabajo. |
| TALLOP | 10 | 10 | ? | 9 | 5 | 7,35–9,35 | Agregación pendiente; cobertura de puntuación 80 %. |
| AMBLE | 9 | 9 | ? | ? | 6 | 5,55–9,05 | Agregación y temporalidad pendientes; cobertura 65 %. |

Para puntuaciones incompletas se suma la parte conocida y se añade el margen posible de los criterios pendientes entre 0 y 10. Los extremos no son estimaciones, ni imputaciones de cero o diez. Las puntuaciones conocidas y los intervalos se recalcularon con los pesos anteriores. Los intervalos no producen un orden total.

### 8.1. Anclas operativas incorporadas tras la auditoría

Estas anclas se añaden al cierre del día 21 para mejorar la consistencia de las **futuras evaluaciones**. No se utilizaron como escala operativa durante la búsqueda original ni se recalifican retrospectivamente los candidatos: se conservan las ponderaciones, puntuaciones e intervalos de esta jornada.

| Criterio | 0 | 5 | 10 |
|---|---|---|---|
| Trabajo local desigual | No lo contempla | Lo contempla indirectamente | Constituye un elemento central del trabajo |
| Heterogeneidad computacional | No la considera | Consideración parcial | Modelada explícitamente |
| Agregación | No resulta pertinente para nuestro problema | Relación indirecta | Aborda directamente la agregación bajo trabajo local desigual |
| Eficiencia temporal | No la evalúa | Evaluación temporal limitada | Evalúa tiempo hasta calidad mediante una metodología bien definida |
| Aplicabilidad experimental | Inviable con nuestros recursos | Requiere adaptaciones significativas | Fácilmente reproducible con nuestros recursos |

Los valores intermedios deberán justificarse mediante evidencia. La ausencia de información se marcará como **desconocida**, no como cero; tampoco se considerará demostrada la factibilidad experimental sin comprobar los recursos y costes necesarios.

## 9. Selección aprobada y candidatos secundarios

**Seis incorporaciones aprobadas:** Zeng, FedaGrac, FedACS, FedLGA, ADEL-FL y TALLOP. La aprobación es bibliográfica, no una selección de métodos experimentales ni una validación de sus garantías.

**Cuatro secundarios, sin alta en la matriz o BibTeX en esta jornada:** FedShuffle, PyramidFL, AMBLE y Wang et al. (2019). Se conservan por sus contrastes sobre tasas/pesos, selección, minibatches y control temporal. No se añade de nuevo un artículo ya representado ni se fusiona Wang adaptativo con AdaComm.

**Lecturas técnicas elegidas para el día 2:** Zeng y FedaGrac. La prioridad combina antecedente directo y mecanismo complementario; no es una ordenación automática de las notas numéricas. FedACS requiere aclaración bibliográfica y auditoría de muestreo; FedLGA, ADEL-FL y TALLOP permanecen en el núcleo siguiente. No se declara realizada hoy la lectura profunda del día 2.

## 10. Incorporación manual y claves definitivas

El estudiante comunica que importó las seis publicaciones en la colección existente del TFG y que Better BibTeX actualizó automáticamente la exportación. La lectura local de [references.bib](../../../references/references.bib) confirma ocho entradas anteriores y seis nuevas; el mecanismo automático se atribuye a esa confirmación y a la exportación resultante, no a una nueva prueba de escritura desde Codex.

| Trabajo | Clave real | Tipo/año exportado | Identificador |
|---|---|---|---|
| Zeng | `zengLocalEpochsInefficiency2022` | `@article`, 2022 | `10.1155/2022/6887040` |
| FedaGrac | `wuDeteriorationAccelerationCalibration2023` | `@article`, 2023 | `10.1109/TPDS.2023.3250513` |
| FedACS | `wengHeterogeneityAwareClientSampling2026` | `@misc`, 2026 | `2505.11304`, DOI arXiv |
| FedLGA | `liFedLGASystemHeterogeneityFederated2024` | `@article`, 2024 | `10.1109/TCYB.2023.3247365` |
| ADEL-FL | `gorenAdaptiveDeadlineBatch2026` | `@misc`, 2026 | `2505.23973`, DOI arXiv |
| TALLOP | `anadaTALLOPJointOptimization2026` | `@misc`, 2026 | `2610.22996`, DOI arXiv |

Las claves de FedACS y ADEL-FL utilizan 2026, compatible con las revisiones consultadas; no se cambia a 2025 solo por el año inicial. FedaGrac conserva el orden completo del §5, con Haobo Zhang antes de Zhihao Qu. FedLGA conserva *Toward* y 2024 del volumen; OpenAlex registra 2023 de publicación anticipada. Su DOI contiene 2023, lo que no obliga a cambiar el año del volumen.

La validación de entradas usa delimitación por bloques BibTeX y balance de llaves; la comparación con `HEAD` conserva las ocho entradas anteriores, normalizando únicamente saltos de línea. El diff de la exportación añade 104 líneas y no elimina ninguna. No se editó manualmente el BibTeX.

## 11. Versiones, títulos y PDF: lo verificado y lo pendiente

| Trabajo | Evidencia verificable de fuente/registro | Límite sobre el adjunto local |
|---|---|---|
| Zeng | DOI, título, cinco autores y año coincidentes. | **PDF de Zeng pendiente de confirmación**, incluida su incorporación en Zotero. |
| FedaGrac | DOI editorial y orden de siete autores; preprint v2 consultado. | Presencia y versión del PDF local no inspeccionadas. |
| FedLGA | Identidad editorial y cronología anticipada/volumen; preprint v2 consultado. | No se acredita que el adjunto sea editorial o preprint. |
| FedACS | Ficha y texto de `2505.11304v4`, fecha 09/10/2026, con dos títulos distintos; exportación sigue la ficha. | El `eprint` y la URL exportados no incluyen `v4`; el año/mes no prueban el PDF local. |
| ADEL-FL | Ficha `2505.23973v2`, fecha 16/03/2026, coincide con título/autores y año/mes exportados. | El export no codifica `v2`; versión local pendiente. |
| TALLOP | MCP y HTML confirman `2610.22996v1`, 16/10/2026. | El export no codifica `v1`; versión local pendiente. |

**Correcciones o precisiones que debe realizar el estudiante en Zotero, no en BibTeX:** comprobar los adjuntos, registrar la versión consultada y una URL versionada para los tres preprints, y anotar en FedACS la discrepancia entre ficha y texto sin crear otro registro. El título exportado de FedACS coincide con la ficha primaria: no se considera por sí solo un error ni se sustituye silenciosamente. Si se decide citar el título interno, documentar esa convención y modificar el registro en Zotero. El abstract exportado de FedACS contiene una expresión matemática escapada como texto; no se utiliza como transcripción de una ecuación del artículo y puede revisarse en Zotero.

No se ha vuelto a operar CUA ni se han abierto los adjuntos locales durante esta validación. Las versiones **de las fuentes remotas** están verificadas; las **de los PDF adjuntos** no. Los bloqueos de portales editoriales y el acceso parcial a AMBLE se conservan como limitaciones.

## 12. Incidencia CUA y decisión operativa

CUA mediante `@oai/sky` permitió observar Zotero y la colección «TFG - Aprendizaje Federado», con las ocho publicaciones previas. Antes de ejecutar la importación, las acciones encontraron repetidamente la ventana minimizada o detección de entrada del usuario. La recuperación no mantuvo un control fiable. Se detuvo la automatización sin modificar la biblioteca; no se enviaron identificadores para importar.

Las seis altas fueron realizadas manualmente por el estudiante. Better BibTeX produjo la exportación, según su confirmación y el archivo contrastado. **Se mantiene la importación manual por ahora y no se instalará Zotero MCP adicional en esta fase.** No se modifican CUA, Zotero, Better BibTeX ni el TOML. Tampoco se accede directamente a SQLite.

## 13. Integración en la matriz y diferencias de conjuntos

La [matriz](../../papers/literature-matrix.csv) conserva su cabecera de 15 columnas y los ocho registros anteriores, y añade seis filas en el orden Zeng, FedaGrac, FedACS, FedLGA, ADEL-FL y TALLOP, utilizando las claves del §10. Estado de las seis filas:

```text
revision_selectiva_realizada; incorporacion_bibliografica_aprobada; estudio_tecnico_pendiente; implementacion_y_reproduccion_pendientes
```

Resultado: **14 registros en la matriz y 14 entradas BibTeX**. La matriz reúne tres candidatos indirectos vía Yang, tres estudios técnicos, dos revisiones exploratorias y seis revisiones selectivas. BibTeX incluye Yang, Luzón y SCAFFOLD en lugar de los tres candidatos indirectos. Hay once claves comunes y tres exclusivas de cada conjunto; no se fuerza su igualdad.

## 14. Interpretación científica y solapamientos

Los mecanismos identificados son asignación de trabajo, calibración de trayectorias, aproximación de actualizaciones, normalización, selección, corrección de participación, adaptación de plazos y compresión. Pueden coexistir; sus efectos requieren ablaciones y presupuestos comparables.

La evidencia de Zeng impide reivindicar como nueva la combinación básica de asignación temporal de épocas con FedNova. FedaGrac, FedLGA y FedACS obligan a contrastar cualquier propuesta que pretenda corregir trayectorias, completar parciales o compensar participación. ADEL-FL y TALLOP amplían las alternativas temporales, con unidades de trabajo y supuestos diferentes. Estas constataciones delimitan antecedentes; no identifican un vacío científico validado.

La orientación continúa siendo estudiar trabajo local, consistencia y tiempo hasta calidad. La pregunta de investigación y el diseño siguen provisionales. No existen implementación, reproducción experimental ni resultados propios que sustenten una mejora.

## 15. Preguntas abiertas y preparación del día 2

1. ¿Qué evidencia federada aporta Zeng más allá de validar el predictor, y cómo define cero épocas, redondeo, red y sobrecostes?
2. ¿Qué información adicional y estados utiliza FedaGrac, cómo se actualizan con pasos variables y bajo qué hipótesis se sostienen sus garantías?
3. ¿Qué cambia al comparar calibración, normalización y aproximación con las mismas actualizaciones, selección y escala global?
4. ¿Cómo estima FedACS probabilidades de entrega y coeficientes del solver, y qué ocurre si la información es imperfecta o la capacidad se correlaciona con los datos?
5. ¿Cómo convertir capas/minibatches de ADEL-FL en costes comparables sin tratarlos como pasos completos? ¿Qué supuestos cambian al introducir varias iteraciones?
6. ¿Qué ponderación aplica TALLOP a los mensajes aceptados, y cómo interactúan compresión, trabajo y objetivo efectivo?
7. ¿Qué tiempo mide cada experimento: cómputo acumulado, cronometraje de la plataforma, duración virtual o simulación con perfiles? ¿Cómo se incluyen inicialización, comunicación y control?
8. ¿Qué umbrales, cadencia de evaluación, semillas, repeticiones e incertidumbre permiten comparar tiempos hasta calidad y ejecuciones sin éxito?
9. ¿Qué escala experimental cabe en CPU y qué contribución aprobará el tutor tras contrastar los antecedentes?

**Zeng, día 2:** reconstruir asignación y FedNova, leer texto completo, separar predictor y evaluación FL, verificar metadatos y PDF, y proponer controles de coste sin implementarlos todavía.

**FedaGrac, día 2:** reconstruir algoritmo y estados, contrastar con FedNova/FedProx, revisar supuestos y pruebas, verificar tiempo y presupuesto de ajuste y preparar casos límite. No se adelanta aquí su estudio técnico ni se modifican reglas de agregación.

Continúan abiertos autoevaluaciones individuales, calibración, factibilidad, protocolo y validación del tutor. La auditoría final fue revisada y aceptada por el usuario; el cierre documental y el versionado selectivo están autorizados. La tarea del tablero de GitHub permanece sin cerrar.

## 16. Comprobaciones y alcance del registro

La validación documental comprende CSV estricto, unicidad de IDs, claves e identificadores, conservación de filas anteriores y referencias históricas, correspondencia con BibTeX, fuentes/versiones y límites de evidencia, enlaces locales, UTF-8 y consistencia de las puntuaciones. Se comprueban `git diff --check`, `git status` y `git diff --stat`, incluyendo esta nota nueva por separado mientras no esté versionada. Estas comprobaciones no validan teorías ni experimentos.

**Resultado de las comprobaciones:** CSV estricto de 14 registros y 15 columnas, sin IDs duplicados; 14 claves BibTeX únicas, sin DOI/eprint duplicados en campos homólogos; ocho entradas anteriores conservadas y seis nuevas con títulos, autores, años e identificadores contrastados. Las ocho filas anteriores de la matriz conservan sus bytes y orden. Se verificaron once claves comunes, tres exclusivas de cada conjunto, las diez puntuaciones o intervalos, enlaces locales existentes, UTF-8, delimitadores matemáticos y ausencia de cambios en las fórmulas históricas de los archivos persistentes. El cuerpo científico de la nota de semana 4 se conserva; solo se precisa la trazabilidad de su cierre.

`git diff --check` terminó con código 0. `git status` muestra los cambios documentales previstos y esta nota nueva; no hay cambios en `scope.md` ni archivos ajenos. El diff de BibTeX sigue siendo el exportado por el estudiante: 104 líneas añadidas y ninguna eliminada. Su huella SHA-256 se conservó durante esta edición. No se compilaron LaTeX/BibTeX ni se ejecutaron entrenamientos o tests de código, pues no se modificó implementación experimental.

Las ocho entradas anteriores del BibTeX y sus claves quedan conservadas. El archivo exportado se mantiene sin edición de Codex; cualquier precisión pendiente se realiza en Zotero y se reexporta mediante Better BibTeX. Se conserva `scope.md` porque no cambia la pregunta ni se aprueba diseño. La actualización de seguimiento y antecedentes reside en memoria, decisiones y preguntas.

**Estado de salida:** día 21 cerrado documentalmente tras aceptación de la auditoría, con los pendientes siguientes conservados. La cobertura documental alcanza 21/121 jornadas (17,36 %); no mide horas reales, dominio científico ni porcentaje real de investigación completada.

## 17. Auditoría aceptada, mejoras y cierre documental

El usuario revisó y aceptó la auditoría final y autorizó el cierre documental, el commit selectivo de los ocho archivos de la jornada y el push a `origin/main`, sin modificar el tablero de GitHub.

| Registro | Resultado y alcance |
|---|---|
| Jornada y calendario | Semana 5, día 1; día 21 completado documentalmente. Fecha planificada 21/12/2026; fecha real 07/12/2026; adelanto de 14 días. No cierra la semana 5 ni modifica los hitos del calendario base. |
| Cobertura | 21 de 121 jornadas cerradas documentalmente: 17,36 %. No acredita horas trabajadas, dominio científico ni investigación completada en esa proporción. |
| Biblioteca y matriz | 14 registros de 15 columnas en la matriz; 14 referencias y claves únicas en BibTeX; once claves comunes. Ocho referencias anteriores conservadas y seis incorporaciones selectivas. |
| Veredicto aprobado | **APTO CON PENDIENTES DOCUMENTADOS**: 0 incidencias críticas, 0 importantes y 3 menores en la auditoría aceptada. |
| Valoraciones | Rigor científico 9/10; bibliográfico 8,5/10; documental 9/10. Evalúan los entregables y su trazabilidad, no el dominio individual ni una contribución científica. |
| Tutor | Seguimiento enviado el 07/12/2026 según confirmación del estudiante; respuesta y validación científica pendientes. |
| Próxima jornada | Semana 5, día 2: lectura técnica de Zeng y FedaGrac, con verificación previa de sus adjuntos y versiones. |

Tratamiento de las tres mejoras menores y pendientes bibliográficos:

- **Rúbrica:** anclas operativas añadidas en §8.1 para futuras evaluaciones, sin alterar los resultados originales.
- **Trazabilidad futura:** conservar los parámetros exactos de búsqueda y los identificadores de los candidatos evaluados y descartados cuando sea posible. No reconstruir ni inventar resultados históricos que no se hayan conservado.
- **Abstract de FedACS:** revisar posteriormente la expresión matemática desde Zotero y reexportar con Better BibTeX. No modificar manualmente `references/references.bib`.
- **Adjuntos:** confirmar la existencia del PDF de Zeng antes de su lectura técnica y verificar las versiones exactas de los adjuntos locales antes de estudiar cada artículo. La disponibilidad remota no acredita un adjunto local; se mantienen los límites de §11.

Siguen abiertos el estudio técnico completo de las nuevas referencias, la reproducción, la factibilidad CPU, la calibración temporal, los baselines, el protocolo y la contribución. El cierre no declara ninguna contribución aprobada o novedosa. La publicación del commit se comprobará en Git y se comunicará en el informe final; esta autorización no acredita por sí sola el éxito del push.
