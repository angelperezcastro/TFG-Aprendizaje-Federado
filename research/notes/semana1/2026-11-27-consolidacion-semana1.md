# Día 5 — Consolidación bibliográfica de la semana 1

**Fecha planificada:** 27/11/2026
**Etapa:** fundamentos del TFG
**Estado:** índice y auditoría elaborados tras revisar los apuntes versionados y las dos referencias principales. No se han realizado experimentos ni se ha validado una propuesta nueva con el tutor.

## 1. Propósito y localización de los apuntes

Este documento **no sustituye** las respuestas originales ni las correcciones incluidas en los apuntes diarios. Sirve como índice para encontrar los conceptos, asociarlos con fuentes y distinguir conocimientos establecidos de hipótesis de investigación.

| Día | Documento existente en el repositorio | Contenido principal |
|---|---|---|
| 1 — 23/11 | `AGENTS.md`, `MEMORIA_PROYECTO_TFG.md`, `research/scope.md`, `research/decisions.md`, `research/questions.md` | Arranque, reglas de investigación y alcance inicial |
| 2 — 24/11 | [`2026-11-24-fundamentos.md`](2026-11-24-fundamentos.md) | Definición de FL, arquitectura síncrona, cliente/servidor, glosario, *stragglers* |
| 3 — 25/11 | [`2026-11-25-heterogeneidad.md`](2026-11-25-heterogeneidad.md) | Motivación, heterogeneidad estadística/computacional/de comunicaciones, trabajo local desigual, delimitación provisional |
| 4 — 26/11 | [`2026-11-26-fedavg.md`](2026-11-26-fedavg.md) | Algoritmo FedAvg, media ponderada, ejemplo de tres clientes, cinco preguntas al tutor |
| 5 — 27/11 | Este documento | Mapa de fuentes, conceptos consolidados, correcciones y cuestiones pendientes |

## 2. Referencias principales y páginas concretas

### [Y19] Yang et al. (2019)

Yang, Q., Liu, Y., Cheng, Y., Kang, Y., Chen, T. y Yu, H. (2019). *Federated Learning*. Morgan & Claypool Publishers. Editorial unificada el 30/11/2026 según la entrada `2019YangFederated` de `references/references.bib` y los metadatos contrastados documentados en semana 2.

- Capítulo 1, §§1.1–1.2, **pp. 1–5**: motivación y fundamentos generales.
- Capítulo 4, §4.2, **pp. 51–54**: arquitectura de aprendizaje federado horizontal y participación de clientes.
- Capítulo 4, §4.3, **pp. 55–60**: entrenamiento y agregación; especial atención al **algoritmo 4.1, p. 59**, y a la **ecuación (4.6), p. 60**.

La edición PDF del proyecto contiene páginas preliminares: la p. 59 impresa corresponde a la **página 79 del archivo PDF** y la p. 60 impresa a la **página 80 del PDF**. Utilizar la numeración **impresa** en las citas de la memoria.

### [L24] Luzón et al. (2024)

Luzón, M. V., Rodríguez-Barroso, N., Argente-Garrido, A., Jiménez-López, D., Moyano, J. M., Del Ser, J., Ding, W. y Herrera, F. (2024). «A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends». *IEEE/CAA Journal of Automatica Sinica*, 11(4), 824–850. DOI: **10.1109/JAS.2024.124215**.

- **§II, pp. 825–826:** fundamentos, motivación y desafíos del aprendizaje federado.
- **§III-A, pp. 826–827:** flujo federado, datos locales, comunicación, agregación y actualización.
- **§III-B, pp. 827–828:** arquitecturas cliente-servidor y *peer-to-peer*.
- **§III-C, p. 828:** categorías HFL, VFL y FTL.
- **§III-D, pp. 828–829:** privacidad, amenazas y técnicas adicionales de protección.
- **§IV, pp. 829–831:** conjuntos de datos y herramientas de aprendizaje federado.
- **§V, pp. 831–832:** diseño de escenarios federados simulados, particiones IID/non-IID y agregación ponderada por muestras.

La p. 827 impresa corresponde a la **página 4 del PDF**, y la p. 832 impresa a la **página 9 del PDF**.

**Precisión bibliográfica:** estas referencias sustentan los temas enumerados, pero no prueban por sí solas una novedad científica, la superioridad de un método o la fidelidad temporal de una simulación concreta. Las referencias fueron comprobadas para esta consolidación; no se supone que todas las páginas estén ya estudiadas en profundidad por el alumno.

