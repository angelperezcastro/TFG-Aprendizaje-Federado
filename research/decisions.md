# Registro de decisiones

| Fecha | Decisión / estado | Evidencia o motivo | Validación del tutor |
|---|---|---|---|
| 23/11/2026 | Priorizar fundamentos y revisión antes de implementar un método | El TFG debe ser investigación científica | Pendiente |
| 23/11/2026 | Usar Codex + AGENTS.md; planificar Zotero y Better BibTeX | Trazabilidad, citas y contexto persistente | No requiere validación metodológica |
| 23/11/2026 | Comparar Flower y fluke; FLGo como opción alternativa | Pasos locales configurables y CPU limitada | Pendiente de benchmark técnico |
| 23/11/2026 | No asumir novedad de reponderaciones simples frente a FedNova | Hay antecedentes de normalización de actualizaciones | Pendiente de estado del arte |
| 23/11/2026 | No instalar MLflow hasta que los pilotos justifiquen un tracker | Evitar MLOps innecesario | No requiere validación metodológica |

Añadir aquí las decisiones confirmadas y su fecha; no convertir hipótesis en decisiones definitivas.

## 23/11/2026 — incorporación planificada de cuatro herramientas adicionales (sin ejecución)
- Añadir principios de Ponytail como skill local `minimal-code` (15/01/27), con instalación oficial solo tras revisión.
- Crear `deep-code-review` inspirado en Thermos para auditar baselines (05/02/27) y método candidato (12/02/27). No equiparar el plugin Cursor a Codex.
- Añadir revisión académica selectiva basada en Anti-Slop a `thesis-review` (09/04/27), sin automatización de autoría ni cambios de citas.
- Graphify CLI solo bajo evidencia de problemas de recuperación de contexto y piloto limitado (19/02/27).
- OmniRoute descartado hasta que exista una necesidad real de enrutamiento de proveedores de modelos.
- Estos cambios no afectan decisiones científicas, calendario de tutor, total de 363h o ausencia de resultados experimentales.

## 27/11/2026 — decisiones de documentación y criterios científicos

**Nota de interpretación:** las entradas anteriores recogen tanto decisiones de organización como propuestas y tareas previstas; que una entrada figure en el registro **no significa que el tutor haya aprobado el diseño científico**.

| Categoría | Acuerdo de trabajo o criterio | Fundamento / evidencia | Estado |
|---|---|---|---|
| Documentación | Conservar las respuestas originales de aprendizaje y sus versiones corregidas; crear un índice bibliográfico separado. | Apuntes de los días 2–4 y `research/notes/semana1/2026-11-27-consolidacion-semana1.md`. | Acuerdo documental de esta jornada; no modifica resultados |
| Bibliografía | Citar páginas impresas y distinguir fundamento teórico de hipótesis o inferencia metodológica. | Yang (2019), algoritmo 4.1 y ecuación (4.6), pp. 59–60; Luzón (2024), §§III y V. | Criterio de integridad científica |
| Alcance | Mantener HFL síncrono cliente-servidor como punto de partida, sin fijarlo todavía como diseño definitivo. | Delimitación conceptual del día 3. | Provisional; pendiente de tutor |
| Agregación | Usar FedAvg ponderado por muestras como concepto estudiado, sin asumir que la ponderación depende de pasos locales. | Ejercicio manual del día 4; Yang (2019), ecuación (4.6). | Fundamento teórico estudiado; no es selección experimental |
| Metodología | Tratar por separado capacidad de hardware, pasos locales, cantidad/distribución de datos y comunicación. | Escenarios de heterogeneidad del día 3. | Criterio para formular experimentos; diseño pendiente |
| Métricas | No confundir duración de una simulación en una máquina con tiempo virtual estimado para dispositivos reales. | Corrección de la pregunta 4 del día 5. | Criterio de interpretación; modelo temporal pendiente |
| Estado del proyecto | No atribuir implementación, pruebas, hallazgos ni aportación original al trabajo realizado hasta ahora. | Solo existen apuntes y ejercicios didácticos. | Verificado en la documentación revisada; reevaluar al comenzar experimentos |

### No decidido ni aprobado

- Algoritmos definitivos de comparación: FedAvg, FedProx y FedNova **siguen siendo candidatos**.
- Reglas exactas para asignar pasos o épocas a cada cliente.
- Particiones IID/non-IID, modelos, datasets, hiperparámetros y tamaño del experimento.
- Framework experimental final (Flower, fluke u otra alternativa).
- Fórmula y justificación de tiempo virtual; métricas y protocolo de validación.
- Naturaleza de la contribución científica: estudio empírico o modificación algorítmica.

**Próximo seguimiento con el tutor previsto:** 07/12/2026, según la indicación al documentar el día 11. El envío de la consulta estaba previsto para el 30/11/2026; no consta su realización ni respuesta en el repositorio. La revisión científica sigue pendiente de indicaciones verificables de José María. Registrar la respuesta con fecha antes de convertir una propuesta en decisión.

