# Semana 2 — Día 2: Entrenamiento local y heterogeneidad computacional

**Fase:** Fundamentos\
**Fecha prevista en la planificación:** 01/12/2026\
**Tema del TFG:** Aprendizaje federado síncrono con heterogeneidad computacional y cantidades desiguales de entrenamiento local.

## 1. Objetivo y fuentes de referencia

En la jornada anterior se definieron las funciones objetivo local y global del aprendizaje federado. En esta jornada se estudia el procedimiento mediante el cual los clientes intentan minimizar sus funciones objetivo locales antes de que el servidor agregue sus contribuciones. El propósito es distinguir las unidades de entrenamiento, cuantificar el trabajo local y comprender por qué diferentes capacidades computacionales pueden dar lugar a tiempos de ejecución distintos o a cantidades desiguales de entrenamiento.

Las fuentes principales son:

- Luzón et al. (2024), sección III-A, apartado *Local Training*, p. 827 (p. 4 del PDF): flujo de entrenamiento y posibilidad de emplear hiperparámetros distintos entre clientes.
- Luzón et al. (2024), sección V-d, *Training and Evaluation Strategy*, p. 832 (p. 9 del PDF): número de rondas, participación parcial de clientes, optimizador y evaluación.
- Yang et al. (2019), sección 4.3.2, *The FedAvg Algorithm*, pp. 58–60 (pp. 78–80 del PDF), algoritmo 4.1 en p. 59 y cálculo de actualizaciones locales en p. 60: selección de participantes, bucles de épocas y minibatches, actualizaciones locales y agregación.

La notación adapta la de estas fuentes a los apuntes del día anterior. Las fórmulas con redondeo, los modelos temporales y los ejercicios numéricos desarrollados a continuación son elaboraciones didácticas bajo supuestos explícitos, no resultados experimentales extraídos de las publicaciones. El estudio detallado de FedAvg y de algoritmos alternativos se reserva para la fase de revisión bibliográfica.

Según la verificación externa comunicada por el usuario, ChatGPT ha comprobado directamente el PDF original de Yang et al. (2019): sección 4.3.2, pp. 58–60; algoritmo 4.1, p. 59; y cálculo de actualizaciones locales, p. 60. Esta atribución identifica la procedencia de la comprobación bibliográfica.

## 2. Muestreo y selección de clientes

### 2.1. Participación completa y parcial

En una arquitectura cliente-servidor federada, el servidor dispone de un modelo global y coordina sucesivas rondas de aprendizaje. No es necesario que todos los clientes existentes participen en todas las rondas. Algunos pueden estar desconectados, disponer de recursos limitados o simplemente no haber sido seleccionados por el servidor.

Sea $K$ el número total de clientes, identificados por los índices $1,\ldots,K$. Se denota mediante $S_t$ el conjunto de clientes seleccionados en la ronda $t$:

$$
S_t\subseteq\{1,\ldots,K\},\qquad m_t=|S_t|.
$$

En las expresiones que normalizan los pesos de agregación o calculan máximos sobre los participantes se exige $S_t\neq\varnothing$, es decir, $m_t\geq1$.

La participación es completa si $S_t=\{1,\ldots,K\}$ y parcial si $m_t<K$. Si todos los clientes son elegibles y se desea seleccionar una fracción $C\in(0,1]$, una convención posible es:

$$
m=\max\{1,\lfloor CK\rfloor\}.
$$

El operador $\lfloor\cdot\rfloor$ redondea hacia abajo. El máximo con 1 evita seleccionar cero clientes. Esta es una convención concreta de redondeo para estos apuntes; otras implementaciones pueden utilizar reglas distintas. El tamaño del conjunto no determina por sí solo qué clientes lo componen.

**Ejemplo.** Si existen diez clientes y $C=0{,}4$, entonces $m=\max\{1,\lfloor0{,}4\cdot10\rfloor\}=4$. En la primera ronda podrían seleccionarse los clientes 1, 3, 6 y 8; en la segunda, los clientes 2, 3, 5 y 9. Un cliente puede participar en varias rondas consecutivas y otro puede quedar fuera de varias rondas. Si la selección es uniforme sin reemplazo dentro de cada ronda, cada cliente tiene probabilidad $m/K=0{,}4$ de ser seleccionado en esa ronda. La selección puede ser aleatoria o responder a una política determinada.

Con siete clientes y $C=0{,}4$, el producto es 2,8; con la convención anterior se seleccionan dos clientes. En ese caso, la fracción efectiva es $2/7\approx0{,}286$, no exactamente el 40 %.

### 2.2. Relación con el objetivo global y la agregación

Como se estableció en el día 1, para un objetivo ponderado por muestras:

$$
F(w)=\sum_{k=1}^{K}p_k F_k(w),\qquad p_k=\frac{n_k}{N},\qquad N=\sum_{k=1}^{K}n_k.
$$

Esta función incluye los datos de todos los clientes, aunque en una ronda concreta solo participe una parte de ellos. En una media de modelos ponderada por las muestras de los participantes, suponiendo que todos los seleccionados devuelven su resultado, los pesos de agregación de la ronda serían:

$$
q_k^t=\frac{n_k}{\sum_{h\in S_t}n_h},\qquad k\in S_t,
\qquad \sum_{k\in S_t}q_k^t=1.
$$