## 3. Índice temático: dónde encontrar cada concepto

| Concepto | Apuntes | Fuente y ubicación | Estado |
|---|---|---|---|
| Motivación de FL y diferencia frente a ML centralizado | Día 2, preguntas 1–2; día 3, §1 | [Y19] cap. 1, pp. 1–5; [L24] §II, pp. 825–826 | Fundamento estudiado |
| Papel del servidor y clientes, ronda síncrona | Día 2, preguntas 3–4; día 3, §1 | [Y19] §4.2, pp. 51–54; [L24] §III-A, pp. 826–827 | Fundamento estudiado |
| Arquitecturas cliente-servidor y *peer-to-peer* | Día 3, §1; día 5, paso 1 | [L24] §III-B, pp. 827–828 | Fundamento estudiado |
| HFL frente a VFL y FTL | Día 5, paso 1 | [L24] §III-C, p. 828 | Fundamento estudiado |
| Datos IID/non-IID y *quantity skew* | Día 3, §2B y §2E; día 5, paso 1 | [L24] §III-A, p. 827; §V, p. 832 | Distinciones estudiadas |
| Heterogeneidad de cómputo, comunicación y trabajo local desigual | Día 2, glosario; día 3, §2A–F | [Y19] §4.2, pp. 51–54; [L24] §III-A, pp. 826–827; fundamentos ampliados en notas propias | Distinciones estudiadas; efecto experimental pendiente |
| *Stragglers* en aprendizaje síncrono | Día 2, ejercicio sobre espera; día 3, §1 y §2 | [L24] §III-A, p. 827; discusión de aplicación al escenario en notas | Mecanismo estudiado |
| Limitaciones de privacidad; DP, SMC y HE | Día 2, ventajas y limitaciones; día 5, paso 1 | [L24] §III-D, pp. 828–829 | Panorama introductorio |
| FedAvg y coeficientes de agregación | Día 4, §1 | [Y19] §4.3.2, pp. 58–60; [L24] §V, p. 832 | Fórmula comprendida |
| Agregación manual con tres clientes | Día 4, §2 | Derivado didáctico de [Y19] ecuación (4.6), p. 60 | Ejercicio resuelto; NO es un experimento |
| Particiones y experimentación simulada | Día 5, paso 1 | [L24] §V, pp. 831–832 | Fundamento estudiado |
| Tiempo real de ejecución frente a tiempo virtual | Día 3, §3.4; día 5, paso 1 | Distinción metodológica del proyecto; **no atribuir una fórmula temporal específica a [L24] sin referencia adicional** | Pendiente de formalización y validación |

## 4. Síntesis científica de lo aprendido

1. **Arquitectura provisional:** aprendizaje federado horizontal y síncrono en configuración cliente-servidor. La selección de esta arquitectura forma parte del alcance provisional de trabajo, no de una propuesta aprobada.
2. **Distinguir cuatro fuentes de variación:** (a) rendimiento de hardware; (b) número de pasos/épocas locales; (c) distribuciones de datos, incluidas diferencias de volumen; (d) comunicación y disponibilidad. Cambiar varias a la vez dificulta atribuir los efectos a una causa.
3. **FedAvg ponderado por muestras:** si el conjunto de clientes agregado es `S_t`, el coeficiente de un cliente es `n_k / sum_{j en S_t} n_j`. No aumenta automáticamente al realizar más pasos locales. La evolución de los parámetros locales sí depende del entrenamiento realizado.
4. **Ejemplo resuelto del día 4:** clientes A/B/C con 100/300/600 muestras y modelos locales (2,5), (6,3), (8,7) producen el modelo global **(6,8; 5,6)**. Los números se eligieron para practicar, no provienen de datos reales.
5. **Privacidad:** conservar los datos originales en cada cliente no equivale a ofrecer una garantía absoluta de privacidad; parámetros y actualizaciones también pueden filtrar información.
6. **Simulación:** ejecutar clientes lógicos sobre una sola CPU es adecuado para ciertos experimentos algorítmicos, pero el tiempo físico de esa ejecución no reproduce automáticamente el tiempo de dispositivos distribuidos. Cualquier modelo de tiempo virtual requerirá supuestos y validación explícitos.

## 5. Qué está establecido, qué es provisional y qué falta

