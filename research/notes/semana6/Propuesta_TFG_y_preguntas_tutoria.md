# Propuesta preliminar de investigación y cuestiones para la tutoría del TFG

**Título provisional:** Robustez de la agregación en aprendizaje federado síncrono con heterogeneidad computacional

**Estudiante:** Ángel Pérez  
**Tutor:** José María Moyano Murillo  
**Universidad de Sevilla — ETSII**  
**Curso académico:** 2026/2027  
**Fecha:** 9 de diciembre de 2026

## 1. Contexto y motivación

Tras estudiar los fundamentos del aprendizaje federado y revisar la literatura relacionada con la heterogeneidad computacional, he identificado diferentes líneas de investigación centradas en los problemas derivados de que los clientes realicen cantidades desiguales de entrenamiento local.

En aprendizaje federado síncrono, las diferencias en las capacidades computacionales de los clientes pueden provocar que los dispositivos más rápidos permanezcan inactivos mientras esperan a los más lentos. Una posible solución consiste en adaptar el trabajo local a los recursos disponibles de cada cliente. Sin embargo, esto puede modificar la influencia efectiva de sus actualizaciones sobre el modelo global.

Durante la revisión bibliográfica he estudiado, entre otros, FedAvg, FedProx, FedNova, FedShuffleGen, FedACS, FedAU y distintos métodos de asignación adaptativa del trabajo local.

Dado que la normalización de actualizaciones y la asignación adaptativa son mecanismos que ya cuentan con antecedentes en la literatura, he identificado dos posibles líneas de investigación que considero interesantes y potencialmente viables para el TFG.

## 2. Propuesta principal: robustez frente a errores de estimación

### Planteamiento

Los métodos que adaptan el trabajo local a las capacidades computacionales de los clientes pueden depender de estimaciones de sus velocidades de entrenamiento, del trabajo que podrán completar y de la probabilidad de que entreguen sus actualizaciones dentro del plazo establecido.

La primera propuesta consiste en estudiar cómo afectan los errores de estas estimaciones a la agregación y, en particular, comparar la normalización mediante el trabajo previsto por el servidor frente a la normalización mediante el trabajo realmente ejecutado y comunicado por los clientes.

### Resultados matemáticos preliminares

El análisis realizado hasta ahora ha permitido identificar cuatro propiedades:

- Bajo determinados supuestos, normalizar mediante el trabajo observado permite eliminar la distorsión relativa de los coeficientes esperados atribuible a errores multiplicativos de estimación del trabajo.
- Cuando existen simultáneamente errores de trabajo y de entrega, estos pueden compensarse entre sí. En determinadas condiciones, utilizar el trabajo observado puede incluso aumentar la distorsión de los pesos relativos.
- Conocer correctamente las probabilidades de entrega no garantiza recuperar la actualización potencial objetivo cuando la recepción depende de las direcciones de las actualizaciones locales.
- La corrección de las probabilidades de entrega puede introducir una elevada varianza cuando dichas probabilidades son pequeñas.

Para el caso simplificado de dos clientes con pesos estadísticos iguales, también he obtenido una condición matemática que permite determinar cuándo cada variante de normalización produce una menor distorsión relativa.

Estas propiedades han sido revisadas algebraicamente, aunque todavía queda por determinar su originalidad respecto a los antecedentes publicados y su relevancia experimental.

### Posible contribución científica

La contribución consistiría en caracterizar las condiciones de validez y las limitaciones de estos mecanismos, estudiar los efectos conjuntos de los errores y evaluar sus consecuencias sobre la calidad del modelo y la eficiencia temporal.

No se plantea necesariamente desarrollar un algoritmo completamente nuevo, sino obtener resultados científicos que permitan comprender mejor cuándo funcionan estos mecanismos y cuándo dejan de hacerlo.

### Cuestiones para el José María

**1.** ¿Considera que estudiar matemáticamente estos fenómenos y evaluar experimentalmente sus consecuencias constituye una línea de investigación con suficiente interés científico respecto a los antecedentes existentes, especialmente FedNova, FedACS y FedAU?

**2.** ¿Considera suficiente para el TFG una caracterización matemática y experimental rigurosa de las condiciones de validez y limitaciones de mecanismos existentes, o sería preferible desarrollar una variante metodológica propia?

¿Serían aceptables resultados negativos si permiten identificar y justificar las condiciones bajo las cuales dichos mecanismos dejan de funcionar correctamente?

## 3. Propuesta alternativa: interacción entre asignación del trabajo y agregación

La segunda línea de investigación consistiría en estudiar de manera separada y conjunta el efecto de la política de asignación del trabajo local y el de la regla de agregación.

Se plantea un diseño experimental factorial que cruce dos políticas de asignación con dos métodos de agregación:

| Política de asignación | FedAvg | FedNova |
|---|---|---|
| Fija heterogénea | Experimento 1 | Experimento 2 |
| Adaptativa según capacidad y plazo | Experimento 3 | Experimento 4 |

La finalidad sería determinar si la ventaja de utilizar una agregación normalizada depende de cómo se distribuye el trabajo computacional entre los clientes.

Existen antecedentes experimentales próximos, como FedNova, FedStop y los trabajos que combinan asignación temporal y normalización. Por tanto, el posible valor añadido estaría en estudiar específicamente esta interacción bajo una política de asignación basada en capacidad computacional y plazo, utilizando trazas emparejadas y presupuestos temporales equivalentes.

### Cuestión para el José María

**3.** ¿Considera que este diseño experimental presenta suficiente valor científico respecto a los antecedentes publicados? Teniendo en cuenta ambas propuestas, ¿cuál considera más interesante y adecuada para desarrollar como contribución principal del TFG?

## 4. Metodología experimental

Independientemente de la propuesta seleccionada, planteo comenzar con experimentos sintéticos de bajo coste que permitan verificar las propiedades matemáticas y los casos límite.

Posteriormente, se trasladarían los escenarios más relevantes a un entorno reproducible de aprendizaje federado síncrono.

El diseño experimental contemplaría:

- Clientes con diferentes capacidades computacionales.
- Escenarios IID y non-IID controlados.
- Diferentes cantidades de entrenamiento local.
- Comparaciones entre métodos bajo condiciones equivalentes.
- Réplicas independientes y semillas emparejadas.
- Análisis de la incertidumbre de los resultados.
- Comparaciones a igualdad de tiempo, trabajo computacional o rondas, según la pregunta de investigación.

Entre las posibles métricas se encuentran la distorsión de los pesos efectivos, el sesgo vectorial de la actualización, la exactitud y pérdida del modelo, el trabajo computacional acumulado y el tiempo hasta alcanzar una calidad determinada.

### Cuestión para el José María 

**4.** ¿Qué métodos considera imprescindibles como referencia para la línea de investigación seleccionada? ¿Sería adecuado comenzar con FedAvg y FedNova, valorar la inclusión de FedProx e incorporar métodos específicos de participación o asignación temporal cuando resulten directamente pertinentes?

## 5. Recursos computacionales y simulación temporal

Dadas las limitaciones del equipo disponible, planteo desarrollar los experimentos mediante simulación local, utilizando modelos de tamaño reducido y priorizando configuraciones ejecutables en CPU.

Para representar la heterogeneidad computacional, cada cliente dispondría de un perfil de velocidad que determinaría el tiempo necesario para completar su entrenamiento local.

La duración de las rondas se calcularía mediante un modelo temporal que represente la ejecución concurrente de los clientes y los correspondientes mecanismos de sincronización.

Se distinguirían expresamente:

- El tiempo físico de ejecución del programa.
- El tiempo de CPU consumido.
- El tiempo virtual de la federación simulada.
- El trabajo computacional acumulado.

Se realizarían pruebas de viabilidad, calibración y sensibilidad antes de establecer el protocolo experimental definitivo.

### Cuestión para José María

**5.** ¿Considera metodológicamente válido utilizar perfiles de velocidad y un reloj virtual para representar la ejecución federada paralela, diferenciándolo del tiempo físico de ejecución? ¿Qué nivel de calibración o validación considera necesario para respaldar las conclusiones temporales?

## 6. Alcance y criterios de éxito

La intención es seleccionar una única línea de investigación principal, evitando ampliar excesivamente el alcance del TFG.

El trabajo se limitaría inicialmente al aprendizaje federado síncrono con heterogeneidad computacional y trabajo local desigual. No se pretende abordar problemas de privacidad diferencial, seguridad adversaria, aprendizaje federado asíncrono ni despliegue distribuido a gran escala.

Consideraría satisfactorio que el TFG permitiera:

1. Formular una pregunta de investigación concreta y respaldada por la literatura.
2. Caracterizar matemáticamente las condiciones de validez y limitaciones del mecanismo estudiado.
3. Validar las implementaciones de los métodos de referencia.
4. Obtener resultados reproducibles mediante experimentos controlados.
5. Cuantificar los efectos observados y su incertidumbre.
6. Extraer conclusiones justificadas, independientemente de que la estrategia estudiada supere o no a los métodos existentes.

### Cuestión para José maría

**6.** ¿Qué alcance considera razonable para los experimentos en cuanto a datasets, arquitecturas, número de clientes, niveles de heterogeneidad, semillas y métricas?

¿Qué nivel de validación matemática, experimental y de reproducibilidad considera necesario para que las conclusiones del TFG estén suficientemente respaldadas?