## 30/11/2026 — saneamiento e incorporación del seguimiento de semana 2

| Categoría | Registro verificable o criterio | Evidencia / estado |
|---|---|---|
| Calendario | Iniciar semana 3 (día 11) el 30/11/2026, frente al 07/12/2026 originalmente previsto. | Indicación expresa del usuario; no altera automáticamente hitos ni certifica horas reales. |
| Evidencia de aprendizaje | Distinguir apuntes, ejercicios y borrador disponibles de lecturas, autoevaluaciones y aprendizaje personal verificados. | `research/notes/semana2/semana_02_dia_05.md`, §§1 y 11; no registrar toda la semana como aprendizaje completado. |
| Fundamentos | Separar objetivo global y agregación, pesos globales y de participantes, y unidades de trabajo local. | Síntesis de semana 2, §§3–4; fundamentos documentados, no elecciones experimentales. |
| Interpretación científica | Distinguir deriva local e inconsistencia del objetivo; explicitar los supuestos de las aproximaciones y modelos temporales. | Síntesis de semana 2, §§5–6; ejemplos didácticos, sin resultados empíricos ni superioridad demostrada. |
| Estado del diseño | Mantener como propuestas la matriz IID/non-IID × trabajo igual/desigual y la participación completa inicial. | Síntesis de semana 2, §8; SCAFFOLD es literatura pertinente, no baseline seleccionado. Los métodos y frameworks siguen pendientes. |
| Integridad documental | Conservar los cuatro apuntes de semana 1 en `research/notes/semana1/` y corregir sus referencias internas. | Texto comparado con HEAD antes de editar: sin pérdidas, normalizando saltos de línea. Las correcciones posteriores se limitan a formato, bibliografía y seguimiento. |
| Bibliografía | Unificar la editorial de Yang et al. (2019) como Morgan & Claypool Publishers para la edición identificada. | Entrada `2019YangFederated` de `references/references.bib` y metadatos contrastados documentados en semana 2; sin nueva verificación externa en esta sesión. |
| Configuración local | Recomendar aplazar el versionado de `.serena/.gitignore` y `.serena/project.yml`. | El primero excluye caché y configuración local; el segundo no define servidores de lenguaje ni comando de activación. No se justifica aún como configuración compartida. Ambos quedan sin cambios ni seguimiento. |

**Pendientes:** consulta y validación del tutor, lecturas detalladas de los artículos, matriz de literatura, revisión personal del borrador, factibilidad CPU y protocolo experimental. No se aprueba hipótesis, contribución, algoritmo ni framework. Durante el saneamiento inicial no se realizó commit ni push.

### Cierre del día 11 — 30/11/2026

- Registrar la verificación de localizadores de Yang y Luzón realizada mediante ChatGPT sobre los PDF originales, según confirmación del usuario; no atribuir inspección directa a Codex. El apunte del día 11 contiene el detalle y la denominación exacta sección V, apartado c), *Aggregation Strategy*.
- Incorporar los diez temas comunicados de la autoevaluación como síntesis de los enunciados originales, sin transcripción literal; conservar 6,1/10 y 9/10 y la observación sobre la justificación de influencia efectiva en la pregunta 8.
- Autorizar, por instrucción expresa de cierre, un único commit selectivo del saneamiento y el día 11 y `git push origin main` tras validar y revisar el índice. Excluir Serena y archivos ajenos; mantener el seguimiento del tutor el 07/12/2026 y no adelantar el día 12.

## 02/12/2026 — día 15 y auditoría de fundamentos

Se mantienen los criterios científicos y las decisiones pendientes anteriores; no se vuelven a registrar como elecciones nuevas. Fuente: [semana 3, día 5](notes/semana3/semana_03_dia_05.md), especialmente §§8 y 20–23.

| Tipo de registro | Contenido verificable o propuesta | Estado / validación |
|---|---|---|
| Decisión documental | Integrar la auditoría y el cierre semanal en el apunte del día 15 y resumirlos en la memoria; conservar apuntes históricos y corregir el README desactualizado. | Organización de esta jornada; sin cambio científico. Preparación inicial sin commit ni push; cierre documental ratificado por instrucción expresa del usuario y versionado selectivo autorizado tras validar y revisar el índice. |
| Convención local de notación | Hoy $p_i^t$ representa el peso explícito de participantes y $q_i^t$ el coeficiente efectivo aproximado; se documenta su equivalencia con $q_i^t$ y $\alpha_i^t$ anteriores. | Convención del nuevo apunte; no modificación masiva del historial. |
| Recomendación | Comenzar con simulación controlada por coste y reproducibilidad, distinguiendo tiempo físico y virtual. | Provisional; calibración, factibilidad y validación del tutor pendientes. No framework seleccionado. |
| Propuesta metodológica | Contrastar políticas por pasos y por tiempo, con comparaciones separadas por rondas, trabajo total, tiempo, calidad o comunicación; control explícito de datos y velocidades. | Pendiente de diseño y tutor; no se exige igualar todos los presupuestos simultáneamente. |
| Hipótesis | H2–H4 permiten orientar caracterización y exploración; H1 es principalmente consecuencia del modelo temporal. | Sin contraste experimental ni novedad demostrada; originales y revisión humana pendientes. |
| Decisión pendiente | Contribución, algoritmos, modelos, datos, framework, indicadores, métricas y protocolo. | No hay nuevas decisiones aprobadas por el tutor. Seguimiento previsto 07/12/2026. |

