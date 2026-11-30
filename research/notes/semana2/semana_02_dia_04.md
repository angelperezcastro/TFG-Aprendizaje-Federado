# Semana 2 — Día 4: Stragglers y eficiencia temporal

**Fase:** Fundamentos\
**Fecha planificada:** 03/12/2026\
**Fecha real de realización:** 30/11/2026\
**Jornada:** 9 de 121

## 1. Objetivos y fuentes

La página 7 de la planificación v2.1 establece tres actividades: estudiar el apartado V del tutorial, relacionar *stragglers* y eficiencia temporal y resolver diez preguntas de autoevaluación. Este documento desarrolla esas actividades. Su existencia no certifica que se hayan completado las lecturas ni la autoevaluación personal.

La pregunta que guía la jornada es cómo aprovechar recursos computacionales heterogéneos sin confundir el ahorro de tiempo por ronda con la calidad de la optimización global.

- Fuente principal: Luzón et al. (2024), sección V, pp. 831–833 (pp. 8–10 del PDF), figura 6 y apartados a–d. Se ha consultado el PDF del proyecto. En la p. 833 la sección V termina antes de la sección VI.
- Continuidad: Yang et al. (2019), sección 4.3.2, pp. 58–60 (pp. 78–80 del PDF), algoritmo 4.1, estudiado el día 2; McMahan et al. (2017), referencia original de FedAvg; Karimireddy et al. (2020) y Wang et al. (2020), introducidos el día 3.
- Los modelos temporales, ejemplos numéricos, métricas operativas y preguntas de este documento son elaboraciones didácticas. No se atribuyen literalmente a la sección V de Luzón ni constituyen resultados empíricos. No se realiza todavía una revisión exhaustiva de técnicas para resolver el problema de los stragglers.

## 2. Metodología de simulación según Luzón et al.

### 2.1. Diseñar un escenario federado

La sección V trata el diseño de experimentos simulados en los que los clientes entrenan sobre sus respectivas particiones sin acceder a las de otros. La simulación permite controlar condiciones, aunque no reproduce automáticamente todas las propiedades de un despliegue real. La figura 6 (p. 831) organiza las decisiones sobre el problema, la distribución de datos, los modelos, la agregación y la estrategia de entrenamiento antes de ejecutar el escenario.

| Decisión | Contenido de la sección V | Aplicación provisional al TFG |
|---|---|---|
| Tipo de problema | HFL o VFL según el reparto de datos y características. | HFL con arquitectura cliente-servidor síncrona. |
| Distribución | Datos naturalmente federados o particiones para simular clientes; heterogeneidad de datos. | Controlar por separado tamaños, distribuciones y capacidad de cómputo. |
| Modelo | Elegir según la tarea y los datos. | Modelo común con parámetros compatibles inicialmente. |
| Agregación | Estrategia adecuada al tipo de modelo; FedAvg es un ejemplo para modelos parametrizados por vectores. | FedAvg como referencia; alternativas pendientes de estudio y aprobación. |
| Entrenamiento | Rondas, participación, optimizador y otros hiperparámetros. | Controlar pasos locales y presupuesto temporal. |
| Evaluación | Rendimiento local, global y del sistema. | Medir calidad predictiva y coste temporal bajo condiciones comparables. |

La columna de aplicación es una propuesta de trabajo, no una decisión del tutor ni una reproducción literal de la figura 6. No se fija aún dataset, framework, método de agregación novedoso ni arquitectura de red neuronal.

### 2.2. Distribución de datos y modelos

En HFL, clientes diferentes disponen de ejemplos distintos con espacios de características compatibles. El volumen local $n_k$ y la distribución de los ejemplos son factores diferentes. Una partición con igual número de ejemplos por cliente no garantiza IID, y una distribución común no exige tamaños iguales. La partición aleatoria es una forma de aproximar un escenario IID, no una garantía de igualdad exacta entre las distribuciones empíricas.

El tutorial considera datos naturalmente agrupados por usuarios y particiones artificiales, incluyendo particiones heterogéneas mediante distribuciones de Dirichlet (p. 832). Para aislar la heterogeneidad computacional sería razonable comenzar con tamaños comparables y una distribución aproximadamente IID; la matriz del día 3 añade después escenarios non-IID. La decisión debe quedar documentada y validarse más adelante.