No deben confundirse $q_k^t$, que depende de quién participa en la ronda, y $p_k$, que define el objetivo global. Con participación completa coinciden. Con participación parcial, esta normalización no garantiza por sí sola que la actualización agregada sea un estimador insesgado del gradiente global.

**Ejemplo.** Tres clientes tienen 100, 200 y 300 muestras. Sus pesos globales son $1/6$, $1/3$ y $1/2$. Si solo participan los clientes 1 y 2, sus pesos de agregación son $100/300=1/3$ y $200/300=2/3$. El tercero no contribuye a esa agregación, pero sigue formando parte del objetivo global.

Para los primeros experimentos del TFG, la participación completa podría ser un control útil que permita aislar el efecto del trabajo local desigual sin introducir variabilidad por selección de clientes. Se trata de una posibilidad metodológica pendiente de validación, no de una decisión experimental cerrada.

## 3. Formulación matemática del entrenamiento local

### 3.1. Pérdida local y gradiente

El cliente $k$ dispone de un conjunto de datos $D_k$ con $n_k\in\mathbb Z_{>0}$ muestras. En particular, todos los clientes participantes tienen un número entero estrictamente positivo de muestras. Su función objetivo local es:

$$
F_k(w)=\frac{1}{n_k}\sum_{j=1}^{n_k}\ell(w;x_{k,j},y_{k,j}).
$$

La función de pérdida individual $\ell$ cuantifica el error sobre una muestra. El gradiente $\nabla F_k(w)$, cuando existe, es un vector de derivadas parciales respecto a los parámetros del modelo. Indica la dirección de mayor crecimiento local de la función; por ello, el descenso por gradiente se desplaza en la dirección opuesta. Un paso con una tasa de aprendizaje adecuada puede reducir la pérdida, pero no se garantiza que cualquier paso la reduzca, especialmente cuando el gradiente se estima con un minibatch o la tasa de aprendizaje es demasiado alta.

Calcular el gradiente sobre todas las muestras en cada actualización puede ser costoso. En SGD con minibatches se utiliza un subconjunto de los datos. Sea $\mathcal B_{k,s}^t$ el conjunto de índices de las muestras utilizadas por el cliente $k$ en el paso $s$ de la ronda $t$. El gradiente medio del minibatch es:

$$
g_{k,s}^t=\frac{1}{|\mathcal B_{k,s}^t|}
\sum_{j\in\mathcal B_{k,s}^t}\nabla_w\ell(w_{k,s}^t;x_{k,j},y_{k,j}).
$$

El denominador es el tamaño real del minibatch, que puede ser menor que el tamaño nominal en el último lote de una época. El gradiente del minibatch no tiene por qué coincidir exactamente con el gradiente de la función objetivo local completa.

Normalizar cada gradiente por el tamaño real de su minibatch y aplicar una tasa de aprendizaje constante no equivale, en general, a efectuar un único paso con el gradiente medio sobre toda la época. Si los lotes tienen tamaños distintos, sus promedios requieren ponderaciones por tamaño para obtener un promedio por muestra evaluado en un mismo modelo. Además, durante SGD los parámetros evolucionan, de modo que los gradientes de los distintos lotes se calculan generalmente en puntos diferentes. Estas diferencias no demuestran por sí solas la existencia de un sesgo global.

### 3.2. Actualización mediante SGD

Para simplificar el análisis se considera SGD sin momentum, regularización adicional ni acumulación de gradientes, con una tasa de aprendizaje común y constante $\eta>0$:

$$
w_{k,s+1}^t=w_{k,s}^t-\eta g_{k,s}^t.
$$

El índice $t$ identifica la ronda federada y $s$ identifica los pasos realizados dentro de esa ronda. No son la misma unidad de tiempo ni de entrenamiento. El estado $w_{k,s}^t$ es el modelo local después de $s$ pasos de entrenamiento en la ronda $t$; para calcular $g_{k,s}^t$ se utiliza ese estado y después se realiza la actualización que conduce a $w_{k,s+1}^t$.

Al comenzar cada ronda, los participantes reciben el mismo modelo global:

$$
w_{k,0}^t=w^t,\qquad k\in S_t.
$$

Cada cliente modifica después su propia copia del modelo. Durante ese entrenamiento, los parámetros de distintos clientes pueden tomar valores diferentes. Si el cliente $k$ realiza $\tau_k^t\in\mathbb Z_{\geq0}$ pasos, su modelo local final es:

$$
w_k^t=w_{k,\tau_k^t}^t.
$$

La actualización local (con la convención de signo del día anterior) se define como:

$$
\delta_k^t=w_k^t-w^t.
$$

Sumando las diferencias entre pasos consecutivos se obtiene:

$$
\begin{aligned}
\delta_k^t
&=\sum_{s=0}^{\tau_k^t-1}(w_{k,s+1}^t-w_{k,s}^t)\\
&=-\eta\sum_{s=0}^{\tau_k^t-1}g_{k,s}^t.
\end{aligned}
$$