La separación de factores, tamaños, evidencia y relojes y la exclusión inicial de privacidad avanzada se conservan según scope.md. No se presentan como acuerdos nuevos del tutor. Las actividades de semana 4 se registran como pendientes, sin ejecutarlas.

## 02/12/2026 — día 16: identificación y matriz exploratoria aprobada

Jornada planificada para el 14/12/2026 y realizada anticipadamente; no modifica los hitos. Evidencias y procedencias en el [apunte del día 16](notes/semana4/semana_04_dia_01.md). Las previsiones de semana 4 de la entrada anterior describían el estado al día 15.

| Tipo de registro | Información nueva | Estado / límite |
|---|---|---|
| Herramientas | OpenAlex MCP oficial configurado por Streamable HTTP global y OAuth, habilitado; 19 herramientas y nueve llamadas satisfactorias a `search_works`, `get_work` y `get_my_account`, según el usuario. `literature-audit` usada y validada para identificación y matriz. | Validación funcional limitada a esas operaciones; cuota restante no verificable. Sin nuevas llamadas durante el cierre. |
| Criterio bibliográfico | Conservar AISTATS 2017, MLSys 2020 y NeurIPS 2020 frente a metadatos mezclados de preprints o versiones posteriores; distinguir DOI arXiv y editorial. Zotero/Better BibTeX depurados según el usuario; ISBN de Yang `978-1-68173-698-3` conservado. | Seis claves únicas verificadas localmente; fuentes primarias prevalecen. No modificación de BibTeX en este cierre. |
| Decisión documental aprobada | Incorporar las tres filas revisadas de FedAvg, FedProx y FedNova con claves Better BibTeX, sin alterar las 15 columnas ni los tres registros anteriores. | Aplicado y validado. Estado exacto: `exploratoria; revision_preliminar_aprobada; estudio_tecnico_individual_pendiente`. Revisión humana y externa comunicada por el usuario; no aprobación metodológica del tutor. |
| Interpretación preliminar propia | La normalización de actualizaciones no constituye por sí sola una política óptima de asignación del presupuesto local. | Cuestión de diseño abierta; no contribución novedosa ni resultado experimental del TFG. |
| Cierre y continuidad | Nota diaria y contexto mínimo; día 17 dedicado a FedAvg, incluida su participación parcial, y actualización de ficha tras revisión. | Sin cambios de alcance ni baselines definitivos. Cuestionario sin respuestas individuales ni calificación. Sin commit ni push, pendientes de autorización posterior. |

Se conservan los criterios metodológicos anteriores y los pendientes del tutor; no se vuelven a aprobar hipótesis, protocolo, framework o contribución por cerrar documentalmente la jornada.

## 04/12/2026 — día 17: estudio técnico de FedAvg y cierre documental

Jornada planificada para el 15/12/2026. El usuario aprueba la actualización científica y solicita el cierre documental. Evidencia: [nota técnica del día 17](notes/semana4/semana_04_dia_02.md), especialmente §§5, 10–16. Se reutiliza el estudio realizado; no se repite la revisión bibliográfica.

| Tipo de registro | Información nueva o precisión | Estado / límite |
|---|---|---|
| Decisión documental | Conservar el estudio completo en la nota y resumir contexto, conclusiones y pendientes en memoria; cerrar documentalmente el día 17. | Antes del cierre: 1059 líneas, 16 apartados y 59 bloques matemáticos. Núcleo técnico conservado; matriz aprobada intacta durante el cierre. |
| Conclusiones consolidadas | Pesos explícitos por muestras e influencia efectiva aproximada son distintos; trabajo desigual puede desplazar un punto fijo bajo condiciones, sin cambiar necesariamente el óptimo. | Derivaciones propias del informe, no teoremas de McMahan ni novedad reivindicada. IID no implica objetivos empíricos exactamente iguales. |
| Participación y métricas | Alternativas parciales caracterizadas y texto de FedSGD favorable a la normalización participante; implementación histórica todavía pendiente. Rondas y cálculos de minibatches no son FLOPs ni tiempo. | No fijar una convención histórica no verificada ni inferir aceleración temporal equivalente. |
| Recomendaciones, no decisiones definitivas | Se conservan las propuestas anteriores; se concretan C=1 inicial, parcial posterior justificada y diseño 2x2 IID/non-IID × trabajo igual/desigual. Presupuestos, tiempo hasta calidad, semillas, repeticiones e incertidumbre siguen como criterios candidatos. | Separar capacidad, volumen, distribución y pasos; detalles en §§12 y 16.4 de la nota. Protocolo no aprobado. |
| Evaluación y continuidad | Revisiones externas 9,6/10 del informe y 9,8/10 de la propuesta; autoevaluación individual pendiente. Día 18 dedicado a FedProx, con actualización de matriz tras revisión. | Sin aprendizaje personal certificado, implementación, reproducción ni validación metodológica del tutor. Sin staging, commit o push; requieren autorización posterior. |

