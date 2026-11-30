# Semana 2 — Día 1: Fundamentos matemáticos del aprendizaje federado

**Fase:** Fundamentos  
**Fecha prevista en la planificación:** 30/11/2026  
**Tema del TFG:** Aprendizaje federado síncrono con heterogeneidad computacional y cantidades desiguales de entrenamiento local.

## 1. Fuentes de referencia

- Luzón et al. (2024), *A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends*, sección II, ecuación (1), p. 826; sección III-D, p. 828, sobre las limitaciones de privacidad, y pp. 828–829 para los mecanismos adicionales de protección.
- Yang et al. (2019), *Federated Learning*, sección 4.3.1, *Federated Optimization*, ecuación (4.2), p. 56, y ecuación (4.3), p. 57.
- McMahan et al. (2017), *Communication-Efficient Learning of Deep Networks from Decentralized Data*, sección 2, para la agregación de modelos de FedAvg: desarrollo en la página 4 del PDF y algoritmo 1 en la página 5 del PDF. Estas posiciones dentro del archivo se distinguen de la paginación editorial del artículo, pp. 1273–1282.

El objetivo de estos apuntes es formalizar el proceso de aprendizaje federado, definir sus funciones objetivo local y global, y establecer una notación matemática que permita estudiar posteriormente el efecto de las diferencias en el entrenamiento local de los clientes.

## 2. Formalización del aprendizaje federado

El aprendizaje federado (FL, por sus siglas en inglés) es un paradigma de aprendizaje automático distribuido en el que varios participantes colaboran en el entrenamiento de un modelo sin necesidad de centralizar sus datos de entrenamiento. Cada cliente utiliza sus propios datos para entrenar un modelo local y comparte información derivada de dicho entrenamiento, como los parámetros del modelo o sus actualizaciones.

Entre sus principales motivaciones se encuentran la protección de los datos, las restricciones de acceso a información distribuida entre distintas entidades y los costes asociados a la transferencia de datos. Mantener los datos originales en los clientes reduce su exposición directa, aunque no garantiza por sí solo la privacidad, puesto que las actualizaciones compartidas pueden revelar información sobre los datos de entrenamiento (Luzón et al., 2024, sección III-D, p. 828). Los mecanismos adicionales de protección se describen en esa sección, pp. 828–829.

En una arquitectura cliente-servidor síncrona, el entrenamiento se organiza en rondas de comunicación. En el escenario considerado, todos los clientes seleccionados para una ronda parten de una misma versión del modelo global, realizan entrenamiento local y devuelven sus modelos o actualizaciones al servidor. Este agrega las contribuciones recibidas de los participantes previstos para la ronda, obtiene un nuevo modelo global y lo distribuye para iniciar la siguiente iteración.

Luzón et al. (2024, p. 826, ec. 1) representan este proceso mediante las siguientes expresiones, utilizando su notación original:

$$
G^t = \Delta\left(\hat{L}_1^t,\hat{L}_2^t,\ldots,\hat{L}_n^t\right)
$$

$$
L_i^{t+1} \leftarrow G^t, \qquad \forall i \in \{1,\ldots,n\}.
$$

Aquí, $n$ es el número de participantes considerados, $\hat{L}_i^t$ representa el modelo local entrenado del cliente $i$ durante la ronda $t$, $G^t$ es el modelo global obtenido tras la agregación y $\Delta$ es el operador de agregación. La segunda expresión indica que los modelos locales se actualizan con el resultado global para la siguiente ronda.

Esta formulación no impone una regla de agregación concreta. Por ello, el operador de agregación constituye un elemento central del problema de investigación del TFG.

En los apartados siguientes se utilizará una notación propia y uniforme: $w^t$ representa el modelo global al inicio de la ronda $t$, mientras que $w^{t+1}$ representa el modelo global obtenido tras dicha ronda. Por tanto, para una misma ronda, $G^t$ corresponde a $w^{t+1}$ y el modelo local entrenado $\hat{L}_i^t$ de la ecuación (1) corresponde a $w_k^t$, identificando al mismo cliente mediante los índices $i$ y $k$.

## 3. Función de pérdida y función objetivo local

Sea $K$ el número total de clientes y $D_k$ el conjunto de datos de entrenamiento del cliente $k$, con $n_k=|D_k|>0$ muestras. Para un problema de aprendizaje supervisado, el conjunto de datos puede expresarse como:

$$
D_k=\{(x_{k,j},y_{k,j})\}_{j=1}^{n_k}, \qquad k\in\{1,\ldots,K\}.
$$

