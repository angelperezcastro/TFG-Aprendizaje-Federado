##### 1. ¿Qué es el aprendizaje federado y qué problema pretende resolver? (6/10)

El aprendizaje federado tiene dos características principales: entrenar modelos sin que los datos salgan de local, lo que sale es el peso nuevo actualizado. Y que el número de épocas dependen de la capacidad computacional de cada hardware que se esté usando, ya que como se entrena simultáneamente en diferentes dispositivos, pues para evitar cuello de botella.

---

El aprendizaje federado es un paradigma de aprendizaje automático en el que varios clientes entrenan conjuntamente un modelo sin necesidad de centralizar sus datos. Cada cliente utiliza sus datos locales para actualizar el modelo y comunica al servidor información derivada del entrenamiento, como parámetros o actualizaciones. El servidor combina estas contribuciones para mejorar el modelo global.
Su principal objetivo es permitir el aprendizaje colaborativo sobre datos distribuidos, reduciendo la necesidad de compartir datos originales.

##### 2. ¿Qué diferencia existe entre aprendizaje centralizado y federado? (8/10)

En el centralizado los datos de todos los servidores confluyen en el mismo sitio (donde esté el modelo que va a ser enrtenado), mientras que en el federado, los datos no abandonan los dispositivos, por así decirlo es el modelo el que se manda a los diferentes servidores con diferentes datos para ser entrenado, y luego se actualizan los pesos y se hace una media entre todos los entrenamientos que ha recibido de cada servidor (los datos de estos servidores nunca salen de local).

---

En el aprendizaje centralizado, los datos procedentes de distintas fuentes se reúnen en una infraestructura central para entrenar el modelo.
En el aprendizaje federado, los datos permanecen en sus ubicaciones originales. El servidor distribuye el modelo global a los clientes, que lo entrenan localmente y devuelven sus actualizaciones. Después, el servidor las agrega para obtener una nueva versión del modelo global.
La forma concreta de combinar las actualizaciones depende del algoritmo de agregación utilizado.

##### 3. ¿Qué funciones desempeñan el servidor y los clientes? (8/10)
El servidor provee del modelo a los clientes. Los clientes tienen los datos que usan para entrenar el modelo en local, para posteriormente pasarles el resultado a los servidores.

---

El servidor coordina el proceso federado: mantiene el modelo global, lo distribuye a los clientes participantes, recibe sus actualizaciones y las combina mediante un algoritmo de agregación.
Los clientes poseen los datos locales, reciben el modelo global, realizan el entrenamiento sobre sus propios datos y envían las actualizaciones resultantes al servidor, sin necesidad de transmitir los datos originales.

##### 4. ¿Qué caracteriza a una ronda de entrenamiento federado síncrono? (6/10)
No sé la verdad, pero diría por intuición que consiste en que el peso nuevo no se actualiza hasta que todos los clientes han terminado todas las épocas de sus respectivos entrenamientos.

---

Una ronda de aprendizaje federado síncrono consiste en distribuir el modelo global a los clientes seleccionados, realizar el entrenamiento local en cada uno de ellos y esperar a recibir las actualizaciones de los clientes requeridos para esa ronda.
Una vez recibidas, el servidor las agrega para obtener el siguiente modelo global. La característica fundamental es que la siguiente ronda depende de completar esa fase de sincronización.

##### 5. ¿Qué ventajas y limitaciones introduce esta arquitectura? (3/10)
Ventajas: reducir el cuello de botella, mayor privacidad y seguridad de datos.
Desventajas: datos más sesgados, mayor ruido introducido.

---

Entre las ventajas del aprendizaje federado destacan la posibilidad de entrenar modelos colaborativos sin centralizar los datos originales y el aprovechamiento de recursos computacionales distribuidos.
Entre sus limitaciones se encuentran el coste de comunicación entre servidor y clientes, la heterogeneidad de los datos y de las capacidades computacionales, la posible presencia de clientes lentos y las dificultades para coordinar el entrenamiento y garantizar una convergencia adecuada.
Además, aunque evita centralizar los datos originales, no garantiza por sí mismo la privacidad ni la seguridad.

