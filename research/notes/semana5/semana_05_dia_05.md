# Semana 5, día 5 — Consolidación bibliográfica y estado del arte

- **Jornada 25.** Fecha real 08/12/2026, planificada 25/12/2026, con 17 días naturales de adelanto.
- **Estado.** Día 25 y semana 5 cerrados documentalmente con veredicto **APTO CON PENDIENTES DOCUMENTADOS**. La auditoría incremental registró tres incidencias menores, resueltas en este cierre. Cobertura de 25 de 121 jornadas (20,66 %) y cinco semanas cerradas. Las 75 de 363 horas equivalentes planificadas expresan la cobertura del calendario.

## 1. Consolidación bibliográfica

Se cotejaron la [matriz](../../papers/literature-matrix.csv) y la [exportación de Better BibTeX](../../../references/references.bib). Los registros editoriales de FedCS y AdaComm se incorporaron a Zotero antes de esta consolidación. La matriz conserva 18 registros y 15 columnas, con 20 claves únicas en BibTeX, 18 comunes y ninguna ficha indirecta activa. Las 18 entradas anteriores se conservan. Yang y Luzón son referencias generales y figuran exclusivamente en BibTeX.

| Publicación | Decisión, identidad y evidencia |
|---|---|
| SCAFFOLD | Alta en la matriz como revisión dirigida de las variables de control y la deriva local (§4, algoritmo 1). Clave `pmlr-v119-karimireddy20a`. PDF editorial local cotejado con PMLR 119, pp. 5132–5143, ICML 2020; preprint arXiv:1910.06378. |
| FedCS | `nishioClientSelectionFederated2019` sustituye a `cand-yang-nishio-yonetani-2018` (Yang §4.4.2 y §4.5). Lectura selectiva de la selección síncrona por recursos y del entorno MEC simulado (§§III–IV). Takayuki Nishio y Ryo Yonetani, ICC 2019, pp. 1–7, DOI `10.1109/ICC.2019.8761315` en la exportación. PDF local del preprint arXiv:1804.08333v2, de 2018. |
| AdaComm | `wangAdaptiveCommunicationStrategies2019` sustituye a `cand-yang-wang-joshi-2019` (Yang §4.5). Lectura exploratoria del ajuste de la frecuencia común de comunicación en SGD local. Jianyu Wang y Gauri Joshi, MLSys 2019, vol. 1, pp. 212–229. El PDF local lleva la marca SysML 2019 y coincide en título y autores. Se identifica arXiv:1810.08313; el sufijo del adjunto y la granularidad del reloj experimental siguen por comprobar. La exportación carece de DOI. |
| FedAsync | Se retira `cand-yang-xie-2019` (Yang §4.5), identificado como *Asynchronous Federated Optimization*, de Cong Xie, Sanmi Koyejo e Indranil Gupta, arXiv:1903.03934. La referencia de mayo de 2019 corresponde a v3; se consultó v5 (diciembre de 2020) para identificar el mecanismo. Su agregación asíncrona con antigüedad de actualizaciones queda fuera del escenario principal. |
| TALLOP | Se mantiene en lectura selectiva. PDF local cotejado con arXiv:2610.22996v1 (16/10/2026); la exportación usa el identificador base. El preprint declara aceptación en ICPADS 2026. Quedan por verificar DOI editorial y ponderación exacta del servidor. |
| FedEff | Se mantiene como exploratoria. Artículo de *Scientific Reports* 15, 38860 (2025), DOI `10.1038/s41598-025-22672-1`. Sustenta el contraste de asignación de épocas y tiempo virtual en sus condiciones. Los redondeos y el presupuesto comparable siguen pendientes. |
| FedCompass | Antecedente secundario externo a la matriz, arXiv:2309.14675v2. Ficha y repositorio identificados. El texto y la regla exacta del planificador quedan pendientes de verificación. |

Se conservan las diferencias de versión entre registros y fuentes técnicas. La revisión de FedACS usa arXiv:2505.11304v4 y la de FedLGA usa arXiv:2112.11989v2. Para Luo et al., la revisión dirigida corresponde al preprint v1 y la ficha bibliográfica a la publicación editorial. Los datos y límites de estas correspondencias se detallan en la [nota del día 24](semana_05_dia_04.md).

**Niveles de evidencia acumulada en la matriz.** Nueve estudios técnicos: FedAvg, FedProx, FedNova, Zeng, FedaGrac, FedBalancer, ADEL-FL, FedACS y FedLGA. Cinco revisiones dirigidas: SCAFFOLD, FedShuffle/FedShuffleGen, Luo et al., FedAU y FedLin. Dos lecturas selectivas (FedCS y TALLOP) y dos exploratorias (AdaComm y FedEff).

## 2. Borrador académico

El [borrador del estado del arte](estado_del_arte_borrador.md) contiene 1224 palabras de cuerpo, excluidos encabezados, fórmulas en bloque, citas y el enlace al artefacto. Incluye 12 claves BibTeX y un enlace de apoyo al README del banco Android. Parte del [borrador de fundamentos](../semana2/fundamentos_memoria_borrador.md) y compara mecanismos y condiciones de evaluación. Integra los ejemplos publicados de FedACS y ADEL-FL con sus relojes respectivos. Se precisan los pesos relativos del conjunto participante en FedNova y el alcance de la ec. (31) y del teorema E.1 de FedShuffleGen. Se elimina una cita redundante en el pasaje de FedLGA.