Sea $w\in\mathbb{R}^d$ el vector de parámetros entrenables del modelo, donde $d$ es el número de parámetros. La función de pérdida individual $\ell(w;x_{k,j},y_{k,j})$ cuantifica el error asociado a la predicción del modelo sobre la muestra $j$ del cliente $k$.

La función objetivo local se define como la pérdida empírica media del modelo sobre las muestras de entrenamiento de dicho cliente:

$$
F_k(w)=\frac{1}{n_k}\sum_{j=1}^{n_k}\ell(w;x_{k,j},y_{k,j}).
$$

Esta definición asigna el mismo peso a cada muestra dentro del conjunto de datos local. El entrenamiento local busca reducir el valor de $F_k(w)$ mediante la actualización de los parámetros del modelo, aunque no implica alcanzar su mínimo exacto en cada ronda.

Cada cliente puede presentar una función objetivo local diferente debido a las características de sus datos. En particular, en escenarios con heterogeneidad estadística (Non-IID), los objetivos locales pueden favorecer soluciones distintas, dificultando la optimización del modelo global.

La definición anterior adapta la notación de Yang et al. (2019, p. 57, ec. 4.3).

## 4. Función objetivo global

El objetivo habitual del aprendizaje federado horizontal, bajo una ponderación uniforme por muestra y suponiendo que las observaciones se contabilizan una sola vez en la colección global, consiste en minimizar la pérdida empírica sobre el conjunto de datos distribuido entre todos los clientes.

Sea $N$ el número total de muestras de entrenamiento:

$$
N=\sum_{k=1}^{K}n_k.
$$

La función objetivo global se expresa como:

$$
F(w)=\sum_{k=1}^{K}p_kF_k(w),
\qquad p_k=\frac{n_k}{N}.
$$

Los coeficientes $p_k$ representan la proporción de muestras de cada cliente respecto al total y satisfacen:

$$
p_k>0, \qquad \sum_{k=1}^{K}p_k=1.
$$

Sustituyendo la función objetivo local en la expresión global, se obtiene:

$$
\begin{aligned}
F(w)
&=\sum_{k=1}^{K}\frac{n_k}{N}F_k(w)\\
&=\sum_{k=1}^{K}\frac{n_k}{N}\left(\frac{1}{n_k}\sum_{j=1}^{n_k}\ell(w;x_{k,j},y_{k,j})\right)\\
&=\frac{1}{N}\sum_{k=1}^{K}\sum_{j=1}^{n_k}\ell(w;x_{k,j},y_{k,j}).
\end{aligned}
$$

Esta equivalencia muestra que la ponderación por número de muestras permite expresar la pérdida media de toda la colección de entrenamiento mediante las funciones objetivo locales. La definición matemática no requiere que los datos estén físicamente reunidos en el servidor.

El problema de optimización federada queda definido como:

$$
\min_{w\in\mathbb{R}^d}F(w).
$$

Si existe un minimizador, puede denotarse mediante:

$$
w^*\in\operatorname*{arg\,min}_{w\in\mathbb{R}^d}F(w).
$$

En modelos no convexos, como muchas redes neuronales, no debe suponerse que el algoritmo alcanzará necesariamente un mínimo global.

Esta formulación sigue las ecuaciones (4.2) y (4.3) de Yang et al. (2019, pp. 56–57), adaptando sus símbolos a la notación utilizada en estos apuntes. No constituye la única función objetivo posible en aprendizaje federado, pero proporciona una referencia natural para estudiar algoritmos de agregación ponderados por muestras.

## 5. Notación matemática