Se mantienen pendientes calibración temporal, factibilidad CPU, protocolo, baselines y contribución. Las autorizaciones de versionado de jornadas anteriores no se extienden a esta.

## 04/12/2026 — día 18: estudio técnico de FedProx y cierre documental

Jornada planificada para el 16/12/2026. Cierre documental autorizado tras aprobar la actualización científica. Evidencia: [nota de FedProx](notes/semana4/semana_04_dia_03.md), §§3–14 y 16. Se reutilizan la lectura oficial y las verificaciones previas, sin nueva auditoría bibliográfica.

| Tipo de registro | Información nueva o precisión | Estado / límite |
|---|---|---|
| Decisión documental | Integrar el cierre en la nota y actualizar solo contexto mínimo. Antes del cierre: 1295 líneas, 16 apartados y 78 bloques matemáticos; conservar núcleo técnico, ejercicios y autoevaluación. | Matriz aprobada intacta durante este paso; la actualización anterior solo afectó FedProx, con precisión sobre E=1. Sin cambios en BibTeX, alcance o nota de FedAvg. |
| Conclusiones y atribución | Aceptación de parciales y proximalidad son mecanismos distintos; garantías condicionadas y muestreo teórico/experimental diferentes. Los puntos fijos y coeficientes aproximados son desarrollos didácticos propios. | No hay normalización explícita general ni garantía de eliminar desplazamiento; rondas y el 22 % de exactitud no prueban ahorro temporal. Detalles en la nota, no demostraciones duplicadas aquí. |
| Recomendaciones, no decisiones definitivas | Mantener FedProx como candidato prioritario; ablaciones de aceptación/proximalidad; igualar participantes, pasos, pesos, datos, órdenes de minibatches y solver para aislar proximalidad; controlar mu/eta y presupuesto de ajuste. | Se conserva el diseño factorial provisional; gamma no sustituye pasos. Separar estabilización, normalización, consistencia y tiempo. Protocolo y selección definitiva pendientes. |
| Evaluación y pendientes | Según el usuario, 9,6/10 del informe y 9,8/10 de la propuesta; autoevaluación individual pendiente. Incertidumbres operativas y de reproducción en §14.5 de la nota y seguimiento en questions.md. | Son valoraciones documentales, sin dominio individual certificado, implementación, experimentos ni validación del tutor. |
| Continuidad y permisos | Preparar objetivos del día 19 en §16.6, sin estudiar aún FedNova; mantener una conversación por semana salvo problemas de contexto, rendimiento o cambio de fase. | Cierre documental del día 18, sin cerrar semana 4. No staging, commit ni push; versionado requiere autorización posterior. |

Permanecen pendientes calibración temporal, factibilidad CPU, protocolo, baselines y contribución; no se transforman recomendaciones ni ejemplos en decisiones científicas aprobadas.

## 04/12/2026 — día 19: estudio técnico de FedNova y cierre documental

Jornada planificada para el 17/12/2026 en la planificación v2.1. El usuario aprueba la actualización científica y autoriza el cierre documental. Evidencia y resultados exactos en la [ficha de FedNova](notes/semana4/semana_04_dia_04.md), §§6–14. Remisiones a [FedAvg](notes/semana4/semana_04_dia_02.md) y [FedProx](notes/semana4/semana_04_dia_03.md).