---

#### Conceptos Importantes
* **Heterogeneidad computacional:** los clientes tienen diferentes capacidades de procesamiento/memoria/disponibilidad.
* **Trabajo local desigual:** los clientes realizan diferentes cantidades de actualizaciones/pasos/épocas locales
* **Heterogeneidad estadística:** los clientes tienen datos con distribuciones diferentes, a menudo denominadas Non-IID

---

```mermaid
flowchart TD
    S["Servidor central: modelo global w_t"]
    D["Selecciona clientes y distribuye el modelo"]

    A["Cliente A: 1 paso local"]
    B["Cliente B: 3 pasos locales"]
    C["Cliente C: 5 pasos locales"]

    UA["Actualización del cliente A"]
    UB["Actualización del cliente B"]
    UC["Actualización del cliente C"]

    W["Barrera de sincronización: esperar las respuestas requeridas"]
    G["Servidor: agrega las actualizaciones"]
    N["Nuevo modelo global w_(t+1)"]

    S --> D

    D --> A
    D --> B
    D --> C

    A --> UA
    B --> UB
    C --> UC

    UA --> W
    UB --> W
    UC --> W

    W --> G
    G --> N

    N -.->|"Siguiente ronda"| S

    style S fill:#DCEBFF,stroke:#3777B8,color:#173A5B
    style N fill:#DCEBFF,stroke:#3777B8,color:#173A5B
    style A fill:#DDF3E5,stroke:#3B9364,color:#164A30
    style B fill:#DDF3E5,stroke:#3B9364,color:#164A30
    style C fill:#DDF3E5,stroke:#3B9364,color:#164A30
    style W fill:#FFF0CE,stroke:#C58C29,color:#684500
    style G fill:#DCEBFF,stroke:#3777B8,color:#173A5B
```


##### ¿Qué ocurre cuando un cliente termina su entrenamiento local antes que los demás en una federación síncrona? (8.5/10)
Se crea un cuello de botella, ya que este cliente se queda parado (no tiene que realizar más épocas, ya ha terminado) mientras espera a que terminen los otros dos clientes, para que el servidor pueda agregar las actualizaciones correctamente.

--------------------------
Cuando un cliente termina su entrenamiento local antes que los demás, debe esperar a que los restantes clientes requeridos completen su trabajo para que el servidor pueda realizar la agregación síncrona. Esto puede provocar tiempos de inactividad en los clientes rápidos y hacer que la duración de la ronda esté condicionada por los clientes más lentos (stragglers).

##### ¿Realizar más actualizaciones locales implica necesariamente tardar más tiempo? Explica por qué. (9/10)
Depende, no es lo mismo que un cliente con poca capacidad computacional (móvil de 100 euros) tenga que entrenar 5 épocas, a que un cliente con muchísima capacidad computacional (una tarjeta gráfica de última generación) tenga que entrenar 8 épocas. A pesar de que el segundo cliente tiene más épocas que entrenar, lo hará en menor tiempo que el primer cliente.

--------------------------

No necesariamente. El tiempo de entrenamiento depende tanto de la cantidad de trabajo local como de la capacidad computacional del dispositivo y otros factores, como el tamaño de los datos, el modelo y el hardware utilizado. Un cliente potente puede ejecutar más pasos locales en menos tiempo que otro cliente con menor capacidad de procesamiento.

##### ¿Por qué realizar distintos números de pasos locales podría afectar a la calidad del modelo global después de la agregación?
Debido a la heterogeneidad estadística, los clientes tienen distribuciones de datos diferentes, lo cual puede aumentar el ruido, afectando así a la calidad del modelo global post agregación.

-------------------------