Esta identidad permite observar que la actualización local depende de cuántos pasos se han realizado y de los gradientes calculados a lo largo de la trayectoria local. Los gradientes se evalúan generalmente en parámetros distintos a medida que avanza el entrenamiento. Por tanto, realizar el doble de pasos no implica necesariamente obtener una actualización del doble de magnitud.

### 3.3. Ejemplo numérico de tres pasos de SGD

Se considera un modelo de un único parámetro con valor inicial $w^t=2$ y tasa de aprendizaje $\eta=0{,}1$. Se utiliza un ejemplo simplificado en el que los gradientes escalares son 0,6, 0,4 y 0,2 en tres pasos consecutivos.

| Paso | Parámetro inicial | Gradiente | Cálculo | Parámetro resultante |
| --- | ---: | ---: | --- | ---: |
| 1 | 2,00 | 0,60 | 2,00 − 0,1 × 0,60 | 1,94 |
| 2 | 1,94 | 0,40 | 1,94 − 0,1 × 0,40 | 1,90 |
| 3 | 1,90 | 0,20 | 1,90 − 0,1 × 0,20 | 1,88 |

Si el cliente termina tras esos tres pasos, $w_k^t=1{,}88$ y $\delta_k^t=1{,}88-2=-0{,}12$. Equivalentemente, $-0{,}1(0{,}6+0{,}4+0{,}2)=-0{,}12$. El servidor puede recibir el modelo final o la diferencia respecto al modelo inicial, según el protocolo.

Los gradientes son valores hipotéticos para ilustrar la aritmética; no representan una ejecución real ni permiten inferir la precisión del modelo.

## 4. Diferencias entre muestra, minibatch, paso, época y ronda

| Concepto | Definición | Unidad que mide |
| --- | --- | --- |
| Muestra | Observación individual de entrenamiento, por ejemplo, una imagen y su etiqueta. | Datos. |
| Minibatch | Grupo de muestras utilizado para calcular un gradiente. | Muestras por lote. |
| Paso local | Una actualización de los parámetros mediante el optimizador. | Actualizaciones. |
| Época local | Un recorrido completo por el conjunto de datos local. | Recorridos de datos. |
| Ronda federada | Ciclo de selección, distribución, entrenamiento local, recepción y agregación del modelo. | Iteraciones de coordinación global. |

En el esquema convencional empleado en estos apuntes, cada minibatch se utiliza para una actualización del optimizador. Esta relación puede cambiar con técnicas como la acumulación de gradientes. Una época no es un paso y tampoco es una ronda de comunicación.

### 4.1. Ejemplo de una época

Un cliente tiene 20 muestras numeradas del 1 al 20 y utiliza minibatches de tamaño cinco. Si recorre todas las muestras sin reemplazo, puede dividirlas de la siguiente manera:

| Minibatch | Muestras | Paso del optimizador |
| --- | --- | ---: |
| 1 | 1–5 | 1 |
| 2 | 6–10 | 2 |
| 3 | 11–15 | 3 |
| 4 | 16–20 | 4 |

Después del cuarto minibatch, se han procesado las 20 muestras una vez: se ha completado **una época**, con cuatro pasos locales. Si se repite el recorrido completo, normalmente con otro orden de las muestras, se completan dos épocas y ocho pasos. Se habrán procesado 40 ejemplos contando repeticiones, pero únicamente existen 20 muestras distintas en el conjunto de datos.

### 4.2. Ejemplo de una ronda

Si un cliente ejecuta tres épocas de cuatro pasos antes de enviar su modelo al servidor, realiza 12 pasos locales durante una sola ronda. Otro cliente seleccionado en esa misma ronda podría realizar únicamente una época. La ronda termina cuando se cumple la condición de agregación del protocolo síncrono. En el modelo básico considerado, dicha condición es recibir todas las actualizaciones esperadas.

Un cliente no necesita comunicarse con el servidor después de cada minibatch ni después de cada época. El entrenamiento puede acumular múltiples actualizaciones locales antes de una comunicación global.

## 5. Cálculo del número de pasos locales

### 5.1. Épocas completas con último minibatch incluido

Sea $B_k\in\mathbb Z_{>0}$ el tamaño nominal del minibatch y $E_k\in\mathbb Z_{\geq0}$ el número de épocas completas realizadas por el cliente en una ronda. El número de pasos $\tau_k$ también pertenece a $\mathbb Z_{\geq0}$. Se supone que cada época recorre las $n_k$ muestras sin reemplazo, incluyendo el último lote incompleto si existe, y que se ejecuta un paso del optimizador por lote.

El esquema de entrenamiento por épocas y minibatches y el cálculo de actualizaciones locales se apoyan en el algoritmo 4.1 y la explicación de Yang et al. (2019, pp. 59–60). Las expresiones con techo de este apartado y con suelo del apartado 5.2 son extensiones didácticas para precisar la inclusión o el descarte del último minibatch incompleto; no son transcripciones literales de las fórmulas originales del libro.

El número de minibatches y pasos por época es:

$$
L_k=\left\lceil\frac{n_k}{B_k}\right\rceil.
$$

El símbolo $\lceil\cdot\rceil$ redondea hacia arriba. El número total de pasos en la ronda es:

$$
\boxed{\tau_k=E_k\left\lceil\frac{n_k}{B_k}\right\rceil.}
$$

