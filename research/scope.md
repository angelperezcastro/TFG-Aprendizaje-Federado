# Alcance científico (23/11/2026)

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

**Documentos relacionados:** `research/notes/2026-11-25-heterogeneidad.md`, `research/notes/2026-11-26-fedavg.md`, `research/notes/2026-11-27-consolidacion-semana1.md`, `research/questions.md`.

**Fuentes de fundamento:** Yang et al. (2019), *Federated Learning*, cap. 4, §4.3.2, pp. 58–60; Luzón et al. (2024), §§III y V, pp. 826–829 y 831–832. Estas fuentes justifican conceptos generales, no una contribución novedosa ni un método definitivo.