### 2.3. Evaluación local, global y del sistema

Luzón et al. distinguen la evaluación local de la evaluación global y señalan la importancia de medir el rendimiento del sistema federado (sección V-d, p. 832). Un buen resultado en un cliente no garantiza un buen resultado agregado. Además, la calidad predictiva no describe por sí sola el coste de obtener el modelo. En nuestro problema, el tiempo y el trabajo local son dimensiones necesarias para interpretar los resultados.

## 3. Qué es un straggler

Un *straggler* es un participante cuya contribución llega relativamente tarde respecto a otros participantes o respecto al plazo esperado del protocolo. No existe un umbral universal: la definición operativa depende de la ronda, el plazo, la política de selección y las condiciones de ejecución.

Un cliente puede tardar por disponer de menos capacidad de cómputo, por realizar más trabajo, por competir por recursos, por una conexión lenta o por retrasos de planificación. No todos esos factores son heterogeneidad computacional en sentido estricto. Una diferencia en distribución de datos es heterogeneidad estadística; una diferencia en cantidad de datos puede cambiar el trabajo por época incluso si la velocidad de cómputo es idéntica.

En una ronda que espera todos los resultados seleccionados, un cliente retrasado puede determinar la duración de la fase paralela. Esto no significa que todo protocolo síncrono tenga que esperar a todos los clientes existentes: puede seleccionar un subconjunto, establecer un plazo o aceptar un cuórum antes de agregar. Estas políticas modifican quién participa efectivamente y pueden cambiar las propiedades estadísticas y de optimización.

El *client drift* del día 3 se refiere a las trayectorias o actualizaciones de optimización; el straggler es un fenómeno temporal o de sistema. Pueden coexistir, pero ninguno implica necesariamente el otro.

## 4. Modelo temporal simplificado

### 4.1. Tiempo de entrenamiento local

Conservamos $\tau_k^t$ para el número de pasos locales de SGD del cliente $k$ en la ronda $t$. Sea $v_k^t>0$ una velocidad idealizada constante, medida en pasos por segundo. Suponiendo pasos de coste constante y sin interrupciones:

$$
T_{k,\mathrm{loc}}^t=\frac{\tau_k^t}{v_k^t}.
$$

La unidad del cociente es pasos/(pasos/s) = segundos. Si el cliente realiza 20 pasos y su velocidad es 2 pasos/s, tarda 10 s. El tiempo de un paso puede variar por tamaño de minibatch, modelo, hardware, memoria, carga concurrente o implementación; en ese caso se puede medir cada duración o sumar sus costes, en lugar de imponer una velocidad constante. Los pasos no son por sí mismos una medida universal de FLOPs, energía o tiempo.

### 4.2. Duración de una ronda síncrona

Sea $S_t$ el conjunto no vacío de clientes seleccionados. Supongamos que todos empiezan a la vez, entrenan en paralelo, devuelven sus resultados y el servidor espera a todos. Si se omite la comunicación y la agregación, la duración es

$$
T_{\mathrm{ronda}}^t=\max_{k\in S_t}T_{k,\mathrm{loc}}^t.
$$

La suma de los tiempos individuales mide tiempo-cliente acumulado, no tiempo de pared cuando los clientes trabajan simultáneamente. Si tardan 20, 10 y 5 segundos, la fase paralela dura 20 segundos y no 35.

Para un modelo algo más detallado, sean $d_k^t$ y $u_k^t$ las latencias de descarga y subida, $T_{\mathrm{srv}}^t$ el tiempo de servidor no solapado con las rutas de clientes y $\Lambda_k^t=d_k^t+T_{k,\mathrm{loc}}^t+u_k^t$ la latencia total del cliente. Se reserva $L_k$ para el número de pasos por época, como en el día 2. En un modelo con rutas de clientes concurrentes desde un origen temporal común, sin colas ni contención, y servidor fuera de esa fase:

$$
T_{\mathrm{ronda}}^t=T_{\mathrm{srv}}^t+\max_{k\in S_t} \Lambda_k^t.
$$

