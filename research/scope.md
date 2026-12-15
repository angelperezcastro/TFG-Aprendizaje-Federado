# Alcance científico

## Alcance vigente desde la jornada 32 · V3.1 (15/12/2026)

El TFG se orienta a un **estudio experimental** sobre heterogeneidad computacional y trabajo local desigual. Se mantiene la opción 1 de reutilizar algoritmos existentes y la recomendación de **Fashion-MNIST**, con particiones **IID y non-IID** para distinguir la heterogeneidad estadística de la computacional.

- **Métodos principales con viabilidad inicial comprobada en el piloto:** FedAvg, MEC, ECMTC y Oort adaptado de MetaCS-FL. Constituyen el mínimo previsto de cuatro métodos. La reproducción y la validación científica siguen pendientes.
- **Candidatos adicionales prioritarios:** FedNova y FedBalancer. El objetivo es llegar a seis métodos si ambos satisfacen los criterios de admisión. LNS queda como reserva, sin obligación de incorporar un séptimo método.

Quedan por confirmar los escenarios experimentales que preparará el tutor, el uso exclusivo de FL síncrono, el presupuesto temporal global $T$, la selección definitiva de métodos y el índice definitivo de la memoria. El horizonte global limita la duración acumulada y el plazo por ronda limita una ronda individual. El tiempo virtual se modela para la federación, el tiempo físico se mide en el equipo y el tiempo de CPU cuantifica el cómputo consumido por el proceso. Véanse las [decisiones](decisions.md) y [preguntas pendientes](questions.md).

## Alcance histórico de la jornada 31 · V3.0

El TFG estudia políticas de aprendizaje federado bajo heterogeneidad computacional y trabajo local desigual. La opción 1 prioriza reutilizar algoritmos existentes. La selección inicial es **FedAvg, MEC, ECMTC y Oort adaptado de MetaCS-FL**. **LNS** queda como candidato opcional. Se recomienda **Fashion-MNIST**, con particiones **IID y non-IID** para separar la heterogeneidad estadística de la computacional.

El FL síncrono y la comparación bajo un presupuesto temporal global $T$ siguen pendientes de confirmación explícita del tutor. El horizonte global limita el tiempo acumulado de una ejecución. Un plazo por ronda limita una ronda individual cuando el método lo impone. El tiempo virtual se calcula a partir de un modelo de la federación. El tiempo físico mide la duración de pared en el equipo y el tiempo de CPU mide el cómputo consumido por el proceso.

