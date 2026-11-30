# Día 3 — Arquitectura y heterogeneidad federada
Fecha: 25/11/2026

## 1. Motivación y arquitectura
### Pregunta 1
*¿Por qué puede resultar preferible utilizar aprendizaje federado en lugar de aprendizaje centralizado?*

**Respuesta:** El aprendizaje federado puede resultar preferible al aprendizaje centralizado cuando los datos se encuentran distribuidos entre diferentes dispositivos u organizaciones y no es conveniente reunirlos en un mismo servidor.

Sus principales motivaciones son reducir la necesidad de transferir datos originales, facilitar la colaboración entre entidades con restricciones de privacidad o acceso a sus datos y aprovechar recursos computacionales distribuidos.

Dependiendo de la arquitectura, puede utilizar un servidor central o funcionar mediante comunicación entre participantes.

### Pregunta 2
*¿Qué problemas técnicos aparecen cuando diferentes dispositivos participan en un entrenamiento federado?*

**Respuesta:** En el aprendizaje federado pueden aparecer dificultades técnicas derivadas de la heterogeneidad entre los clientes. Estas incluyen diferencias de capacidad computacional, distribuciones estadísticas de datos, cantidades de muestras, velocidad de comunicación y disponibilidad.

Estas diferencias pueden provocar retrasos en las rondas, aumentar los costes de comunicación, dificultar la coordinación y perjudicar la estabilidad o convergencia del entrenamiento.

### Pregunta 3
*¿Qué diferencias existen entre el entrenamiento local de un cliente y la coordinación realizada por el servidor?*

**Respuesta:** El entrenamiento local consiste en que cada cliente utiliza sus propios datos para modificar los parámetros de un modelo.

La coordinación del servidor consiste en organizar el proceso federado, distribuir el modelo global a los clientes participantes, recibir las actualizaciones locales y combinarlas mediante un algoritmo de agregación.

A continuación, el resultado puede distribuirse nuevamente a los clientes para continuar el proceso de aprendizaje.

### Pregunta 4
*¿Por qué los clientes lentos pueden perjudicar la eficiencia de una federación síncrona?*

**Respuesta:** En el aprendizaje federado síncrono, el servidor necesita recibir las actualizaciones requeridas de los clientes participantes antes de completar la agregación y avanzar a la siguiente ronda.

Si algunos clientes tardan considerablemente más que otros, pueden retrasar el proceso, generando tiempos de espera y reduciendo la eficiencia temporal del entrenamiento federado.

Estos clientes lentos se denominan *stragglers*. El tiempo total de la ronda también depende de los costes de comunicación y agregación.

## 2. Tipos de heterogeneidad
### A. Tres dispositivos, diferentes velocidades
Tres clientes tienen 1.000 muestras cada uno, con distribuciones IID. Los tres realizan 3 épocas, pero necesitan 15, 40 y 90 segundos para entrenar, debido a sus diferentes procesadores.

- **Preguntas:** ¿Qué heterogeneidad aparece? ¿Qué consecuencias tiene para una ronda síncrona que espera a los tres clientes?

- **Respuesta:** Existe heterogeneidad computacional porque los clientes tienen diferentes capacidades de procesamiento. En una federación síncrona que espera a los tres, la finalización de la fase de entrenamiento queda condicionada por el cliente más lento (*straggler*), aumentando el tiempo de espera y reduciendo la eficiencia temporal.

### B. Datos muy diferentes
Tres hospitales entrenan el mismo modelo para clasificar imágenes médicas. Tienen hardware y conexiones equivalentes, pero uno dispone mayoritariamente de imágenes de pacientes sanos, otro de pacientes enfermos y el tercero de una mezcla equilibrada.

- **Preguntas:** ¿Qué heterogeneidad aparece? ¿Por qué podría complicar la convergencia o la calidad del modelo global?

- **Respuesta:** Existe heterogeneidad estadística porque las distribuciones de datos de los clientes son diferentes (non-IID). Esto puede provocar que los modelos locales aprendan patrones diferentes y generen actualizaciones que apunten en distintas direcciones, dificultando la convergencia o perjudicando la calidad del modelo global.