| Tipo | Registro y alcance |
|---|---|
| Cierre documental | Integrar el registro diario sin tocar el núcleo técnico. La nota previa tenía 743 líneas, 38 bloques matemáticos, 14 apartados, cinco ejercicios, una comprobación crítica adicional y diez preguntas con soluciones. La matriz ya aprobada se conserva íntegra. |
| Comparación acumulada | FedAvg es la referencia convencional y el trabajo desigual puede reponderar su dirección. FedProx combina parciales y proximalidad, con posible amortiguación y cambio de escala. FedNova normaliza por el solver y separa escala de pesos estadísticos. La deriva, la asignación del trabajo y el tiempo físico siguen siendo cuestiones distintas. Los tres se mantienen como baselines candidatos prioritarios. |
| Controles candidatos | Participación completa inicial y SGD común. Diseño IID/non-IID × trabajo igual/desigual. Igualar participantes, datos, minibatches y trabajo al comparar agregación. Variar pesos con escala fija y escala con pesos fijos. Separar proximalidad y aceptación de parciales. Recalcular el normalizador si cambia el solver y controlar conjuntamente tasa, trabajo y parámetros proximales. |
| Presupuestos candidatos | Contabilizar ajuste de hiperparámetros y comparar por rondas, pasos, ejemplos procesados y tiempo hasta calidad común. La consistencia del objetivo y la eficiencia temporal se evaluarán por separado. Protocolo y selección definitiva pendientes. |
| Auditoría propia y prioridades | Las observaciones de §6.6 sobre (69) y (142) quedan registradas con alcance acotado. El teorema 3 completo y la originalidad siguen por determinar. La auditoría no se convierte en prioridad de búsqueda. Las prioridades bibliográficas acordadas como preliminares figuran en [preguntas](questions.md). |
| Evaluación y continuidad | Las valoraciones de 9,7/10 y 9,9/10 evalúan documentos. Autoevaluación, implementación, reproducción, calibración temporal, factibilidad en CPU, validación del tutor y contribución pendientes. Se mantiene una conversación por semana salvo problemas de contexto, rendimiento o cambio importante de fase. Objetivos del día 20 en §14.3 de la ficha. Versionado del día 19 pendiente de autorización. |

## 07/12/2026 — cierre documental del día 20 y de la semana 4

El usuario aprobó la actualización científica y bibliográfica y autorizó este cierre. La [nota del día 20](notes/semana4/semana_04_dia_05.md), §§1–20, contiene evidencia y localizadores. La jornada 20 de 121 estaba planificada para el 18/12/2026, con tres horas previstas y duración no medida.

| Tipo | Registro y alcance |
|---|---|
| Herramientas y documentación | arXiv MCP 0.8.2 queda validado dentro de Codex para las operaciones probadas. Se conserva el flujo OpenAlex–arXiv–Zotero/Better BibTeX con revisión de fuentes primarias y propuesta previa mediante `literature-audit`. Configuración, protocolo, inventario y caché en §§1–8 de la nota. La discrepancia histórica del TOML queda abierta por ausencia de una copia anterior identificada. |
| Integración aprobada | El usuario realizó las dos importaciones manuales y Better BibTeX exportó `narmadhaFedEffEfficientFederated2025` y `shinFedBalancerDataPace2022`. La [matriz](papers/literature-matrix.csv) tiene ocho registros y mantiene sus niveles técnicos y exploratorios. Zeng et al. queda como antecedente a revisar, sin incorporación en este cierre. |
| Controles candidatos de diseño | Comenzar con participación completa y SGD común. Mantener el cruce IID/non-IID × trabajo igual/desigual. Separar asignación de trabajo y agregación; aislar normalización y escala global en ablaciones. Controlar la inicialización, el solver y el presupuesto de ajuste de hiperparámetros. Registrar selección, respuesta, aceptación y cobertura, y controlar la posible correlación entre capacidad y distribución de datos. |
| Controles candidatos de presupuesto y métrica | Comparar rondas, pasos, ejemplos procesados y tiempo hasta calidad. Separar presupuesto computacional de temporal y registrar tiempo físico, virtual y simulado mediante trazas. Fijar antes el umbral y la cadencia de evaluación, y contabilizar las ejecuciones que agotan el presupuesto sin alcanzar el objetivo. La calibración y la factibilidad en CPU todavía requieren verificación. |
| Alcance del cierre | Mantener abiertas implementación y reproducción, baselines, framework definitivo, protocolo, contribución y validación del tutor. Las valoraciones del día 20 corresponden a entregables. La siguiente jornada se prepara mediante el traspaso de §20.4 de la nota según la p. 10 del plan v2.1. En esa fase el versionado estaba pendiente; actualización de trazabilidad del día 21: cierre publicado en `fc04967`. |

## 07/12/2026 — día 21: búsqueda selectiva e integración de seis referencias

Fuente: [nota de la jornada](notes/semana5/semana_05_dia_01.md), con consultas, fuentes, rúbrica y límites. Fecha planificada 21/12/2026, ejecución adelantada 07/12/2026; no cambia hitos ni acredita horas reales.