No es una identidad universal: si las transmisiones se serializan, hay contención, los clientes se lanzan en distintos instantes o se solapan tareas del servidor, hay que modificar el modelo o medir la duración observada. Los costes no deben contarse dos veces.

### 4.3. Espera y utilización

En la fase local idealizada de inicio simultáneo, la espera hasta la barrera local es

$$
W_k^t=\max_{h\in S_t}T_{h,\mathrm{loc}}^t-T_{k,\mathrm{loc}}^t.
$$

Suponiendo un cliente por recurso dedicado y ningún otro trabajo durante la espera, la fracción de tiempo-cliente dedicado a entrenar es

$$
U^t=\frac{\sum_{k\in S_t}T_{k,\mathrm{loc}}^t}{|S_t|\max_{k\in S_t}T_{k,\mathrm{loc}}^t}.
$$

Se requiere una fase de duración positiva. Esta métrica representa ocupación temporal idealizada, no utilización física de CPU/GPU, ni productividad ponderada por velocidad. En sistemas reales un cliente puede hacer otras tareas mientras espera.

## 5. Ejercicio resuelto: tres clientes de distinta velocidad

Continuamos con el ejemplo del día 2. Cada cliente posee 320 muestras, usa minibatches de 32 y realiza una actualización por minibatch. Una época completa requiere $320/32=10$ pasos. Las velocidades son 1, 2 y 4 pasos/s, respectivamente para A (lento), B (intermedio) y C (rápido). Todos los datos se conservan, no hay lotes incompletos y no contamos comunicación en esta primera comparación. Conservamos también las etiquetas de los escenarios del día 2: política A para tiempo fijo y política B para épocas fijas.

### 5.1. Política B: dos épocas fijas

Todos hacen 20 pasos porque dos épocas son dos recorridos completos de 10 pasos. No se impone un plazo temporal.

| Cliente | Velocidad (pasos/s) | Pasos | Épocas | Tiempo local (s) | Espera (s) |
|---|---:|---:|---:|---:|---:|
| A, lento | 1 | 20 | 2 | 20 | 0 |
| B, intermedio | 2 | 20 | 2 | 10 | 10 |
| C, rápido | 4 | 20 | 2 | 5 | 15 |
| Total | — | 60 | 6 (suma local) | 35 | 25 |

El cliente A tarda 20/1 = 20 s, B tarda 20/2 = 10 s y C tarda 20/4 = 5 s. A marca la barrera de 20 s. B espera otros 10 s y C otros 15 s. Los 25 segundos de espera acumulada son segundos-cliente, no un retraso adicional de 25 s en la ronda.

```text
A |====================| 20 s
B |==========----------| 20 s
C |=====---------------| 20 s
  0                   20
= entrenamiento; - espera
```

Se procesan $60\cdot32=1920$ ejemplos contando repeticiones. Frente a los 960 ejemplos disponibles, equivalen a dos recorridos globales completos. La ocupación temporal es $35/(3\cdot20)=7/12\approx58{,}33\%$. El 41,67 % restante es espera en este modelo.

### 5.2. Política A: presupuesto local fijo de 10 segundos

Si los pasos son indivisibles y se realizan solo los que caben dentro del plazo $D=10$ s, el número de actualizaciones es

$$
\tau_k^t=\lfloor v_k^tD\rfloor.
$$

No se presupone completar épocas enteras en general. Aquí las cantidades resultan divisibles por diez, así que sí se completan épocas enteras.

| Cliente | Velocidad (pasos/s) | Pasos | Épocas | Tiempo local (s) | Espera hasta barrera (s) |
|---|---:|---:|---:|---:|---:|
| A | 1 | 10 | 1 | 10 | 0 |
| B | 2 | 20 | 2 | 10 | 0 |
| C | 4 | 40 | 4 | 10 | 0 |
| Total | — | 70 | 7 (suma local) | 30 | 0 |

¿Por qué una, dos y cuatro épocas? Porque el cliente A puede ejecutar 10 pasos en 10 segundos y necesita 10 por época; B ejecuta 20 y repite el recorrido dos veces; C ejecuta 40 y recorre su conjunto cuatro veces. En este ejemplo los tres terminan simultáneamente. Si el cociente no fuera entero, la ejecución podría dejar un resto de tiempo sin utilizar y una época incompleta.