Se omite temporalmente el superíndice $t$ porque el cálculo corresponde a una ronda concreta. Si los valores cambian entre rondas, se debe utilizar la notación $E_k^t$, $B_k^t$ y $\tau_k^t$.

**Ejemplo con división exacta.** Un cliente tiene 640 muestras, minibatches de 32 y tres épocas. Cada época requiere $640/32=20$ pasos. Las tres épocas requieren $3\cdot20=60$ pasos y procesan $3\cdot640=1920$ muestras contando repeticiones.

**Ejemplo con división no exacta.** Un cliente tiene 1000 muestras y minibatches de 32. Como $31\cdot32=992$, quedan ocho muestras. Se necesitan 31 minibatches completos y uno de ocho muestras: 32 pasos por época. Con tres épocas, realiza 96 pasos y procesa 3000 ejemplos contando repeticiones. No se procesan $96\cdot32=3072$ ejemplos, porque tres minibatches son incompletos.

### 5.2. Descartar el último lote incompleto

Si se configura el cargador de datos para descartar el último minibatch incompleto (*drop_last*), el número de pasos viene dado por:

$$
\tau_k=E_k\left\lfloor\frac{n_k}{B_k}\right\rfloor.
$$

Con 1000 muestras, batch de 32 y tres recorridos configurados, se realizan $3\cdot31=93$ pasos y se procesan $93\cdot32=2976$ ejemplos contando repeticiones. Quedan ocho muestras sin procesar en cada recorrido, aunque no necesariamente son las mismas si se barajan los datos. En este caso, el término época se refiere a una iteración del cargador, no a un recorrido que utilice necesariamente todas las muestras. Si $n_k<B_k$, descartar el último lote puede producir cero pasos; tal configuración debe evitarse o tratarse explícitamente.

### 5.3. Caso adicional: 700 muestras y minibatches de 128

Como $5\cdot128=640$, quedan 60 muestras. Si se incluye el último lote, cada época contiene seis pasos (cinco lotes completos y uno parcial). En diez épocas se realizan 60 pasos y se procesan 7000 ejemplos. Si se descarta el lote parcial, se realizan 50 pasos y se procesan 6400 ejemplos.

La diferencia entre ambas configuraciones demuestra que el número de pasos no basta para conocer exactamente la cantidad de ejemplos procesados cuando existen minibatches incompletos.

## 6. Capacidad computacional y trabajo local desigual

Es necesario distinguir las siguientes propiedades del sistema:

- **Heterogeneidad estadística:** diferencias entre las distribuciones de datos de los clientes, que pueden producir funciones objetivo locales diferentes. Tener el mismo número de muestras no implica que los datos sean IID.
- **Heterogeneidad computacional:** diferencias en los recursos o rendimiento de los dispositivos, tales como CPU, GPU, memoria disponible o velocidad efectiva de entrenamiento.
- **Heterogeneidad de comunicación:** diferencias en latencia, ancho de banda o disponibilidad de las conexiones.
- **Trabajo local desigual:** diferencias en la cantidad de entrenamiento realizado durante una ronda, medida, por ejemplo, mediante el número de pasos del optimizador o los ejemplos procesados.

No son conceptos equivalentes. Dos dispositivos con diferente potencia pueden realizar exactamente el mismo número de pasos, aunque necesiten tiempos distintos. Asimismo, dos dispositivos idénticos pueden realizar cantidades diferentes de entrenamiento si tienen distinto número de muestras, distintos tamaños de minibatch o distinto número de épocas configuradas.

| Escenario | Diferencia de velocidad | Diferencia de pasos | Explicación |
| --- | --- | --- | --- |
| Mismos datos en cantidad, batch y épocas; hardware distinto | Sí | No | El trabajo se mantiene fijo y cambia su duración. |
| Mismo hardware y batch, distintos tamaños de conjuntos locales | No necesariamente | Sí, si cambia el número de lotes | Una época puede requerir más pasos en un cliente. |
| Mismo número de datos, hardware y batch, distintas épocas | No necesariamente | Sí | Se establece un presupuesto de trabajo diferente. |
| Mismo tiempo de entrenamiento, velocidades distintas | Sí | Puede haberla | Los clientes rápidos pueden completar más pasos. |

Por ejemplo, con una época y batch 32, un cliente de 320 muestras realiza 10 pasos, mientras que otro de 640 realiza 20. La diferencia se origina en el tamaño del conjunto de datos, aunque ambos equipos tengan la misma velocidad. Para aislar experimentalmente la heterogeneidad computacional conviene controlar estos factores.

### 6.1. Dos modelos simplificados de presupuesto local

Sea $v_k>0$ la velocidad efectiva de entrenamiento del cliente $k$, expresada en pasos por segundo. Se supone que es constante, que todos empiezan simultáneamente y que se omiten comunicación, agregación y otros costes. Si se prescribe un número fijo de pasos:

$$
T_k=\frac{\tau_k}{v_k}.
$$

La unidad es pasos divididos por pasos/segundo, es decir, segundos. En una ronda síncrona que espera a todos los participantes:

$$
T_{\mathrm{ronda}}=\max_{k\in S_t}T_k.
$$

El tiempo de espera idealizado de un cliente que acaba antes es $W_k=T_{\mathrm{ronda}}-T_k$.