| Clasificación | Afirmación |
|---|---|
| **Fundamento** | FedAvg puede combinar parámetros locales por media ponderada según número de muestras. |
| **Fundamento** | El número de pasos locales y el peso de agregación por muestras son magnitudes distintas. |
| **Fundamento** | Los datos non-IID no son un requisito de HFL, ni HFL implica IID. |
| **Alcance provisional** | Estudiar pasos locales desiguales en aprendizaje federado síncrono. |
| **Candidato, NO seleccionado** | Comparar FedAvg, FedProx y FedNova. |
| **Candidato, NO seleccionado** | Trabajar con datos IID primero y añadir non-IID después. |
| **Candidato, NO seleccionado** | Usar un simulador en CPU y un tiempo virtual separado del tiempo físico. |
| **Sin decidir** | Contribución final: caracterización experimental frente a modificación algorítmica. |
| **No realizado** | Implementación, pruebas reproducibles, comparaciones y resultados científicos. |
| **Validación pendiente** | Aprobación por el tutor del alcance, métodos, protocolo y contribución. |

## 6. Cuestiones abiertas prioritarias

- ¿En qué escenarios concretos los diferentes números de pasos locales afectan a la convergencia de FedAvg, incluso cuando las muestras tienen distribución IID?
- ¿Qué problema aborda FedNova exactamente, bajo qué hipótesis y con qué limitaciones? **Leer el artículo original antes de concluir nada.**
- ¿Cómo definir pasos locales comparables cuando cambian el tamaño del dataset y el tamaño de minibatch?
- ¿Qué variables deben controlarse para distinguir heterogeneidad computacional, carga de entrenamiento y heterogeneidad estadística?
- ¿Qué representa el tiempo virtual y cómo se valida o analiza su sensibilidad?
- ¿Qué mínima contribución científica será adecuada y defendible ante José María?

Las **cinco preguntas para el tutor**, listas para el recordatorio del lunes 30/11, están documentadas íntegramente en el [día 4, §3](2026-11-26-fedavg.md).

## 7. Auditoría de calidad documental y acciones posteriores

### Hallazgos en los archivos existentes

- `2026-11-24-fundamentos.md`: contiene preguntas, respuestas iniciales y correcciones, pero **no dispone de una sección final de referencias ni páginas**. Deben mantenerse las respuestas originales para preservar la trazabilidad del aprendizaje.
- En ese mismo archivo, el diagrama comienza directamente por `flowchart TD`: debe introducirse un bloque cercado ` ```mermaid ` (sin espacios entre los tres acentos graves y `mermaid`) y terminarse con tres acentos graves para visualizarse correctamente en GitHub.
- `2026-11-25-heterogeneidad.md`: distingue razonablemente diferentes fuentes de heterogeneidad y registra dudas; no atribuir resultados experimentales que todavía no existen.
- `2026-11-26-fedavg.md`: los coeficientes y los resultados del ejemplo son correctos. Git señaló seis líneas con dos espacios finales; se pueden limpiar al editar el archivo en una revisión futura, sin alterar el contenido matemático.
- Los documentos `research/scope.md`, `research/decisions.md` y `research/questions.md` **ya existen**: durante el paso 3 se deben actualizar de forma conservadora, no recrear ni sobrescribir sin revisar.

### Acciones previstas para el paso 3

**Seguimiento del 30/11/2026:** los hallazgos anteriores conservan el estado de la auditoría original. En este saneamiento se ha cercado el diagrama con un bloque Mermaid y añadido referencias de apoyo con procedencia explícita al apunte inicial; también se ha unificado la editorial de Yang. Los cuatro apuntes trasladados a `research/notes/semana1/` conservaban el texto de HEAD antes de esas correcciones, normalizando saltos de línea. El traslado y las correcciones se incluyen en el cierre selectivo posterior del saneamiento y el día 11.

1. Registrar en `scope.md` que el alcance sigue siendo **provisional y sin validación del tutor**.
2. Añadir a `decisions.md` únicamente decisiones de **organización documental o aprendizaje verificadas**; conservar FedAvg/FedProx/FedNova como candidatos.
3. Pasar a `questions.md` las incertidumbres metodológicas que aún no aparecen, enlazándolas con el correo al tutor.
4. Revisar cambios, comprobar errores y hacer un solo commit de cierre semanal después de completar el paso 3.

**Nota de integridad:** el resumen de esta semana no constituye un estado del arte. Aún hace falta leer y comparar trabajos científicos específicos sobre agregación con pasos locales desiguales antes de formular una hipótesis y una contribución nuevas.