Los 70 pasos procesan 2240 ejemplos contando repeticiones, equivalentes a $2240/960=7/3$ recorridos globales por volumen, no a una cobertura uniforme. La ocupación temporal idealizada es 100 %. Si la política exige esperar hasta el plazo aun cuando todos acaben antes, hay que utilizar el plazo real de la barrera en la fórmula de ocupación.

### 5.3. Comparación

| Métrica | Política B: épocas fijas | Política A: tiempo fijo |
|---|---:|---:|
| Tiempo local paralelo | 20 s | 10 s |
| Trabajo total | 60 pasos | 70 pasos |
| Pasos por segundo de fase paralela | 3 | 7 |
| Espera acumulada | 25 s-cliente | 0 s-cliente |
| Ocupación temporal idealizada | 58,33 % | 100 % |
| Trabajo local desigual | No | Sí |

El tiempo de la fase local se reduce un 50 %, mientras que el número de pasos aumenta $10/60\approx16{,}67\%$. La tasa agregada de pasos aumenta de 3 a 7 pasos/s, un factor $7/3$. Ninguna de estas cifras indica la mejora de accuracy o loss. El cliente rápido contribuye con más actualizaciones locales, lo que puede alterar la dirección de la agregación, como se estudió el día 3. Los pesos de FedAvg siguen siendo iguales en este ejemplo si todos participan y poseen la misma cantidad de datos. Igual peso de agregación no implica igual influencia dinámica.

### 5.4. Qué sucede al añadir comunicación y servidor

Supongamos, solo para ilustrar, 2 s de coste adicional no solapado e idéntico en ambas políticas. Las rondas duran 22 s para la política B (épocas fijas) y 12 s para la política A (tiempo fijo). El ahorro de tiempo por ronda pasa de 50 % a $10/22\approx45{,}45\%$. No se deben extrapolar estas cifras a un despliegue real; dependen de los costes supuestos.

## 6. Eficiencia temporal y calidad del modelo

### 6.1. Tiempo acumulado y objetivo de calidad

Denotamos por $t=0,1,\ldots$ el estado del modelo global $w^t$, donde $w^0$ es el modelo inicial. La ronda $t$ transforma $w^t$ en $w^{t+1}$, en coherencia con las notas anteriores. Tras $R$ rondas:

$$
T_{\mathrm{acum}}(R)=\sum_{t=0}^{R-1}T_{\mathrm{ronda}}^t.
$$

Si medimos costes de evaluación, inicialización o espera entre rondas fuera de las duraciones de ronda, se deben sumar explícitamente al tiempo extremo a extremo. La frontera de medición debe ser idéntica en ambos métodos.

Sea $R\in\mathbb Z_{\geq0}$ el número de rondas completadas, $A(w^R)$ la accuracy de evaluación sobre un conjunto común y $A_\star$ un umbral prefijado. Si el conjunto de rondas que satisfacen el umbral no está vacío, el primer número de rondas en que se alcanza el objetivo es

$$
R_\star=\min\{R\in\mathbb Z_{\geq0}:A(w^R)\geq A_\star\}.
$$

El mínimo únicamente existe si ese conjunto no está vacío. Cuando $R_\star$ existe, el tiempo correspondiente, bajo el modelo sin costes externos, es $T_{\mathrm{objetivo}}=T_{\mathrm{acum}}(R_\star)$. Para loss se invierte la desigualdad. Si la métrica solo se evalúa cada cierto número de rondas, la primera llegada observada está limitada por esa frecuencia. Alcanzar el umbral una vez tampoco implica convergencia matemática ni que se mantenga. Si no se alcanza dentro del presupuesto experimental, se registra «objetivo no alcanzado dentro del presupuesto», junto con el presupuesto y la calidad final, en vez de inventar un tiempo. Esto no demuestra que el objetivo no pueda alcanzarse con un presupuesto mayor.

### 6.2. Ejemplo: una ronda más rápida no garantiza terminar antes

Valores hipotéticos, no mediciones ni resultados de FedNova/FedAvg:

En este ejemplo, las letras A, B y C identifican estrategias hipotéticas, independientemente de las etiquetas de los clientes y de las políticas del apartado 5.