Si, en cambio, se asigna un presupuesto temporal común $T>0$ y solo se contabilizan pasos completados, la cantidad de trabajo es:

$$
\tau_k=\lfloor v_kT\rfloor.
$$

En esta expresión el producto tiene unidades de pasos. Los redondeos son necesarios porque no se contabiliza una fracción de una actualización como un paso completo. Se supone que hay datos disponibles para seguir realizando recorridos y que no existe un límite adicional de épocas. Si ningún paso cabe en el presupuesto de un cliente, este caso debe recibir un tratamiento específico.

Estas fórmulas constituyen un modelo temporal idealizado, no mediciones de hardware. Las velocidades reales pueden variar entre pasos; el tamaño del minibatch, la arquitectura del modelo y las comunicaciones influyen en el coste. Los pasos locales son un indicador de trabajo especialmente útil cuando el resto de las condiciones se mantienen controladas, pero no constituyen por sí solos una medida universal de FLOPs, energía o tiempo físico.

## 7. Ejercicio práctico: tres clientes con capacidades computacionales distintas

### 7.1. Planteamiento y variables controladas

Se consideran tres clientes que participan simultáneamente en una ronda síncrona. Todos disponen de 320 muestras de entrenamiento, utilizan minibatches de 32 muestras, reciben el mismo modelo inicial y ejecutan una actualización SGD por minibatch. Se mantienen constantes el modelo, el optimizador y la tasa de aprendizaje. Las velocidades de entrenamiento son hipotéticas:

| Cliente | Perfil | Muestras locales | Tamaño del minibatch | Velocidad |
| --- | --- | ---: | ---: | ---: |
| A | Lento | 320 | 32 | 1 paso/s |
| B | Intermedio | 320 | 32 | 2 pasos/s |
| C | Rápido | 320 | 32 | 4 pasos/s |

Se supone que no se pierde ningún minibatch ni se interrumpe una actualización. Para aislar la heterogeneidad computacional en una eventual simulación, podría utilizarse una partición IID; la igualdad de tamaños no basta para asegurar esa propiedad. El ejemplo temporal no requiere hacer ninguna hipótesis concreta sobre la distribución estadística de las muestras.

En cada cliente, una época requiere:

$$
L=\frac{320}{32}=10\ \text{pasos por época}.
$$

¿Por qué diez? Porque cada paso utiliza un grupo de 32 muestras y hacen falta diez grupos para recorrer las 320 muestras: $10\cdot32=320$. Al completar el décimo paso se termina la primera época. Al completar el vigésimo, se termina la segunda; al completar el trigésimo, la tercera; y al completar el cuadragésimo, la cuarta.

### 7.2. Escenario A: presupuesto temporal fijo de diez segundos

Todos los clientes disponen de $T=10$ segundos para entrenar. El servidor espera hasta que finalice el presupuesto y recibe las actualizaciones correspondientes. La cantidad de pasos de cada cliente es $\tau_k=\lfloor v_kT\rfloor$.

**Cliente A — lento**

- Velocidad: un paso por segundo, equivalente a un segundo por paso.
- En diez segundos realiza $1\cdot10=10$ pasos.
- Como cada época necesita diez pasos, realiza $10/10=1$ época completa.
- Procesa $10\cdot32=320$ ejemplos: recorre una vez sus 320 muestras.

**Cliente B — intermedio**

- Velocidad: dos pasos por segundo, equivalente a 0,5 segundos por paso.
- En diez segundos realiza $2\cdot10=20$ pasos.
- La primera época termina en el segundo 5, porque diez pasos a dos pasos por segundo requieren cinco segundos.
- En los cinco segundos restantes completa otros diez pasos, es decir, la segunda época.
- Realiza $20/10=2$ épocas y procesa $20\cdot32=640$ ejemplos. No posee 640 muestras distintas: utiliza dos veces su conjunto de 320 muestras.

**Cliente C — rápido**

- Velocidad: cuatro pasos por segundo, equivalente a 0,25 segundos por paso.
- En diez segundos realiza $4\cdot10=40$ pasos.
- Una época requiere $10/4=2{,}5$ segundos. Las cuatro épocas finalizan en los instantes 2,5; 5; 7,5 y 10 segundos, respectivamente.
- Realiza $40/10=4$ épocas y procesa $40\cdot32=1280$ ejemplos. Son cuatro recorridos de las mismas 320 muestras locales, no 1280 muestras distintas.

| Cliente | Segundos por paso | Segundos por época | Pasos realizados | Épocas completas | Ejemplos procesados |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 1 | 10 | 10 | 1 | 320 |
| B | 0,5 | 5 | 20 | 2 | 640 |
| C | 0,25 | 2,5 | 40 | 4 | 1280 |
| **Total** | — | — | **70** | **7 (suma de épocas locales)** | **2240** |

Representación temporal simplificada (cada bloque `E` representa una época completa; su anchura es proporcional a su duración):

```text
Tiempo (s)   0         2,5        5         7,5       10
             |----------|----------|----------|----------|
Cliente A    [                    E1                    ]
Cliente B    [         E1          ][         E2        ]
Cliente C    [   E1    ][   E2     ][   E3     ][   E4   ]
                                                         ↑
                                                    Agregación
```