| Tipo | Registro y alcance |
|---|---|
| Bibliografía aprobada | Incorporar Zeng, FedaGrac, FedACS, FedLGA, ADEL-FL y TALLOP con claves reales de Better BibTeX. Matriz de 14 registros/15 columnas y BibTeX de 14 entradas; conservar ocho entradas y filas previas. Clasificar las seis como revisión selectiva, con estudio técnico y reproducción pendientes. |
| Candidatos y continuidad | Conservar FedShuffle, PyramidFL, AMBLE y Wang adaptativo (2019) solo en la nota como secundarios. Elegir Zeng y FedaGrac para lectura técnica del día 2; no es selección definitiva de baselines. |
| Orientación científica | Reconocer Zeng como antecedente de asignación temporal con FedNova; no reivindicar esa combinación básica como nueva. Contrastar calibración, aproximación, muestreo y optimización temporal antes de proponer contribución. |
| Herramientas | CUA pudo observar Zotero, pero se detuvo sin modificar la biblioteca por control no fiable. El estudiante completó las seis altas y confirma exportación automática. Mantener importación manual por ahora; no instalar Zotero MCP adicional ni modificar configuraciones. |
| Evidencia bibliográfica | Mantener 2026 de las revisiones exportadas de FedACS/ADEL-FL, aclarando el preprint inicial de 2025; FedLGA 2024 del volumen frente a anticipada 2023. Discrepancia de título FedACS y versiones remotas v4/v2/v1 documentadas; PDF locales y adjunto Zeng pendientes. Cualquier precisión se corrige en Zotero, no manualmente en BibTeX. |
| Tutor y control de cambios | Seguimiento enviado el 07/12 según confirmación del estudiante; respuesta y validación pendientes. Conservar `scope.md` sin aprobar nuevo diseño. Auditoría revisada y aceptada por el usuario; cierre documental, commit selectivo de ocho archivos y push autorizados. No cerrar la tarea del tablero de GitHub. |
| Cierre y valoración | Día 21 completado documentalmente: **APTO CON PENDIENTES DOCUMENTADOS**, con 0 incidencias críticas, 0 importantes y 3 menores en la auditoría aceptada. Rigor científico 9/10, bibliográfico 8,5/10 y documental 9/10. Semana 5, día 1; 21/121 jornadas cerradas (17,36 %); adelanto de 14 días. No acredita horas reales, dominio ni porcentaje real de investigación completada. |
| Mejoras de procedimiento | Añadir anclas a la rúbrica para evaluaciones futuras, conservando pesos y puntuaciones originales. Conservar parámetros e IDs de candidatos evaluados/descartados cuando sea posible, sin inventar resultados históricos no guardados. Revisar la expresión del abstract de FedACS desde Zotero y reexportar; no editar BibTeX manualmente. Confirmar PDF de Zeng y versiones de adjuntos antes de las lecturas técnicas. |

## 08/12/2026 — día 22, cierre documental

Registrar los dos estudios asistidos revisados y promover solo sus fichas en la matriz. Conservar por separado la regla publicada, su reconstrucción y el código inspeccionado. Asignación temporal más FedNova es antecedente publicado. La [nota del día 22](notes/semana5/semana_05_dia_02.md) recoge posibilidades por contrastar; la decisión de método sigue pendiente. Auditoría **APTO CON PENDIENTES DOCUMENTADOS** tras corregir una incidencia importante y tres menores. 22 de 121 jornadas cerradas documentalmente (18,18 %). Fecha real 08/12/2026, planificada 22/12/2026, con 14 días de adelanto. Autoevaluación personal sin realizar.

## 08/12/2026 — día 23, cierre documental

La [nota del día 23](notes/semana5/semana_05_dia_03.md) registra los estudios asistidos y los controles conceptuales. Distinguir reloj físico, virtual y cierre simulado. Auditoría **APTO CON PENDIENTES DOCUMENTADOS** tras corregir cuatro incidencias menores. 23 de 121 jornadas cerradas documentalmente (19,01 %). Día 23 realizado el 08/12/2026, planificado para el 23/12/2026, con 15 días de adelanto. Mantener el protocolo y la contribución pendientes.

## 08/12/2026 — día 24, cierre documental

La [nota del día 24](notes/semana5/semana_05_dia_04.md) conserva A y B como controles, prioriza explorar C, E y F y mantiene D como alternativa. FedCompass queda como antecedente secundario. Auditoría **APTO CON PENDIENTES DOCUMENTADOS** tras resolver tres incidencias menores. 24 de 121 jornadas cerradas documentalmente (19,83 %). Día 24 realizado el 08/12/2026, planificado para el 24/12/2026, con 16 días de adelanto. Contribución y protocolo pendientes.

## 08/12/2026 — cierre documental del día 25 y la semana 5

Registrar SCAFFOLD como revisión dirigida y sustituir las fichas indirectas por FedCS y AdaComm. Retirar FedAsync del escenario principal con su trazabilidad conservada. TALLOP queda en lectura selectiva, FedEff en exploratoria y FedCompass como antecedente externo. Yang y Luzón se mantienen en BibTeX. La [nota del día 25](notes/semana5/semana_05_dia_05.md) conserva el detalle y el balance semanal. Mantener A y B como comparadores, C, E y F como prioridades provisionales y D como alternativa. Cierre **APTO CON PENDIENTES DOCUMENTADOS** tras corregir las tres incidencias menores. Cinco semanas y 25/121 jornadas cerradas (20,66 %). Fecha real 08/12/2026, planificada 25/12/2026, con 17 días de adelanto. Contribución definitiva, originalidad, protocolo y validación del tutor pendientes.
## 08/12/2026 — día 26, cribado de oportunidades