La [decisión de la jornada 31](decisions.md#11122026--jornada-31-inicio-de-la-semana-7-y-transición-a-v30) sustituye las prioridades anteriores. Los planteamientos E, F y C y los estudios de FedProx y FedNova se conservan como antecedentes.

## Delimitación inicial · 23/11/2026

Estudiar aprendizaje federado síncrono con heterogeneidad computacional, en particular agregación cuando los clientes realizan distinto número de actualizaciones locales. Objetivo: evaluar compromiso entre calidad predictiva, convergencia, tiempo virtual y trabajo computacional. FedAvg, FedProx y FedNova son referencias candidatas, no implementaciones obligatorias. No existe propuesta original aprobada.

Fuera del alcance inicial: despliegue federado industrial, privacidad diferencial, blockchain, grandes clústeres GPU o comparación genérica de heterogeneidad estadística desligada del número de pasos locales.

La hipótesis, método, datasets y simulador definitivo se decidirán tras revisar literatura y consultar al tutor.

## Actualización de seguimiento — Día 5 (27/11/2026)

**Estado:** delimitación de trabajo provisional. No supone aprobación del tutor ni demuestra novedad científica. Conservar el planteamiento inicial anterior hasta que la revisión bibliográfica y la tutoría justifiquen una formulación definitiva.

### Pregunta de investigación provisional

¿Cómo influye la realización de cantidades desiguales de pasos de optimización local por los clientes en la agregación y la convergencia de un sistema de aprendizaje federado síncrono, y qué compromisos surgen entre calidad predictiva, trabajo computacional y eficiencia temporal?

Esta pregunta es una **orientación de estudio**, no una hipótesis validada ni una contribución original comprometida.

### Diseño considerado, todavía no seleccionado

- **Arquitectura candidata:** federación horizontal (HFL), síncrona, cliente-servidor.
- **Variable de interés principal:** número de pasos locales por cliente dentro de una ronda; separar pasos de optimización, épocas completas y tamaño de minibatch.
- **Variables que deben controlarse o estudiar expresamente:** distribución estadística de datos (IID/non-IID), volumen local de muestras, capacidad computacional, comunicaciones, selección de participantes, optimizador y semillas.
- **Métodos de referencia candidatos:** FedAvg, FedProx y FedNova. No se asume que los tres resulten adecuados, estén implementados ni tengan que incluirse finalmente.
- **Implementación y recursos:** posible simulación en CPU, condicionada a benchmarks y factibilidad. Framework, datasets, arquitectura de red y modelos no están cerrados.
- **Evaluación candidata:** pérdida, métricas predictivas, estabilidad/convergencia, rondas hasta un umbral, número de pasos y trabajo computacional total; costes temporales solo si se definen de manera reproducible.

### Distinciones metodológicas obligatorias

1. **Heterogeneidad de capacidad** (dispositivos más o menos rápidos) no equivale a **trabajo local desigual** (distinto número de pasos configurados). Pueden coexistir, pero deben identificarse por separado.
2. HFL describe la organización de los datos por muestras/características, mientras que IID/non-IID caracteriza las distribuciones estadísticas de los clientes.
3. En FedAvg ponderado por muestras, los coeficientes de agregación dependen del número de muestras participantes, no directamente del número de pasos locales. Sin embargo, los parámetros locales recibidos pueden variar con el entrenamiento efectuado.
4. **Tiempo de ejecución medido en una CPU** no es automáticamente **tiempo virtual de una federación heterogénea**. Cualquier modelo temporal requerirá supuestos, calibración o análisis de sensibilidad.
5. Las actualizaciones intercambiadas pueden filtrar información: FL por sí mismo no garantiza privacidad absoluta, aunque mecanismos avanzados de privacidad no formen parte del alcance inicial.

### Límites y pendientes

- No existe todavía implementación experimental ni comparación de métodos, y no se dispone de resultados científicos.
- No hay selección definitiva de algoritmo, framework, dataset, protocolo ni métrica temporal.
- No se atribuye a este TFG una idea novedosa antes de estudiar los artículos originales relevantes, incluido FedNova.
- Está pendiente consultar a José María Moyano Murillo el alcance, los métodos candidatos y si se requiere una modificación algorítmica o cabe una contribución empírica rigurosa.

**Documentos relacionados:** `research/notes/semana1/2026-11-25-heterogeneidad.md`, `research/notes/semana1/2026-11-26-fedavg.md`, `research/notes/semana1/2026-11-27-consolidacion-semana1.md`, `research/questions.md`.

**Fuentes de fundamento:** Yang et al. (2019), *Federated Learning*, cap. 4, §4.3.2, pp. 58–60; Luzón et al. (2024), §§III y V, pp. 826–829 y 831–832. Estas fuentes justifican conceptos generales, no una contribución novedosa ni un método definitivo.

## Seguimiento tras la semana 2 — 30/11/2026

Se actualiza el conocimiento documentado, **sin modificar el alcance científico ni aprobar el diseño**. Los apuntes no certifican por sí solos aprendizaje personal o lecturas completadas. El ajuste de calendario se registra en `research/decisions.md`.

- **Objetivo y agregación:** se ha documentado el objetivo global ponderado por muestras y su diferencia respecto a la regla de agregación. Los pesos globales y los normalizados entre participantes coinciden con participación completa; con participación parcial, la normalización no garantiza por sí sola insesgadez.
- **Trabajo local:** las notas formalizan SGD sin momentum y distinguen pasos, épocas y ejemplos procesados, incluido el tratamiento del último minibatch. Esos supuestos didácticos no constituyen una elección definitiva de optimizador.
- **Optimización:** los ejemplos distinguen deriva local e inconsistencia del objetivo. La reponderación proporcional al número de pasos es una aproximación bajo condiciones explícitas, no una identidad general ni una prueba de superioridad de un método.
- **Tiempo:** se distinguen tiempo de pared, CPU y tiempo virtual. Los modelos de duración, espera y ocupación temporal son idealizados; una ronda más corta no garantiza menor tiempo hasta una calidad común.
- **Diseño considerado:** la matriz IID aproximado/non-IID × trabajo igual/desigual y la participación completa inicial son propuestas de control pendientes. SCAFFOLD se incorpora como literatura sobre deriva local, sin seleccionarlo como baseline ni sustituir los candidatos anteriores.

**Evidencia:** `research/notes/semana2/semana_02_dia_05.md`, §§3–8 y 10, remite a los desarrollos y fuentes de los días 1–4. FedAvg tiene consulta parcial documentada; FedNova y SCAFFOLD, lectura introductoria, con estudio detallado pendiente. Continúan pendientes la consulta al tutor, la contribución, el protocolo, la factibilidad CPU y la validación del modelo temporal. No hay implementación ni resultados experimentales.

## Síntesis preliminar al día 15 — 02/12/2026

El alcance científico general anterior se conserva. El [apunte de semana 3, día 5](notes/semana3/semana_03_dia_05.md) formaliza el escenario y audita fundamentos; sus ejemplos no son experimentos y su existencia no acredita dominio personal ni aprobación del tutor.

**Pregunta preliminar complementaria:** ¿Cómo afectan las diferencias de capacidad computacional y de trabajo local al proceso de agregación en sistemas de aprendizaje federado síncrono, y qué estrategias permiten mejorar el compromiso entre convergencia, rendimiento predictivo y eficiencia temporal?

**Título propuesto, no oficial ni aprobado:** *Estudio de estrategias de agregación en aprendizaje federado síncrono bajo heterogeneidad computacional y trabajo local desigual*. No sustituye un título registrado.

| Categoría | Estado al terminar la documentación de fundamentos |
|---|---|
| Elementos consolidados del tema | FL síncrono bajo heterogeneidad computacional y trabajo local desigual; calidad, convergencia y eficiencia temporal. Se conserva HFL cliente-servidor como escenario de trabajo preliminar. |
| Recomendaciones y propuestas | Simulación controlada con velocidades efectivas; participación completa sin abandonos como simplificación; comenzar con IID y tamaños iguales; comparar pasos fijos y presupuesto temporal, incluyendo controles de trabajo total; posterior robustez non-IID. |
| Modelo matemático y temporal | Objetivo ponderado por muestras, SGD y agregación como fundamentos; coeficientes efectivos solo bajo aproximación; máximo temporal con supuestos y distinción entre agregados y quienes determinan la espera. Modelo sin calibración ni implementación. |
| Hipótesis y evaluación candidatas | H1 como consecuencia del modelo temporal; H2–H4 como caracterización o exploración pendientes. Tiempo hasta calidad, calidad bajo presupuesto y Pareto son perspectivas candidatas, no protocolo definitivo. |
| Decisiones pendientes | Dataset, modelo, número de clientes, partición, distribución de velocidades, framework, baselines, hiperparámetros, umbrales, presupuestos, evaluación, contribución y novedad. |

La privacidad avanzada sigue fuera del alcance experimental inicial; esto no confiere garantías de privacidad al sistema. La revisión directa detallada de FedAvg, FedProx y FedNova y la consulta al tutor siguen pendientes. Seguimiento previsto: **07/12/2026**, sin respuesta ni validación registrada. No se aprueba hipótesis, método o contribución mediante esta actualización.

## Priorización provisional del día 26 — 08/12/2026

Dentro del alcance síncrono considerado en la jornada 26 se priorizó **E**, sensibilidad conjunta a errores de trabajo efectivo y entrega, y después **F**, interacción de la agregación con una política de trabajo por capacidad y plazo. **C** queda como alternativa metodológica. Son oportunidades candidatas, con protocolo, originalidad y validación del tutor pendientes. La priorización admite desarrollar una sola. Véase la [nota del día 26](notes/semana6/semana_06_dia_01.md).