| Estrategia | Tiempo/ronda | Rondas hasta 90 % de accuracy | Tiempo hasta objetivo |
|---|---:|---:|---:|
| A | 22 s | 20 | 440 s |
| B | 12 s | 35 | 420 s |
| C | 12 s | 40 | 480 s |

A tarda $22\cdot20=440$ s. B tarda $12\cdot35=420$ s, 20 s menos (4,55 % de reducción frente a A). C tarda $12\cdot40=480$ s, 40 s más (9,09 % de incremento). Para superar estrictamente a A, un método de rondas de 12 s necesita cumplir $12R<440$, esto es, como máximo 36 rondas enteras. Con 37 rondas tardaría 444 s.

La comparación válida requiere mismo objetivo de calidad, conjunto de evaluación, condiciones iniciales comparables, criterio de parada y presupuestos bien descritos. Se pueden usar varias semillas para estudiar variabilidad; no se debe elegir solo la ejecución favorable.

### 6.3. Métricas a registrar posteriormente

| Métrica | Unidad o criterio | Precaución |
|---|---|---|
| Accuracy | Fracción o porcentaje | Misma evaluación y escala. |
| Loss | Valor de función de pérdida | Misma definición y reducción. |
| Rondas hasta objetivo | Rondas | No equivale a tiempo. |
| Tiempo por ronda | s | Registrar qué costes incluye. |
| Tiempo hasta objetivo | s | Mismo umbral y política de evaluación. |
| Pasos locales por cliente y ronda | Actualizaciones | No confundir con épocas. |
| Ejemplos procesados | Ejemplos, incluyendo repeticiones | No es número de ejemplos únicos. |
| Espera acumulada | s-cliente | No equivale a tiempo de pared. |
| Comunicación | Bytes transmitidos, mensajes o rondas | Definir qué se contabiliza. |
| Participación efectiva | Clientes aceptados/seleccionados | Registrar abandonos y plazos. |

Un análisis útil muestra curvas de calidad frente a rondas y frente a tiempo, junto con el coste y la distribución del trabajo local. Dos métodos pueden situarse en distintos puntos del compromiso entre calidad y coste. No se declara una métrica definitiva ni una contribución novedosa todavía.

## 7. Tiempo real, CPU y tiempo virtual de simulación

La planificación v2.1 (p. 3) exige distinguir el tiempo real de CPU del tiempo virtual de simulación. En términos operativos conviene distinguir tres magnitudes:

- Tiempo de pared observado: tiempo transcurrido medido desde el inicio hasta el final de la operación, incluyendo esperas si están dentro de la frontera de medición.
- Tiempo de CPU: tiempo de ejecución de procesador contabilizado para un proceso o conjunto de procesos; puede diferir del tiempo de pared debido al paralelismo y a las esperas. Para GPU se necesitarían métricas de ejecución adecuadas.
- Tiempo virtual: duración que predice un modelo de simulación, por ejemplo, $\max_k(\tau_k/v_k)$. No representa una medición de hardware real.

Si ejecutamos los tres clientes del ejemplo secuencialmente en un único ordenador, sus tiempos locales idealizados sumarían 35 s bajo la política B (épocas fijas), mientras que el modelo paralelo predice 20 s. Medir el tiempo de ejecución de ese simulador no convierte sus 20 s virtuales en un benchmark de un sistema distribuido real. Un retardo artificial también puede representar un escenario simulado sin reproducir la capacidad física del dispositivo. Se deberá etiquetar cualquier gráfico con la modalidad temporal utilizada.

## 8. Políticas ante stragglers y relación con el TFG

| Política | Ventaja posible | Riesgo o limitación |
|---|---|---|
| Esperar todos los clientes seleccionados | Recibir todas las contribuciones esperadas. | Duración condicionada por el más lento. |
| Permitir pasos desiguales dentro de un plazo | Aprovechar capacidad de clientes rápidos. | Cambiar el trabajo y la dinámica de optimización. |
| Aceptar solo resultados a tiempo | Limitar la duración de ronda. | Exclusión sistemática y sesgo de participación; puede no llegar ningún resultado. |
| Selección de clientes según disponibilidad o velocidad | Reducir retrasos en ciertos escenarios. | Modificar la representatividad de los datos y la participación. |
| Agregación adaptada al trabajo local | Abordar efectos del trabajo desigual. | No elimina necesariamente la espera si no cambia el protocolo; requiere validación científica. |