### C. Conexión lenta
Tres dispositivos tienen procesadores iguales, datos IID y realizan el mismo número de épocas. Terminan el entrenamiento local simultáneamente, pero uno tarda 60 segundos adicionales en enviar su actualización porque su conexión de subida es muy lenta.

- **Preguntas:** ¿Qué heterogeneidad aparece? ¿Puede comportarse como un *straggler* sin tener un procesador lento?

- **Respuesta:** Existe heterogeneidad de comunicación porque los clientes tienen diferentes condiciones de conectividad. Aunque todos terminen su entrenamiento local simultáneamente, uno puede retrasar la agregación debido a una transmisión más lenta. Por tanto, puede actuar como *straggler* sin presentar menor capacidad computacional.

### D. Diferente cantidad de entrenamiento local
Tres clientes tienen exactamente el mismo hardware, datos IID del mismo tamaño y conexiones equivalentes. Sin embargo, se configura su entrenamiento así:

- Cliente 1: 1 época.

- Cliente 2: 4 épocas.

- Cliente 3: 8 épocas.

- **Preguntas:** ¿Existe heterogeneidad computacional del hardware? ¿Qué diferencias podrían surgir en el tiempo de ejecución y en las actualizaciones enviadas al servidor?

- **Respuesta:** No existe heterogeneidad computacional del hardware porque los dispositivos tienen capacidades equivalentes. Sin embargo, existe trabajo local desigual debido a los diferentes números de épocas configurados.

Esto puede producir diferencias en los tiempos de entrenamiento y en las actualizaciones de los modelos locales, afectando a la agregación y potencialmente a la convergencia del modelo global.

### E. Diferente volumen de datos
Tres clientes disponen de hardware equivalente y siguen el mismo entrenamiento, de 5 épocas. Sus datos proceden de la misma distribución, pero tienen cantidades diferentes:

- Cliente 1: 100 muestras.

- Cliente 2: 1.000 muestras.

- Cliente 3: 10.000 muestras.

- **Preguntas:** ¿Qué tipo de heterogeneidad observas? ¿Podrían aparecer diferencias en el tiempo de entrenamiento pese a tener idéntico hardware?

- **Respuesta:** Existe heterogeneidad en la cantidad de datos locales (*quantity skew*), aunque las muestras procedan de la misma distribución estadística.

Si todos realizan el mismo número de épocas y utilizan el mismo tamaño de minibatch, los clientes con más muestras generalmente necesitarán más pasos de entrenamiento, lo que puede aumentar su tiempo de ejecución y generar esperas en una federación síncrona.

### F. Escenario combinado
Cinco clientes participan en un entrenamiento síncrono. Dos tienen procesadores lentos, uno tiene una conexión inestable y todos poseen distribuciones de datos no-IID. Además, la configuración establece diferentes números de pasos locales para los clientes.

- **Preguntas:** Identifica todas las fuentes de heterogeneidad presentes. ¿Por qué sería difícil determinar cuál de ellas es responsable de un empeoramiento en la convergencia o de un aumento del tiempo total de entrenamiento?

- **Respuesta:** Existe heterogeneidad computacional, estadística y de comunicación, además de diferentes cantidades de entrenamiento local.

Las diferencias computacionales y de comunicación pueden afectar a la duración de las rondas, mientras que las distribuciones de datos y el trabajo local desigual pueden influir en las actualizaciones y la convergencia.

Como varios factores cambian simultáneamente, resulta difícil atribuir un empeoramiento a una causa concreta sin realizar experimentos controlados que permitan aislar sus efectos.

## 3. Delimitación conceptual del TFG
### 3.1. Contexto
El aprendizaje federado permite entrenar modelos de aprendizaje automático de manera colaborativa sin necesidad de centralizar los datos originales de los participantes. En una arquitectura síncrona cliente-servidor, los clientes realizan entrenamientos locales y comunican sus actualizaciones a un servidor, que las agrega para obtener un nuevo modelo global. Sin embargo, los clientes pueden disponer de capacidades computacionales diferentes, provocando tiempos de entrenamiento desiguales y retrasos asociados a los dispositivos más lentos, conocidos como *stragglers* (Yang et al., 2019; Luzón et al., 2024).