| Símbolo | Definición |
| --- | --- |
| $K$ | Número total de clientes. |
| $k$ | Índice de un cliente. |
| $j$ | Índice de una muestra dentro de un cliente. |
| $D_k$ | Conjunto de datos local del cliente $k$. |
| $n_k$ | Número de muestras de entrenamiento del cliente $k$. |
| $N$ | Número total de muestras de entrenamiento. |
| $x_{k,j}$ | Variables de entrada de la muestra $j$ del cliente $k$. |
| $y_{k,j}$ | Etiqueta o valor objetivo de dicha muestra. |
| $w$ | Vector de parámetros entrenables del modelo. |
| $d$ | Dimensión del vector de parámetros. |
| $t$ | Índice de la ronda federada. |
| $w^t$ | Modelo global al comienzo de la ronda $t$. |
| $w_k^t$ | Modelo local obtenido por el cliente $k$ tras entrenar en la ronda $t$. |
| $w^{t+1}$ | Modelo global obtenido tras agregar las contribuciones de la ronda $t$. |
| $\delta_k^t$ | Actualización local del cliente $k$ respecto al modelo global inicial de la ronda $t$: $\delta_k^t=w_k^t-w^t$. |
| $\ell(w;x,y)$ | Pérdida del modelo sobre una muestra. |
| $F_k(w)$ | Función objetivo local del cliente $k$. |
| $F(w)$ | Función objetivo global. |
| $p_k$ | Peso del cliente $k$ en el objetivo global ponderado por muestras. |
| $\eta$ | Tasa de aprendizaje del optimizador. |
| $\nabla F_k(w)$ | Gradiente de la función objetivo local respecto a los parámetros. |
| $\tau_k^t$ | Número de pasos de optimización local realizados por el cliente $k$ durante la ronda $t$. |

La notación es provisional y deberá mantenerse coherente en la futura memoria y en la documentación experimental.

## 6. Ejercicio práctico: cálculo de la función objetivo global

Se considera un escenario con tres clientes. Los tamaños de sus conjuntos de datos y las pérdidas locales se muestran a continuación. Todas las pérdidas se evalúan utilizando el mismo vector de parámetros $w$ y la misma definición de pérdida por muestra.

| Cliente | Número de muestras | Pérdida local | Peso en el objetivo global |
| --- | ---: | ---: | ---: |
| 1 | 200 | 0,60 | 0,20 |
| 2 | 300 | 0,30 | 0,30 |
| 3 | 500 | 0,20 | 0,50 |
| Total | 1000 | — | 1,00 |

El número total de muestras es:

$$
N=200+300+500=1000.
$$

Los pesos asociados a cada cliente son:

$$
p_1=\frac{200}{1000}=0{,}2,\qquad
p_2=\frac{300}{1000}=0{,}3,\qquad
p_3=\frac{500}{1000}=0{,}5.
$$

La pérdida global ponderada resulta:

$$
\begin{aligned}
F(w)&=0{,}2\cdot0{,}6+0{,}3\cdot0{,}3+0{,}5\cdot0{,}2\\
&=0{,}12+0{,}09+0{,}10\\
&=0{,}31.
\end{aligned}
$$

En cambio, si se asigna el mismo peso a cada cliente, la pérdida media es:

$$
\frac{F_1(w)+F_2(w)+F_3(w)}{3}
=\frac{0{,}6+0{,}3+0{,}2}{3}
\approx0{,}3667.
$$

La diferencia se debe a que ambas expresiones representan objetivos distintos: la primera asigna el mismo peso a cada muestra y la segunda asigna el mismo peso a cada cliente. En este ejemplo, el cliente con más muestras presenta la pérdida más baja, por lo que la media ponderada por muestras es menor. Esto no significa que la ponderación por muestras produzca siempre una pérdida inferior ni que sea preferible para cualquier objetivo de investigación.

## 7. Relación con el problema de investigación del TFG

La heterogeneidad computacional se refiere a las diferencias de capacidad, disponibilidad o recursos de cómputo entre los clientes. Estas diferencias pueden traducirse en cantidades desiguales de entrenamiento local durante una misma ronda, según la política de entrenamiento utilizada. Debe distinguirse de la heterogeneidad estadística, que se refiere a las diferencias en la distribución de los datos locales.

Considérese un escenario hipotético en el que tres clientes disponen del mismo número de muestras, pero realizan diferentes números de pasos de optimización local:

| Cliente | Muestras locales ($n_k$) | Pasos locales ($\tau_k^t$) | Peso en la función objetivo ($p_k$) |
| --- | ---: | ---: | ---: |
| 1 | 100 | 5 | 1/3 |
| 2 | 100 | 10 | 1/3 |
| 3 | 100 | 20 | 1/3 |

La función objetivo global de este escenario es:

$$
F(w)=\frac{1}{3}F_1(w)+\frac{1}{3}F_2(w)+\frac{1}{3}F_3(w).
$$

Los tres clientes contribuyen por igual a la función objetivo, puesto que disponen del mismo número de muestras. Esta igualdad de tamaños no implica que tengan distribuciones de datos idénticas ni que los datos sean independientes e idénticamente distribuidos (IID). Sus modelos entrenados pueden diferir debido, entre otros factores, al número de pasos locales realizados.

Si todos los clientes parten de $w^t$, la actualización local puede definirse como:

$$
\delta_k^t=w_k^t-w^t.
$$

En una ronda con participación de los tres clientes, una agregación de modelos ponderada por muestras, como la empleada en FedAvg (McMahan et al., 2017, sección 2, desarrollo en p. 4 del PDF y algoritmo 1 en p. 5 del PDF), daría lugar a:

$$
w^{t+1}=\sum_{k=1}^{3}p_kw_k^t
=w^t+\sum_{k=1}^{3}p_k\delta_k^t.
$$

Aunque los coeficientes de agregación sean iguales, las actualizaciones locales pueden tener magnitudes y direcciones diferentes. Realizar más pasos locales no garantiza una actualización de mayor magnitud, una mejor dirección de descenso ni una mejora del rendimiento global.

Por tanto, es necesario distinguir entre la **función objetivo**, que define el problema de optimización, y la **regla de agregación**, que determina cómo se combinan las contribuciones locales para intentar resolverlo.

La cuestión científica provisional del TFG consiste en estudiar cómo influye la desigualdad en el trabajo local sobre la optimización federada síncrona y evaluar si determinadas estrategias de agregación permiten obtener un mejor compromiso entre rendimiento predictivo, convergencia y eficiencia temporal. Esta cuestión deberá delimitarse mediante la revisión bibliográfica y la validación con el tutor.

El escenario anterior es un ejemplo conceptual, no un resultado experimental. Tampoco demuestra que la heterogeneidad computacional cause necesariamente un deterioro de la convergencia. Para evaluar su efecto será necesario controlar otros factores, como la distribución de datos, el tamaño de los conjuntos de datos, el optimizador y las condiciones de ejecución.

## 8. Cuestiones abiertas para próximas jornadas

1. ¿Qué relación existe entre el número de pasos de optimización local, el tamaño de minibatch y el número de épocas realizadas por cada cliente?
2. ¿Cómo afecta la realización de cantidades desiguales de entrenamiento local a la optimización del objetivo global mediante FedAvg?
3. ¿En qué condiciones conviene normalizar las actualizaciones locales en función del trabajo realizado?
4. ¿Cómo debe modelarse la duración de una ronda síncrona cuando los clientes tienen velocidades de cómputo diferentes?
5. ¿Cómo puede aislarse experimentalmente el efecto de la heterogeneidad computacional respecto al de la heterogeneidad estadística?

Estas preguntas constituyen líneas de estudio pendientes y no hipótesis validadas ni decisiones metodológicas definitivas.

## 9. Referencias bibliográficas

[1] M. V. Luzón, N. Rodríguez-Barroso, A. Argente-Garrido, D. Jiménez-López, J. M. Moyano, J. Del Ser, W. Ding y F. Herrera, «A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends», *IEEE/CAA Journal of Automatica Sinica*, vol. 11, n.º 4, pp. 824–850, 2024. DOI: [10.1109/JAS.2024.124215](https://doi.org/10.1109/JAS.2024.124215). Clave BibTeX: `luzonTutorialFederatedLearning2024`.

[2] Q. Yang, Y. Liu, Y. Cheng, Y. Kang, T. Chen y H. Yu, *Federated Learning*. Morgan & Claypool Publishers, 2019. ISBN electrónico de la copia consultada: 9781681736983. DOI: [10.2200/S00960ED2V01Y201910AIM043](https://doi.org/10.2200/S00960ED2V01Y201910AIM043). Clave BibTeX: `2019YangFederated`.

[3] B. McMahan, E. Moore, D. Ramage, S. Hampson y B. Agüera y Arcas, «Communication-Efficient Learning of Deep Networks from Decentralized Data», *Proceedings of the 20th International Conference on Artificial Intelligence and Statistics*, PMLR, vol. 54, pp. 1273–1282, 2017. URL: [publicación original](https://proceedings.mlr.press/v54/mcmahan17a.html). arXiv: [1602.05629](https://arxiv.org/abs/1602.05629). Clave BibTeX: `pmlr-v54-mcmahan17a`.

Nota bibliográfica: se mantiene 2019 para Yang et al.; el año de publicación se distingue de la indicación © 2020 de la copia identificada. Según la verificación externa comunicada por el usuario, realizada con los PDF originales disponibles en el proyecto de ChatGPT, se han comprobado Luzón et al. (2024), sección II, ecuación (1), p. 826, y Yang et al. (2019), sección 4.3.1, ecuación (4.2), p. 56, y ecuación (4.3), p. 57.