El sistema posee $N=320+320+320=960$ muestras locales en total (suponiendo que se contabilizan por separado). Durante el entrenamiento se procesan 2240 ejemplos contando repeticiones. No debe confundirse el número de muestras almacenadas con el número de veces que se utilizan.

La fracción del total de pasos realizada por cada cliente es:

$$
\frac{10}{70}=\frac17,\qquad
\frac{20}{70}=\frac27,\qquad
\frac{40}{70}=\frac47.
$$

Sin embargo, los tres tienen el mismo peso en la función objetivo global, $p_A=p_B=p_C=1/3$, porque poseen el mismo número de muestras. La proporción de trabajo realizado no equivale automáticamente al peso deseado en el objetivo.

### 7.3. Escenario B: dos épocas fijas para todos los clientes

Ahora se elimina el límite común de diez segundos y se exige que cada participante complete dos épocas antes de la agregación. Como una época requiere diez pasos, todos realizan:

$$
\tau_k=2\cdot10=20\ \text{pasos}.
$$

El número de ejemplos procesados por cada cliente es $20\cdot32=640$. Los tiempos individuales se calculan dividiendo los pasos entre la velocidad:

$$
T_A=\frac{20}{1}=20\ \text{s},\qquad
T_B=\frac{20}{2}=10\ \text{s},\qquad
T_C=\frac{20}{4}=5\ \text{s}.
$$

El servidor debe esperar al cliente A, que termina el último, antes de agregar los tres resultados. Por tanto, la duración de la fase síncrona idealizada es 20 segundos.

| Cliente | Pasos | Épocas | Ejemplos procesados | Tiempo de entrenamiento | Espera hasta la agregación |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 20 | 2 | 640 | 20 s | 0 s |
| B | 20 | 2 | 640 | 10 s | 10 s |
| C | 20 | 2 | 640 | 5 s | 15 s |
| **Total** | **60** | **6 (suma de épocas locales)** | **1920** | **35 s acumulados** | **25 s acumulados** |

Los 35 segundos acumulados de entrenamiento no son la duración de la ronda: los clientes trabajan en paralelo. La ronda dura 20 segundos bajo los supuestos indicados. Del mismo modo, los 25 segundos acumulados de espera son la suma de esperas individuales, no un retraso adicional de 25 segundos para el servidor.

```text
Tiempo (s)   0          5         10         15         20
             |----------|----------|----------|----------|
Cliente A    [         E1          ][         E2        ]
Cliente B    [   E1    ][   E2     ][      Espera       ]
Cliente C    [E1 ][E2  ][            Espera             ]
                                                         ↑
                                                    Agregación
```

Este escenario ilustra el problema de los *stragglers* o participantes rezagados en un protocolo síncrono: un cliente con menor velocidad puede condicionar la duración de la ronda, aunque todos realicen la misma cantidad de trabajo. El término no implica necesariamente que el cliente haya fallado o esté desconectado.

### 7.4. Comparación de los dos escenarios

| Magnitud | Escenario A: tiempo fijo | Escenario B: épocas fijas |
| --- | ---: | ---: |
| Pasos del cliente A | 10 | 20 |
| Pasos del cliente B | 20 | 20 |
| Pasos del cliente C | 40 | 20 |
| Total de pasos | 70 | 60 |
| Total de ejemplos procesados | 2240 | 1920 |
| Suma de épocas locales | 7 | 6 |
| Recorridos globales equivalentes por ejemplos procesados | $7/3\approx2{,}3333$ | 2 |
| Duración idealizada de la ronda | 10 s | 20 s |
| Tiempo acumulado de espera | 0 s | 25 s |
| Pasos totales por segundo de ronda | 7 | 3 |
| Trabajo local desigual | Sí | No |

Los totales de 7 y 6 son sumas de épocas locales sobre conjuntos de datos distintos; no representan, respectivamente, siete y seis épocas sobre el conjunto global de datos. Para cuantificar recorridos globales equivalentes se divide el número total de ejemplos procesados, contando repeticiones, entre las $N=960$ muestras:

$$
\begin{aligned}
\text{Presupuesto temporal fijo:}\quad &\frac{2240}{960}=\frac{7}{3}\approx2{,}3333,\\
\text{Épocas fijas:}\quad &\frac{1920}{960}=2.
\end{aligned}
$$

Esta equivalencia cuantitativa no implica por sí sola que todas las muestras hayan sido procesadas el mismo número de veces. En el escenario A, cada muestra del cliente A se utiliza una vez, cada muestra del B dos veces y cada muestra del C cuatro veces. En el escenario B sí se utilizan todas dos veces, debido a los recorridos completos prescritos, no únicamente al valor del cociente.

En este ejemplo, el tiempo fijo reduce la duración idealizada de la ronda en un 50 % respecto a las épocas fijas: $(20-10)/20=0{,}5$. También aumenta el total de pasos en $ (70-60)/60\approx16{,}67\,\%$. Estos porcentajes describen exclusivamente las magnitudes del ejemplo. Los presupuestos de trabajo y de tiempo no son equivalentes entre ambos escenarios. No constituyen una estimación del rendimiento de un algoritmo real, una comparación experimental controlada ni una demostración de que el tiempo fijo produzca mayor precisión.