### 3.2. Problema específico
Una posible forma de abordar estas diferencias consiste en permitir que los clientes realicen cantidades desiguales de entrenamiento local. Por ejemplo, un dispositivo con menor capacidad podría ejecutar menos pasos que otro más potente. No obstante, es importante distinguir la heterogeneidad computacional, relacionada con las capacidades de los dispositivos, de la desigualdad en el trabajo local, que depende del número de actualizaciones ejecutadas. Ambas pueden estar relacionadas, pero no son equivalentes. Esta estrategia plantea nuevas cuestiones sobre cómo combinar las contribuciones de los clientes.

### 3.3. Agregación y convergencia
Cuando los participantes realizan diferentes números de pasos locales, sus modelos pueden experimentar cambios de distinta magnitud y dirección respecto al modelo global recibido. La aplicación de una determinada regla de agregación puede influir en cómo se combinan esas diferencias y, por tanto, en la trayectoria de optimización y el comportamiento del modelo global. Estos efectos pueden interactuar con la heterogeneidad estadística cuando los clientes poseen distribuciones de datos distintas. Por ello, resulta necesario estudiar bajo qué condiciones las diferencias de trabajo local afectan a la convergencia y al rendimiento predictivo, sin asumir que sus consecuencias sean necesariamente negativas.

### 3.4. Objetivo científico
El objetivo de este trabajo es analizar cómo diferentes estrategias de agregación influyen en la calidad predictiva, la convergencia y la eficiencia del aprendizaje federado síncrono cuando los clientes realizan cantidades desiguales de actualizaciones locales. Para ello, se plantea comparar métodos existentes mediante experimentos reproducibles, considerando métricas como la pérdida y la precisión predictiva, así como el número de rondas necesarias para alcanzar determinados niveles de rendimiento. Se distinguirán el trabajo computacional ejecutado, el tiempo de ejecución medido en CPU y el tiempo virtual de una federación simulada, evitando considerar estas magnitudes como equivalentes. Se estudiará el compromiso entre calidad del modelo y coste de entrenamiento.

### 3.5. Alcances y limitaciones
El trabajo se encuentra actualmente en una fase de fundamentación teórica y revisión bibliográfica. Se contempla inicialmente una arquitectura federada síncrona, previsiblemente horizontal, y una evaluación experimental mediante simulaciones ejecutables en CPU. FedAvg, FedProx y FedNova constituyen referencias candidatas para el estudio, sin que su inclusión definitiva esté decidida. La selección del framework, los conjuntos de datos, los modelos, las reglas de agregación y el protocolo experimental se realizará tras analizar los antecedentes científicos y consultar con el tutor. La posibilidad de desarrollar una modificación sencilla de algún método existente permanece abierta, condicionada a identificar una justificación científica y una contribución verificable.

## 4. Fuentes y dudas

### Referencias de apoyo

- Yang, Q., Liu, Y., Cheng, Y., Kang, Y., Chen, T. y Yu, H. (2019). *Federated Learning*. Capítulo 1, §§1.1–1.2 (pp. 1–5), y capítulo 4, §§4.2–4.3 (pp. 51–58). Especialmente: arquitecturas, datos non-IID, volúmenes desiguales de datos y comunicación.
- Luzón, M. V., et al. (2024). *A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends*. *IEEE/CAA Journal of Automatica Sinica*, 11(4), 824–850. DOI: 10.1109/JAS.2024.124215. Secciones II, III-A y V (pp. 825–827 y 831–832). Especialmente: flujo federado, comunicación, distribución de datos y agregación.

*Nota:* Estas son referencias bibliográficas que sustentan el contenido. Las páginas efectivamente leídas deben anotarse por separado cuando corresponda.

### Dudas pendientes para la revisión bibliográfica

- ¿Qué aspectos de los pasos locales desiguales aborda exactamente FedNova y bajo qué supuestos?
- ¿Cómo aislar experimentalmente el efecto de los pasos locales frente a las diferencias de hardware, cantidad de datos y heterogeneidad estadística?
- ¿Cómo se definirá y calculará el tiempo virtual federado, distinguiéndolo del tiempo real de ejecución y del trabajo computacional?
- ¿Qué métodos, modelos, particiones y métricas son adecuados para un protocolo reproducible y viable en CPU?
- ¿Qué alcance y contribución mínima resultarán justificables tras contrastar los antecedentes y consultarlo con el tutor?