Quedan pendientes la revisión personal, la integración y compilación en la plantilla académica y las comprobaciones técnicas referenciadas en las notas. En particular, el artefacto Android documenta latencias físicas y espera real a todos los clientes, con cierre temporal simulado al vencer el plazo. Falta identificar la revisión usada para producir los resultados publicados.

## 3. Balance de la semana 5

| Día | Resultado documentado |
|---|---|
| [21](semana_05_dia_01.md) | Búsqueda sobre pasos locales desiguales e incorporación de seis publicaciones. Seguimiento quincenal enviado el 07/12/2026, según confirmación del estudiante. |
| [22](semana_05_dia_02.md) | Zeng combina asignación de épocas por coste previsto y FedNova. FedaGrac calibra las direcciones locales; se registra la discrepancia entre la referencia local en el algoritmo y la formulación teórica. |
| [23](semana_05_dia_03.md) | FedBalancer combina selección de muestras, plazo y aceptación de modelos a tiempo. ADEL-FL asigna minibatches y admite contribuciones por capas. Se comparan relojes y se documenta la salvedad de simetría con lotes enteros. |
| [24](semana_05_dia_04.md) | FedACS corrige la influencia esperada mediante muestreo y FedLGA aproxima trabajo faltante. FedShuffleGen conecta variantes de ponderación, tasa y escala global. Cribado de ideas A–F y antecedentes próximos. |
| 25 | Consolidación de la matriz y de la exportación, primer borrador del estado del arte y siete preguntas preparadas para el tutor. |

**Mecanismos y medición.** La asignación fija el trabajo previsto. La aceptación determina qué contribuciones llegan a la ronda. La normalización cambia el peso efectivo del trabajo, separable de la escala global. La calibración altera la trayectoria local y el muestreo cambia qué clientes participan y con qué multiplicidad. La heterogeneidad de cómputo y la estadística pueden interactuar. Las rondas, el cómputo acumulado, el tiempo virtual con trazas, el tiempo modelado y las latencias físicas miden magnitudes distintas. FLASH usa tiempo virtual. ADEL-FL modela latencias. Android combina observación física y cierre simulado.

**Ideas exploratorias.** A interpola FedAvg y FedNova; B divide por una potencia de los pasos con escala global independiente; C adapta la normalización por ronda; D combina normalización parcial y muestreo; E estudia errores de predicción de trabajo o entrega; F cruza asignación y agregación en un diseño factorial. A y B se pueden representar en FedShuffleGen con trayectorias locales fijas y se conservan como comparadores de sensibilidad. La figura 4 evalúa un híbrido publicado. Las cotas del teorema E.1 están sujetas a sus hipótesis.

Se mantienen tres líneas candidatas: normalización adaptativa (C), corrección conjunta mediante muestreo (D) y robustez temporal con evaluación factorial (E y F). C, E y F tienen prioridad provisional; D queda como alternativa. La dispersión de pasos por sí sola no determina la conveniencia de normalizar. El registro del día 24 conserva cinco consultas de OpenAlex sin resultados, un HTTP 429 y dos tiempos de espera en arXiv, además de las ampliaciones web. La evidencia disponible no acredita originalidad ni permite elegir una contribución definitiva.

La literatura revisada ya aborda la asignación y aceptación bajo plazos, la normalización por trabajo, la calibración de trayectorias y la corrección mediante muestreo. Para el TFG queda por contrastar cuándo resulta útil adaptar la normalización, cuánto afectan los errores de predicción temporal y cómo interactúan la asignación y la agregación bajo presupuestos comparables. Son preguntas de investigación para el proyecto, con cobertura bibliográfica aún por delimitar.

## 4. Preguntas preparadas para el tutor

Estas siete preguntas están **preparadas, sin envío ni respuesta**. El seguimiento del 07/12/2026 es anterior y su respuesta sigue pendiente.

1. ¿Es suficiente una caracterización empírica reproducible del trabajo local desigual o se espera una contribución metodológica?
2. ¿Tiene interés científico adaptar la normalización por ronda si se mide cuándo cambia la influencia de los clientes y se controla la escala global?
3. ¿Qué errores de predicción temporal o de entrega interesa estudiar y con qué referencias o escenarios sería razonable representarlos?
4. ¿Es adecuado cruzar asignación fija/adaptativa y agregación convencional/normalizada con trazas emparejadas para medir también su interacción?
5. ¿Qué baselines son imprescindibles para separar efectos de asignación, normalización y selección sin exceder el alcance del TFG?
6. ¿Son aceptables perfiles heterogéneos y un reloj virtual calibrado con mediciones en CPU? ¿Qué validación se espera y cómo debería reportarse el tiempo real de ejecución?
7. ¿Cuál es el alcance experimental mínimo defendible en escenarios, presupuestos, semillas, repeticiones, umbrales de calidad y controles?

## 5. Pendientes y traspaso

Contribución definitiva, acreditación de originalidad, protocolo, factibilidad, reproducción, autoevaluación personal, integración en la plantilla y respuesta del tutor permanecen pendientes. El plan v2.1, p. 11, programa el día 26 para el 28/12/2026: clasificar limitaciones de los métodos revisados, seleccionar dos oportunidades de investigación y descartar las ya publicadas. Estas tareas quedan sin iniciar.