Una ronda más corta puede exigir más rondas para alcanzar un determinado nivel de pérdida o precisión. Por ejemplo, si hipotéticamente la estrategia de tiempo fijo necesitara 50 rondas de diez segundos para alcanzar un objetivo y la de épocas fijas necesitara 20 rondas de veinte segundos, sus tiempos acumulados serían 500 y 400 segundos, respectivamente. En ese caso, la estrategia de rondas más cortas sería más lenta en alcanzar el objetivo. Son cifras ilustrativas, no predicciones de convergencia.

### 7.5. ¿Qué sucede si no se completan épocas enteras?

Supongamos que el cliente B, que ejecuta dos pasos por segundo, dispone de siete segundos. Completa $2\cdot7=14$ pasos. Como cada época requiere diez pasos, completa una época y cuatro minibatches adicionales de la siguiente. En este caso ha realizado 1,4 épocas equivalentes en términos de pasos, y ha procesado $14\cdot32=448$ ejemplos contando repeticiones.

No deben confundirse las épocas completas (una) y los recorridos equivalentes (1,4). En general, si una época tiene $L_k>0$ pasos y se recorren los minibatches secuencialmente dentro de cada época, podemos escribir:

$$
\tau_k=a_k L_k+r_k,\qquad
 a_k=\left\lfloor\frac{\tau_k}{L_k}\right\rfloor,\qquad
 r_k=\tau_k\bmod L_k,
$$

con $0\leq r_k<L_k$. Aquí $a_k$ es el número de épocas completas y $r_k$ el número de pasos de la época siguiente. Si todos los minibatches tienen el mismo tamaño y cubren íntegramente los datos, la fracción $r_k/L_k$ coincide con la proporción de muestras recorridas en esa época. Con minibatches de tamaños distintos, la fracción de pasos no equivale necesariamente a la fracción de ejemplos procesados.

## 8. Relación con el problema científico del TFG

El objetivo provisional del TFG es estudiar la agregación en aprendizaje federado síncrono cuando los clientes realizan cantidades desiguales de entrenamiento local debido a diferencias en sus recursos computacionales o a la política de asignación del trabajo.

La identidad obtenida en el apartado 3 permite conectar ese problema con el algoritmo de agregación. Si se emplea una media ponderada por muestras sobre todos los participantes que devuelven su resultado, entonces:

$$
\begin{aligned}
w^{t+1}
&=\sum_{k\in S_t}q_k^t w_k^t\\
&=w^t+\sum_{k\in S_t}q_k^t\delta_k^t\\
&=w^t-\eta\sum_{k\in S_t}q_k^t
\sum_{s=0}^{\tau_k^t-1}g_{k,s}^t.
\end{aligned}
$$

La segunda igualdad se debe a que los pesos suman uno; la tercera se obtiene bajo los supuestos de SGD sin momentum y tasa de aprendizaje común constante. La expresión muestra que el número de gradientes acumulados puede variar entre clientes aunque los pesos de agregación sean iguales.

Como ilustración estrictamente simplificada, supongamos que todos los clientes del ejemplo temporal producen el mismo gradiente escalar constante $g=0{,}01$ en todos sus pasos, con $\eta=0{,}1$ y $w^t=2$. Este supuesto artificial permite separar el efecto del número de pasos del efecto de la trayectoria de optimización.

| Cliente | Pasos | Actualización $\delta_k^t=-\eta\tau_k^t g$ | Modelo final |
| --- | ---: | ---: | ---: |
| A | 10 | −0,010 | 1,990 |
| B | 20 | −0,020 | 1,980 |
| C | 40 | −0,040 | 1,960 |

Con pesos iguales de $1/3$, la actualización agregada es $(-0{,}010-0{,}020-0{,}040)/3=-0{,}023\overline{3}$ y el modelo global resultante es aproximadamente 1,97667. El cliente rápido aporta una actualización de mayor magnitud pese a tener el mismo peso explícito que los demás.

En el entrenamiento real, los gradientes pueden variar de dirección y magnitud, cancelarse parcialmente o cambiar conforme se actualizan los parámetros. El ejemplo no demuestra que el cliente con más pasos domine siempre la agregación ni que exista necesariamente un sesgo hacia un objetivo diferente. Tampoco establece que ponderar por pasos o normalizar actualizaciones sea una solución adecuada en todos los escenarios. Estas cuestiones requerirán estudio bibliográfico y validación experimental posterior.

Las principales preguntas que se desprenden de los fundamentos de hoy son: cómo afecta la desigualdad de pasos locales a la dirección de la actualización global; qué métricas permiten comparar métodos con diferente cantidad de trabajo; y cómo equilibrar la duración de las rondas con la calidad del modelo obtenido. Una evaluación futura debería distinguir, como mínimo, número de rondas, pasos locales, ejemplos procesados, pérdida, precisión (cuando corresponda) y tiempo hasta un objetivo de calidad. El tiempo virtual de una simulación deberá identificarse como tal y no confundirse con el tiempo de ejecución medido en hardware real.

## 9. Notación matemática

La siguiente tabla conserva la notación del día 1 y añade las variables necesarias para el entrenamiento local. Los símbolos temporales sin superíndice se refieren a una ronda concreta.