Si solo se agregan los clientes que responden, definimos $A_t\subseteq S_t$ como conjunto aceptado. Para una media ponderada por muestras en este conjunto, $q_k^t=n_k/\sum_{h\in A_t}n_h$ para $k\in A_t$, siempre que $A_t$ no esté vacío y sus tamaños sean positivos. Si no hay resultados se necesita una regla explícita (por ejemplo, no actualizar y registrar el fallo). No debe suponerse que esa agregación es una estimación sin sesgo del objetivo global cuando la selección está relacionada con las características de los datos.

El núcleo del TFG es el trabajo local desigual en FL síncrono y sus efectos sobre la agregación, con una dimensión temporal. Mejorar la agregación y mejorar la planificación de clientes son problemas relacionados pero diferentes. En esta fase no se elige todavía una solución, ni se afirma que SCAFFOLD o FedNova resuelvan universalmente todos los stragglers. Las lecturas completas de los algoritmos quedan pendientes para el estado del arte.

## 9. Diez preguntas de autoevaluación resueltas

Intenta contestar sin mirar la solución. Las respuestas de referencia son parte del entregable, no una certificación de que hayas superado la autoevaluación.

### 1. ¿Qué propone la sección V del tutorial?

Una metodología para diseñar escenarios de aprendizaje federado simulado: definir tipo de problema y reparto de datos, modelo, agregación, estrategia de entrenamiento y evaluación, antes de desplegar y ejecutar. En nuestro caso sirve como estructura para controlar separadamente las variables de cómputo y datos.

### 2. ¿Qué es un straggler? ¿Es necesariamente un cliente con datos non-IID?

Un cliente cuyo resultado llega tarde respecto a la política de sincronización. Puede ser lento por cómputo, comunicación, mayor trabajo o colas, aunque sus datos sean IID. La heterogeneidad estadística describe distribuciones, no velocidades de ejecución.

### 3. ¿Por qué un cliente lento determina la duración de una ronda síncrona?

Si todos los participantes empiezan simultáneamente y el servidor espera todos sus resultados, la fase termina al finalizar la ruta más larga. En el modelo local simplificado la duración es el máximo de los tiempos locales, no su suma. Otros protocolos síncronos pueden usar plazos o cuórums.

### 4. ¿Cuánto tardan los clientes A, B y C si hacen dos épocas?

Con 320 ejemplos y batch de 32 hay diez pasos por época. Dos épocas son veinte pasos. Dividiendo por sus velocidades, tardan 20, 10 y 5 s. La fase dura 20 s y las esperas son 0, 10 y 15 s-cliente.

### 5. ¿Cuántos pasos y épocas realizan si todos tienen diez segundos?

A ejecuta 10 pasos, B 20 y C 40. Como una época contiene diez pasos, realizan respectivamente 1, 2 y 4 épocas completas. Se realizan 70 pasos en total y se procesan 2240 ejemplos con repeticiones. La suma de siete épocas locales equivale a 7/3 recorridos globales por volumen, no a siete épocas globales.

### 6. ¿Por qué no debe sumarse el tiempo de los tres clientes para medir una ronda paralela?

La suma de 35 s-cliente representa ocupación temporal acumulada de entrenamiento, mientras que el intervalo común dura 20 s. Si los clientes ejecutaran secuencialmente y sin solapamientos, la suma sí sería la duración de la fase bajo el modelo idealizado. La interpretación depende del modelo de ejecución.

### 7. ¿Qué mide la ocupación temporal del ejemplo y cuánto vale con épocas fijas?

Mide la proporción del tiempo disponible en tres recursos dedicados que se dedica a entrenar, suponiendo que el resto es espera. Es $35/(3\cdot20)=7/12\approx58{,}33\%$. No mide automáticamente el porcentaje de uso físico de una GPU, energía ni FLOPs.

### 8. ¿Una estrategia con rondas de 12 s es siempre más eficiente que otra con rondas de 22 s?