Cuando los clientes realizan distintos números de pasos locales, sus modelos pueden experimentar cambios de diferente magnitud respecto al modelo global inicial.
Al agregar estas actualizaciones sin tener adecuadamente en cuenta las diferencias de trabajo local, se puede alterar la dirección o magnitud de la actualización global y afectar a la convergencia y al rendimiento predictivo.
Este problema puede agravarse si existe heterogeneidad estadística, ya que los clientes entrenan con distribuciones de datos diferentes. Sin embargo, la heterogeneidad estadística no es necesaria para que los pasos locales desiguales influyan en la agregación.


## 4. Glosario de aprendizaje federado

1. **Aprendizaje federado:** paradigma de aprendizaje automático en el que varios clientes entrenan colaborativamente un modelo sin necesidad de centralizar sus datos originales. Los clientes entrenan localmente y comunican actualizaciones que permiten construir un modelo global compartido.
2. **Cliente federado:** dispositivo o entidad que posee datos locales, recibe el modelo global, realiza entrenamiento sobre esos datos y comunica al servidor los parámetros o actualizaciones resultantes.
3. **Servidor de agregación:** componente que coordina el entrenamiento federado, distribuye el modelo global, recibe las actualizaciones de los clientes participantes y las combina mediante una regla de agregación.
4. **Modelo global y modelo local:**  
- Modelo global: versión compartida del modelo, mantenida por el servidor y actualizada mediante la agregación de contribuciones de los clientes.
- Modelo local: copia del modelo global que un cliente entrena utilizando exclusivamente sus datos locales.

5. **Ronda de comunicación:** ciclo de aprendizaje federado que comprende la distribución del modelo global, el entrenamiento local de los clientes participantes, el envío de actualizaciones y su agregación para obtener el siguiente modelo global.
6. **Actualización local:** modificación de los parámetros de un modelo durante su entrenamiento local. Un cliente puede realizar varios pasos de actualización antes de enviar al servidor sus parámetros finales o el cambio acumulado respecto al modelo recibido.
7. **Agregación:** procedimiento mediante el cual se combinan los parámetros o las actualizaciones de diferentes clientes, siguiendo una regla determinada, para generar una nueva versión del modelo global.

8. **Sincronización:** mecanismo que coordina el avance de las rondas federadas. En una federación síncrona, el servidor espera las actualizaciones requeridas de los clientes participantes antes de realizar la agregación y continuar con la siguiente ronda.
9. **Heterogeneidad computacional:** diferencias entre los recursos y capacidades de procesamiento de los clientes, como velocidad de cálculo, memoria o disponibilidad, que pueden provocar distintos tiempos de entrenamiento.
10. **Heterogeneidad estadística:** diferencias entre las distribuciones de datos de los clientes. Por ejemplo, que algunos clientes tengan predominantemente muestras de determinadas clases y otros de clases distintas. Puede dificultar la optimización y la convergencia del modelo global.

## 5. Referencias de apoyo y trazabilidad

Referencias incorporadas en el saneamiento del 30/11/2026 a partir de los metadatos y la trazabilidad ya documentados en el repositorio. No se atribuye con ello una nueva lectura o verificación de los PDF originales ni se alteran las respuestas iniciales y sus correcciones.

- Luzón et al. (2024). *A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends*. IEEE/CAA Journal of Automatica Sinica, 11(4), 824–850. DOI: 10.1109/JAS.2024.124215. Clave: `luzonTutorialFederatedLearning2024`. Fundamentos y flujo federado: §§II y III-A, pp. 825–827; limitaciones de privacidad: §III-D, pp. 828–829.
- Yang et al. (2019). *Federated Learning*. Morgan & Claypool Publishers. DOI: 10.2200/S00960ED2V01Y201910AIM043. ISBN electrónico: 9781681736983. Clave: `2019YangFederated`. Arquitectura y entrenamiento: §§4.2–4.3, pp. 51–60.

Procedencia: [consolidación de semana 1, §§2–3](2026-11-27-consolidacion-semana1.md), [trazabilidad de semana 2, §§7 y 10](../semana2/semana_02_dia_05.md) y [metadatos BibTeX](../../../references/references.bib). Los ejemplos del apunte son didácticos, no resultados experimentales.