| Símbolo | Definición |
| --- | --- |
| $K$ | Número total de clientes. |
| $k$ | Índice del cliente. |
| $t$ | Índice de la ronda federada. |
| $s$ | Índice del paso local, comenzando en cero en las ecuaciones de SGD. |
| $j$ | Índice de una muestra local. |
| $h$ | Índice auxiliar de cliente en el denominador de los pesos de agregación. |
| $C$ | Fracción nominal de clientes seleccionados. |
| $S_t$ | Conjunto de participantes seleccionados en la ronda $t$; no vacío en las normalizaciones y los máximos sobre participantes. |
| $m_t$ | Cardinalidad del conjunto $S_t$. |
| $D_k$ | Conjunto de datos local. |
| $n_k$ | Número de muestras del cliente $k$; $n_k\in\mathbb Z_{>0}$ para los participantes. |
| $N$ | Número total de muestras de todos los clientes. |
| $w\in\mathbb R^d$ | Vector de parámetros del modelo, de dimensión $d$. |
| $w^t$ | Modelo global al comienzo de la ronda $t$. |
| $w_{k,s}^t$ | Modelo local después de $s$ pasos de entrenamiento en la ronda $t$. |
| $w_k^t$ | Modelo local final de la ronda $t$. |
| $w^{t+1}$ | Modelo global después de la agregación. |
| $\delta_k^t$ | Actualización local $w_k^t-w^t$. |
| $F_k(w)$ | Función objetivo local. |
| $F(w)$ | Función objetivo global. |
| $\ell(w;x,y)$ | Pérdida sobre una muestra. |
| $p_k$ | Peso global por número de muestras. |
| $q_k^t$ | Peso normalizado de agregación sobre los participantes de la ronda. |
| $\eta$ | Tasa de aprendizaje. |
| $\mathcal B_{k,s}^t$ | Conjunto de índices del minibatch utilizado en un paso local. |
| $g_{k,s}^t$ | Gradiente medio del minibatch correspondiente. |
| $B_k$ | Tamaño nominal del minibatch; $B_k\in\mathbb Z_{>0}$. |
| $L_k$ | Número de pasos por época según el cargador de datos. |
| $E_k$ | Número de épocas locales completas configuradas o realizadas, según el contexto; $E_k\in\mathbb Z_{\geq0}$. |
| $\tau_k^t$ | Número de pasos de optimización local realizados en la ronda $t$; $\tau_k^t\in\mathbb Z_{\geq0}$ (se escribe $\tau_k$ al omitir la ronda). |
| $v_k$ | Velocidad efectiva idealizada (pasos por segundo). |
| $T$ | Presupuesto temporal de entrenamiento común (segundos). |
| $T_k$ | Tiempo de entrenamiento del cliente $k$ (segundos). |
| $T_{\mathrm{ronda}}$ | Duración idealizada de la ronda (segundos). |
| $W_k$ | Tiempo de espera idealizado del cliente $k$ hasta la agregación. |

## 10. Referencias bibliográficas

- Luzón, M. V., Rodríguez-Barroso, N., Argente-Garrido, A., Jiménez-López, D., Moyano, J. M., Del Ser, J., Ding, W. y Herrera, F. (2024). A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends. *IEEE/CAA Journal of Automatica Sinica*, 11(4), 824–850. DOI: [10.1109/JAS.2024.124215](https://doi.org/10.1109/JAS.2024.124215). Secciones III-A y V-d, pp. 827 y 832. Clave BibTeX: `luzonTutorialFederatedLearning2024`.
- Yang, Q., Liu, Y., Cheng, Y., Kang, Y., Chen, T. y Yu, H. (2019). *Federated Learning*. Morgan & Claypool Publishers. DOI de la edición consultada: [10.2200/S00960ED2V01Y201910AIM043](https://doi.org/10.2200/S00960ED2V01Y201910AIM043). ISBN electrónico: 9781681736983 (identificador corregido en el día 1). Sección 4.3.2, pp. 58–60; algoritmo 4.1, p. 59; cálculo de actualizaciones locales, p. 60. Clave BibTeX: `2019YangFederated`.
- McMahan, B., Moore, E., Ramage, D., Hampson, S. y Agüera y Arcas, B. (2017). Communication-Efficient Learning of Deep Networks from Decentralized Data. *Proceedings of the 20th International Conference on Artificial Intelligence and Statistics*, PMLR 54, 1273–1282. [Publicación original](https://proceedings.mlr.press/v54/mcmahan17a.html). arXiv: 1602.05629. Clave BibTeX: `pmlr-v54-mcmahan17a`. Referencia contextual ya registrada en el día 1; su lectura detallada se reserva para la semana 4.

---

**Conclusión de la jornada.** El número de pasos locales y el tiempo de entrenamiento son dimensiones distintas. La heterogeneidad computacional puede manifestarse como diferencias en la duración de un trabajo idéntico o como diferencias en la cantidad de trabajo realizado dentro de un plazo común. El problema científico consiste en determinar cómo gestionar estas diferencias en un sistema federado síncrono sin deteriorar injustificadamente la optimización global. Los ejemplos anteriores justifican la necesidad de estudiar el problema, pero no establecen todavía la superioridad de ninguna estrategia de agregación.