No. Si la segunda alcanza el objetivo en 20 rondas tarda 440 s. La primera, si necesita 35 rondas, tarda 420 s y mejora el tiempo; si necesita 40 tarda 480 s y lo empeora. La comparación debe usar una misma meta de calidad y unos costes comparables.

### 9. ¿Qué diferencia hay entre tiempo de pared, tiempo de CPU y tiempo virtual?

El primero es duración transcurrida observable; el segundo contabiliza ejecución de CPU; el tercero se calcula según las reglas de un simulador. Una simulación virtual de 20 s no demuestra que un despliegue real tarde 20 s. Los informes deben indicar qué tiempo utilizan.

### 10. ¿Por qué los stragglers y el trabajo desigual son relevantes para este TFG?

Esperar a todos con trabajo fijo puede desperdiciar capacidad de los clientes rápidos. Permitir trabajo desigual puede reducir ese tiempo, pero también modificar las contribuciones locales a la agregación y afectar al objetivo optimizado. Es necesario evaluar conjuntamente calidad, rondas, tiempo y trabajo, controlando los datos y la participación. No se puede afirmar superioridad sin experimentos o pruebas bajo supuestos explícitos.

## 10. Notación y referencias

| Símbolo | Significado |
|---|---|
| $t$ | Índice de ronda; empieza en 0 en las fórmulas de tiempo acumulado. |
| $k,h$ | Índices de clientes. |
| $S_t$ | Clientes seleccionados en la ronda. |
| $A_t$ | Clientes cuyos resultados se aceptan. |
| $n_k$ | Número de ejemplos locales. |
| $B_k,E_k$ | Tamaño de minibatch y épocas locales completas, respectivamente. |
| $\tau_k^t$ | Número de pasos locales, entero no negativo. |
| $v_k^t$ | Velocidad idealizada positiva, pasos/s. |
| $D$ | Presupuesto temporal local no negativo, en segundos. |
| $T_{k,\mathrm{loc}}^t$ | Tiempo de entrenamiento local. |
| $d_k^t,u_k^t$ | Duraciones de descarga y subida. |
| $L_k$ | Número de pasos por época, conservando la notación del día 2. |
| $\Lambda_k^t$ | Latencia total del cliente en el modelo ampliado. |
| $T_{\mathrm{srv}}^t$ | Coste de servidor no solapado. |
| $T_{\mathrm{ronda}}^t$ | Duración de ronda. |
| $W_k^t,U^t$ | Espera y ocupación temporal idealizada. |
| $R,R_\star$ | $R\in\mathbb Z_{\geq0}$ cuenta las rondas completadas; $R_\star$ es el primer número de rondas que alcanza el objetivo, definido solo si existe al menos uno. |
| $T_{\mathrm{acum}}(R)$ | Tiempo acumulado tras R rondas. |
| $A(w^R),A_\star$ | Accuracy evaluada y umbral prefijado. |
| $q_k^t$ | Peso de agregación del cliente. |

Referencias ya incorporadas a Zotero y `references/references.bib`:

- Luzón et al. (2024). *A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends*. DOI: 10.1109/JAS.2024.124215. Clave: `luzonTutorialFederatedLearning2024`. Sección V, pp. 831–833, fuente principal de esta jornada.
- Yang et al. (2019). *Federated Learning*. DOI: 10.2200/S00960ED2V01Y201910AIM043. ISBN electrónico corregido: 9781681736983. Clave: `2019YangFederated`. Sección 4.3.2, continuidad del día 2.
- McMahan et al. (2017). *Communication-Efficient Learning of Deep Networks from Decentralized Data*. Clave: `pmlr-v54-mcmahan17a`. Referencia de continuidad.
- Karimireddy et al. (2020). *SCAFFOLD: Stochastic Controlled Averaging for Federated Learning*. Clave: `pmlr-v119-karimireddy20a`. Lectura introductoria anterior.
- Wang et al. (2020). *Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization*. Clave: `NEURIPS2020_564127c0`. Lectura introductoria anterior.

No se han añadido referencias nuevas ni se han elegido algoritmos definitivos. Los ejemplos son modelos idealizados, sin ejecución experimental en dispositivos reales.