El estudiante aprueba provisionalmente el orden E, F y C como alternativa. A y B quedan como comparadores. D se descarta provisionalmente como contribución principal. El [día 26](notes/semana6/semana_06_dia_01.md), previsto para el 28/12/2026, consolida el cribado y recoge las correcciones de la auditoría independiente. No hay compromiso de implementar ambas oportunidades ni aprobación del tutor. Autoevaluación omitida por decisión del estudiante. Las seis altas se han conciliado con Better BibTeX. Las 24 fichas coinciden con 24 de las 26 claves exportadas. El texto íntegro de *Diagnosing Step-Count Amplification* sigue pendiente.

La reauditoría frente a `ce94c1d` confirma la resolución de un hallazgo alto, dos medios y uno bajo, sin incidencias nuevas. Veredicto **APTO CON PENDIENTES DOCUMENTADOS** y cierre documental de la jornada 26, realizada el 08/12/2026. Cobertura acumulada de 26/121 jornadas (21,49 %). Protocolo experimental, originalidad y validación del tutor pendientes.

## 08/12/2026 — día 27, modelo computacional preliminar

La [nota del día 27](notes/semana6/semana_06_dia_02.md), previsto para el 29/12/2026, formaliza el trabajo de los clientes, la duración de ronda y los relojes de evaluación. Se considera candidata una velocidad constante dentro de cada ronda. Siguen pendientes la calibración, las trazas, la aceptación y el tratamiento de ejecuciones sin cruce. El modelo sirve para E y F por separado, con prioridad provisional de E y protocolo pendiente.

La auditoría focalizada frente a `1013e5a` confirma las fórmulas y los ejemplos con tres aclaraciones menores registradas en la nota. Veredicto **APTO CON PENDIENTES DOCUMENTADOS** y cierre documental de la jornada 27, realizada el 08/12/2026. Cobertura acumulada de 27/121 jornadas (22,31 %). El modelo sigue siendo preliminar y queda pendiente su validación experimental y con el tutor.

## 08/12/2026 — día 28, hipótesis y contrastes candidatos

La [nota del día 28](notes/semana6/semana_06_dia_03.md), previsto para el 30/12/2026, distingue la identidad de pesos de E de su contraste de sesgo vectorial. Para F formula el efecto de asignación a tiempo común y la interacción bilateral por bloque. Recoge variables, amenazas y controles para revisión. La elección de candidata y el protocolo siguen pendientes.

La auditoría focalizada del 08/12/2026 concluye **APTO CON PENDIENTES DOCUMENTADOS** y cierra documentalmente la jornada 28. Se incorporaron dos precisiones menores sobre inferencia en muestras finitas y comparaciones múltiples. La prioridad científica sigue siendo provisional.

## 08/12/2026 — día 29, exploración provisional de E

La [nota del día 29](notes/semana6/semana_06_dia_04.md), previsto para el 31/12/2026, desarrolla E con exponente uno. Documenta cuándo se compensan errores de trabajo y entrega, cómo aparece el sesgo por entrega informativa y qué controla el oráculo. Las propiedades quedan como controles analíticos para revisión. La elección definitiva sigue pendiente.

La auditoría focalizada del 08/12/2026 concluye **APTO CON PENDIENTES DOCUMENTADOS** y cierra documentalmente la jornada 29. Se verificaron las cuatro propiedades y se precisaron la intersección de fronteras y la cancelación vectorial entre clientes. Continúan pendientes la validación con el tutor y el protocolo experimental.

## 09/12/2026 — día 30, propuesta remitida y cierre de semana 6

El estudiante confirma el envío al tutor. E se presenta como principal y F como alternativa. C sigue como reserva interna. La implementación comenzará una vez concretada la línea. La [nota del día 30](notes/semana6/semana_06_dia_05.md) reúne recursos, criterios de éxito y balance semanal. La jornada y la semana quedan cerradas documentalmente con 30/121 jornadas (24,79 %). Se anticipó el envío previsto en la semana 7, cuya jornada sigue abierta. Pendientes la respuesta del tutor y la selección definitiva.

La auditoría final frente a `bedd01f` confirma **APTO CON PENDIENTES DOCUMENTADOS**. Se verificó directamente la identidad de la copia archivada y se documentó su excepción de espacios. Quedan pendientes la originalidad, la decisión con el tutor y la validación experimental.

## 11/12/2026 — jornada 31, inicio de la semana 7 y transición a V3.0

Fecha real **11/12/2026** y fecha nominal **04/01/2027**. La planificación interna V3.0 sustituye a la V2.1 desde esta jornada por indicación del estudiante y conforme al PDF *Planificación diaria TFG V3.0 — anotaciones originales conservadas* (pp. 1–3 y 12). Las jornadas 1–30 permanecen cerradas. La jornada 31 se cerró documentalmente con auditoría APTO. El [cierre y sus pendientes](notes/semana7/semana_07_dia_01.md#cierre-documental) constan en la nota diaria.

### Decisión de trabajo tras la tutoría

El PDF V3.0 documenta la reorientación tras la tutoría del 11/12 y la selección de la opción 1. La documentación local consultada incluye la [propuesta enviada el 09/12](notes/semana6/Propuesta_TFG_y_preguntas_tutoria.md) y el resumen posterior de planificación. Queda pendiente una fuente directa que permita atribuir acuerdos concretos al tutor.

| Opción | Estado a 11/12/2026 |
|---|---|
| **1. Reutilizar algoritmos existentes** | **Seleccionada.** Priorizar la reutilización del código que implementa las reglas originales y documentar las adaptaciones de integración. |
| **2. Implementar algoritmos publicados** | Condicional, si existe un algoritmo publicado adecuado y falta código reutilizable adecuado. |
| **3. Desarrollar un método propio** | Condicional, si no existen propuestas adecuadas y el tutor lo aprueba expresamente. |

- **Selección inicial:** FedAvg como referencia, MEC, ECMTC y Oort adaptado de MetaCS-FL. LNS queda como candidato opcional. **Fashion-MNIST** es el dataset recomendado.
- **Pendiente de confirmación explícita con el tutor:** el uso de FL síncrono y la comparación bajo un presupuesto temporal global $T$. El plazo por ronda es una restricción distinta. La selección definitiva y el protocolo experimental siguen abiertos.
- **Prioridades sustituidas:** E como línea principal, F como alternativa y C como reserva pasan a antecedentes. La lista anterior FedAvg/FedProx/FedNova queda como historial del cribado. FedAvg figura en la nueva selección inicial y los estudios de FedProx y FedNova se conservan como antecedentes. La comparación exploratoria de frameworks queda como antecedente técnico y el piloto aporta evidencia sobre componentes reutilizables.

### Evidencia local del piloto previo

- `smoke.py` y `trace.json` se localizaron juntos bajo `%TEMP%` y se preservó el directorio completo en `results/raw/pilotos/tfg-fl-c4c73fa9fabe4c08aec0b0888715a884/`, que Git ignora. La copia se cotejó por SHA-256 archivo por archivo. `smoke.py`: `69ee00e6c8b174c40d5fcdb9b0542c7f6ff187c760b2775d02a065876698f463`. `trace.json`: `e51750248c1f2a08fef45a72368f21c8e3fba9d50e3fb2df7916e0fe6e77dfec`.
- El código usa cuatro clientes y subconjuntos de 512 ejemplos de entrenamiento y 200 de prueba. Emplea agregación ponderada común a las cuatro políticas y un horizonte de 5 s **virtuales** en el piloto. La traza contiene las ocho combinaciones de método y partición (IID y non-IID), con asignaciones de trabajo, tiempo virtual acumulado, exactitud y pérdida por ronda. Es evidencia preliminar de viabilidad en esa configuración. La reproducibilidad y la comparación científica quedan por verificar.
- La referencia Git del clon local de MetaCS-FL apunta al commit `ecab759c95549dac7ca767ee1bde3c3c223b7ebb`, citado en el PDF V3.0 (pp. 31 y 38) junto con la configuración y los comandos reportados. Quedan pendientes la validación del entorno distribuido en Windows y la reproducción del piloto.

## 15/12/2026 — V3.1, vigente desde la jornada 32

**Respuesta del tutor comunicada por Ángel.** El tutor avala orientar el TFG hacia un estudio experimental, anuncia que preparará posibles escenarios y autoriza seguir estudiando los algoritmos y comenzar su descripción en la memoria LaTeX. El índice deberá reestructurarse posteriormente. El aval corresponde a la orientación experimental. La selección definitiva de métodos, los escenarios, el FL exclusivamente síncrono, el horizonte global $T$ y el índice definitivo siguen pendientes de confirmación.

**Plan de trabajo V3.1.** Se mantiene la reutilización y el mínimo de cuatro métodos con viabilidad inicial en el piloto de J31. Se aspira a seis incorporando FedNova y FedBalancer si superan los criterios de fidelidad al método original, licencia, pruebas y coste. LNS queda como reserva. Los resultados del piloto y sus pendientes técnicos se conservan.

| Candidato | Estudio | Intento de integración | Límite inicial |
|---|---|---|---|
| FedNova | [J34: contraste estático y ejercicios; admisión condicionada](notes/semana7/semana_07_dia_04.md) | J54 | 3 horas |
| FedBalancer | [J35: estudio y contraste estático; admisión condicionada](notes/semana7/semana_07_dia_05.md) | J59 | 3 horas |

Desde J32, Ángel comenzará a redactar personalmente las descripciones en LaTeX. Para cada método trabajará el artículo original, la formulación matemática, un ejemplo manual, la correspondencia artículo-código y las limitaciones. Codex apoyará el estudio, la verificación y la revisión. Esta decisión no cierra J32 ni altera los 31 cierres, las 121 jornadas, las 363 horas nominales o la fecha límite del 10/05/2027.
