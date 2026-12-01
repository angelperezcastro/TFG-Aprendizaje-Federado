# Semana 3 — Día 4: HFL, optimización federada, FedAvg y trabajo local desigual

**Fase:** Fundamentos teóricos\
**Fecha planificada:** 10/12/2026\
**Fecha real de realización:** 01/12/2026\
**Jornada:** 14 de 121 previstas; semana 3, día de trabajo 4\
**Referencia Git de partida:** `c427bf3b4047dedd33bb0ee1737df7b98849e387`\
**Tema:** Capítulo 4 de Yang, *Horizontal Federated Learning*, y fundamentos para estudiar la agregación con cantidades diferentes de entrenamiento local.

## 1. Objetivo, fuentes y procedencia

Se desarrollan la definición de HFL, la evaluación distribuida, el objetivo federado y FedAvg. El propósito científico es comprender qué permanece fijo y qué cambia al variar el trabajo local, y extraer formulaciones útiles para la futura memoria. La documentación no acredita por sí sola la realización de las lecturas personales ni el dominio del estudiante.

### 1.1. Fuente principal y localizadores comunicados

Yang et al. (2019), *Federated Learning*, capítulo 4, pp. impresas 49–67, pp. 69–87 del PDF de la copia indicada; clave existente `2019YangFederated`.

| Apartado | Título | Páginas impresas | Páginas PDF |
|---|---|---|---|
| 4.1 | The Definition of HFL | 49–50 | 69–70 |
| 4.2.1 | The Client-Server Architecture | 51–53 | 71–73 |
| 4.2.2 | The Peer-to-Peer Architecture | 53–54 | 73–74 |
| 4.2.3 | Global Model Evaluation | 54–55 | 74–75 |
| 4.3.1 | Federated Optimization | 55–58 | 75–78 |
| 4.3.2 | The FedAvg Algorithm | 58–60 | 78–80 |
| 4.3.3 | The Secured FedAvg Algorithm | 60–62 | 80–82 |
| 4.4.1 | Communication Efficiency | 62–64 | 82–84 |
| 4.4.2 | Client Selection | 64 | 84 |
| 4.5 | Related Works | 64–65 | 84–85 |
| 4.6 | Challenges and Outlook | 66–67 | 86–87 |

**Procedencia de la comprobación:** el usuario aporta estos localizadores como contrastados mediante **ChatGPT con el PDF original**. Codex no dispone de ese PDF en el repositorio ni afirma haberlo inspeccionado directamente. Se comprueba su consistencia interna, la correspondencia de páginas con el desplazamiento de 20 de esa copia y su coherencia con las notas y el BibTeX existentes. No se reproducen citas textuales del libro.

Localizadores específicos aportados: ecuación (4.1), p. 49; figura 4.1, p. 50; figura 4.2, p. 51; tabla 4.1, p. 52; ecuación (4.2), p. 56; ecuación (4.3), p. 57; ecuación (4.4), p. 58; algoritmo 4.1, p. 59; ecuaciones (4.5)–(4.6) y expresión de actualizaciones locales, p. 60; algoritmo 4.2, p. 61; selección según recursos y tiempo, p. 64; AdaComm y compromiso error-tiempo, pp. 64–65. Los números identifican los elementos del libro; las ecuaciones de estos apuntes adaptan su notación y no son transcripciones tipográficas.

### 1.2. Tipos de evidencia

| Procedencia | Uso en el apunte | Límite |
|---|---|---|
| Contenido de Yang según el material y localizadores comunicados | HFL, evaluación, optimización, FedAvg, comunicación y selección | Verificación del PDF atribuida a ChatGPT, no a Codex |
| Referencias indirectas mediante Yang | Wang y Joshi, Nishio y Yonetani, Xie et al. | Originales no estudiados; metadatos completos pendientes |
| Repaso de jornadas anteriores | Objetivos, SGD, participación, diferencias de parámetros y tiempo | No constituye nueva lectura de los originales citados allí |
| Precisiones matemáticas propias | Particiones, identidad de gradientes, pesos normalizados, telescopado y aproximaciones | Sus supuestos se explicitan; no se atribuyen como teoremas de Yang |
| Demostraciones y ejemplos didácticos | Accuracies, pasos, cuadráticas y tiempos | Casos hipotéticos; no son experimentos ni resultados empíricos del TFG |
| Propuestas metodológicas | Controles, métricas candidatas y preguntas para el diseño | Pendientes de revisión humana y del tutor; no seleccionan protocolo |

Se recuperan los [días 11](semana_03_dia_01.md), [12](semana_03_dia_02.md) y [13](semana_03_dia_03.md), y los desarrollos de [SGD y unidades de trabajo](../semana2/semana_02_dia_02.md), [deriva e inconsistencia](../semana2/semana_02_dia_03.md) y [tiempo y stragglers](../semana2/semana_02_dia_04.md). Las claves bibliográficas permanecen en [references.bib](../../../references/references.bib).

## 2. Definición formal de HFL y escenario del TFG

La ecuación (4.1) de Yang, p. 49, se expresa mediante

$$
X_i=X_j,\qquad Y_i=Y_j,\qquad I_i\ne I_j.
$$

$X_i$ es el espacio de características del cliente $i$; $Y_i$, el espacio de etiquetas de la tarea; $I_i$, su conjunto de identificadores de muestras. $D_i=\{(x_{i,j},y_{i,j})\}_{j=1}^{n_i}$ es su dataset local. La igualdad de espacios expresa compatibilidad de variables, representación y significado de las etiquetas para un modelo común, no igualdad de los valores observados.

HFL representa una partición por muestras: cada organización aporta filas de un esquema compatible. $I_i\ne I_j$ solo afirma que los conjuntos son diferentes; no implica $I_i\cap I_j=\varnothing$. Por ejemplo, $\{a,b\}\ne\{b,c\}$, aunque ambos contienen $b$. La ausencia de duplicados entre clientes es un supuesto adicional cuando se necesita una partición disjunta.

**Ejemplo tabular completamente ficticio:** dos clientes describen objetos con las mismas dos características y una etiqueta binaria; no se trata de un dataset seleccionado para el TFG.

| Cliente | Identificador | Característica 1 | Característica 2 | Etiqueta |
|---|---|---:|---:|---:|
| A | A01 | 1 | 4 | 0 |
| A | A02 | 2 | 5 | 1 |
| B | B01 | 7 | 3 | 1 |
| B | B02 | 8 | 2 | 1 |
| B | B03 | 9 | 1 | 1 |

Los espacios coinciden, pero no el tamaño: $n_A=2$, $n_B=3$. Tampoco coinciden las frecuencias empíricas de etiquetas. La tabla por sí sola no determina las distribuciones poblacionales ni demuestra una hipótesis IID. La igualdad de $X_i$ no implica igualdad de distribuciones sobre $X_i\times Y_i$; la igualdad de estas distribuciones tampoco exige igual número de muestras. HFL admite escenarios IID y non-IID.

Yang presenta cliente-servidor en §4.2.1, pp. 51–53, y peer-to-peer en §4.2.2, pp. 53–54. La primera arquitectura asigna al servidor la coordinación y la agregación; la segunda permite organización entre pares. La arquitectura y la sincronía son ejes distintos. Se conserva el escenario de trabajo del TFG: **HFL, cliente-servidor, coordinación síncrona, heterogeneidad computacional y trabajo local desigual**. Es una delimitación de estudio ya documentada, sin aprobación definitiva del tutor ni propuesta algorítmica seleccionada.

## 3. Evaluación global con datos de test distribuidos

**Fundamento:** Yang, §4.2.3, pp. 54–55. Las fórmulas y ejemplos siguientes desarrollan didácticamente la evaluación; no fijan el protocolo experimental.

En clasificación binaria se fija primero qué clase es positiva. Una matriz de confusión cuenta predicciones frente a etiquetas verdaderas:

| Etiqueta verdadera / Predicción | Positiva | Negativa |
|---|---:|---:|
| Positiva | TP: verdaderos positivos | FN: falsos negativos |
| Negativa | FP: falsos positivos | TN: verdaderos negativos |

En el cliente $i$, $m_i=TP_i+TN_i+FP_i+FN_i$ es el tamaño de test, diferente de $n_i$, tamaño de entrenamiento. Si $m_i>0$,

$$
A_i=\frac{TP_i+TN_i}{m_i}.
$$

Con el mismo modelo, clases y regla de predicción, se suman los recuentos locales: $TP=\sum_iTP_i$, y análogamente para TN, FP y FN. Esto permite calcular la accuracy global y, a partir de sus denominadores respectivos, precision, recall o F1 globales. No equivale a promediar sin más los valores locales de esas métricas. Si se pretende evaluar muestras únicas, hay que evitar que registros solapados se cuenten varias veces; en otro caso se evalúa la colección con multiplicidades.

### 3.1. Dos preguntas diferentes sobre accuracy

Para $N$ clientes evaluados, todos con $m_i>0$,

$$
A_{\text{macro-cliente}}=\frac1N\sum_{i=1}^{N}A_i,
\qquad
A_{\text{global}}=\frac{\sum_i m_iA_i}{\sum_i m_i}
=\frac{\sum_i(TP_i+TN_i)}{\sum_i m_i}.
$$

La primera pregunta por el rendimiento medio de un cliente, asignando igual importancia a cada uno. La segunda pregunta por la fracción de aciertos entre las muestras evaluadas. **Macro-cliente es una denominación didáctica de este proyecto**, diferente de una media macro entre clases. Si algún cliente carece de test, su accuracy no está definida y debe declararse qué conjunto entra en la media.

**Ejemplo hipotético resuelto:**

| Cliente | Muestras de test $m_i$ | Accuracy $A_i$ | Predicciones correctas |
|---|---:|---:|---:|
| A | 100 | 95 % | 95 |
| B | 500 | 90 % | 450 |
| C | 1000 | 80 % | 800 |

$$
A_{\text{macro-cliente}}=\frac{95+90+80}{3}\,\%=88{,}3333\ldots\,\%,
$$

$$
A_{\text{global}}=\frac{95+450+800}{100+500+1000}
=\frac{1345}{1600}=0{,}840625=84{,}0625\,\%.
$$

C concentra 1000 de las 1600 muestras y obtiene la menor accuracy, por lo que la media por muestra queda por debajo de la media por cliente. No hay contradicción: cambian las unidades que reciben igual peso.

La AUC global no se reconstruye necesariamente promediando AUC locales: depende de comparaciones de puntuaciones entre positivos y negativos, incluidas parejas que pueden pertenecer a clientes distintos. Una matriz de confusión a un único umbral tampoco contiene toda esa información. Compartir recuentos o puntuaciones exige considerar su exposición; no se presupone una garantía de privacidad.

### 3.2. Opciones de evaluación pendientes

| Opción considerada | Qué permite observar | Qué debe definirse |
|---|---|---|
| Test global común | Calidad de un modelo sobre una referencia fija | Procedencia, representatividad y separación de entrenamiento |
| Tests locales distribuidos | Calidad sobre la colección de evaluaciones locales | Modelo/versiones, agregación, solapamiento y cobertura |
| Media por cliente | Rendimiento del cliente medio según los pesos elegidos | Conjunto de clientes y tratamiento de tests vacíos |
| Dispersión entre clientes | Desigualdad del rendimiento individual | Medida de dispersión y efecto de los tamaños de test |

Son opciones metodológicas; no se elige aún una ni se fija una accuracy objetivo.

## 4. Optimización federada y función objetivo

### 4.1. Particularidades y heterogeneidades

Según la caracterización de Yang, §4.3.1, pp. 55–58, se destacan cuatro propiedades: datos non-IID, cantidades desbalanceadas de muestras, gran número de participantes y comunicaciones lentas o inestables. La comparación con optimización distribuida convencional describe diferencias frecuentes de escenario; no significa que todo sistema distribuido convencional sea IID, equilibrado o tenga enlaces rápidos.

Se añade como eje del **TFG**, sin atribuirlo a una quinta propiedad enumerada literalmente en esa sección, la heterogeneidad computacional. Diferencias de recursos y retrasos pueden producir stragglers en una ronda síncrona. Conviene distinguir:

| Dimensión | Qué varía | Puede ocurrir con |
|---|---|---|
| Estadística | Distribuciones y objetivos empíricos locales | Igual hardware y tamaños |
| Computacional | Velocidad o recursos para ejecutar entrenamiento | Igual número de pasos |
| Volumen de datos | Número $n_i$ de muestras | Iguales distribuciones poblacionales |
| Trabajo local | Pasos $\tau_i^t$ o ejemplos realmente procesados | Igual hardware, por configuración |
| Comunicación | Latencia, capacidad o estabilidad del enlace | Igual velocidad de cómputo |

### 4.2. Suma finita y descomposición local/global

Sea $w\in\mathbb R^d$ el vector de parámetros, $f_j(w)$ la pérdida de **una muestra**, y $n$ el total de observaciones de entrenamiento. El objetivo de suma finita de la ecuación (4.2), p. 56, es

$$
f(w)=\frac1n\sum_{j=1}^{n}f_j(w).
$$

Yang utiliza $f(w)$ para el objetivo global; aquí se adopta **$F(w)$**, como en las jornadas anteriores, conservando $f_j$ para pérdidas individuales. Para una partición de índices $P_1,\ldots,P_N$, con $n_i=|P_i|>0$, $n=\sum_i n_i$, se escribe la ecuación (4.3), p. 57, como

$$
F_i(w)=\frac1{n_i}\sum_{j\in P_i}f_j(w),\qquad
p_i=\frac{n_i}{n},\qquad
F(w)=\sum_{i=1}^{N}p_iF_i(w).
$$

**Demostración algebraica propia:** suponiendo que los $P_i$ son disjuntos y su unión es $\{1,\ldots,n\}$,

$$
\begin{aligned}
\sum_{i=1}^{N}\frac{n_i}{n}F_i(w)
&=\sum_{i=1}^{N}\frac{n_i}{n}\frac1{n_i}\sum_{j\in P_i}f_j(w)\\
&=\frac1n\sum_{i=1}^{N}\sum_{j\in P_i}f_j(w)
=\frac1n\sum_{j=1}^{n}f_j(w)=F(w).
\end{aligned}
$$

La cancelación de $n_i$ asigna a cada observación el peso $1/n$. Si existen duplicados entre clientes y no se corrigen, esta suma describe un objetivo con multiplicidades, no automáticamente el promedio sobre muestras únicas. Ese supuesto de partición es más fuerte que $I_i\ne I_j$ en la definición general de HFL.

### 4.3. Objetivos empíricos, población y gradientes

$F_i$ es el objetivo empírico local, construido con una muestra finita; $F$ es el objetivo empírico global. Un objetivo poblacional local se expresaría como $\mathcal L_i(w)=\mathbb E_{z\sim\mathcal D_i}[\ell(w;z)]$. IID significa observaciones independientes e idénticamente distribuidas bajo el esquema probabilístico declarado. Aun si los datos se generan IID desde una distribución común, los datasets finitos pueden producir $F_i$ diferentes y diferentes gradientes locales. Bajo non-IID pueden diferir también los riesgos poblacionales $\mathcal L_i$.

El gradiente exacto $\nabla F_i(w)$ utiliza todo el objetivo empírico local. Un gradiente de minibatch $g_i(w)$ estima ese gradiente. Para muestreo uniforme apropiado y pérdidas diferenciables, puede cumplirse $\mathbb E[g_i(w)\mid w]=\nabla F_i(w)$. La insesgadez depende del muestreo: barajar por épocas y condicionar en iterados que dependen de lotes anteriores no justifica automáticamente esa igualdad condicional. No se confunde ruido estocástico con heterogeneidad estadística.

## 5. FedSGD, FedAvg y equivalencias

**Fundamento comunicado:** Yang, §§4.2.1 y 4.3.2, pp. 51–52 y 58–60; tabla 4.1, p. 52, y ecuaciones (4.4)–(4.6). Se adapta la notación y se explicitan los supuestos.

### 5.1. Agregación de gradientes: FedSGD

Con participación completa y gradientes locales exactos,

$$
g_i^t=\nabla F_i(w^t),\qquad
w^{t+1}=w^t-\eta\sum_{i=1}^{N}p_i g_i^t.
$$

El servidor distribuye $w^t$; los clientes calculan gradientes en ese mismo punto y los envían; el servidor los pondera y actualiza el modelo. Con minibatches se conserva la forma de actualización, pero los gradientes son estimadores y deben declararse sus condiciones de muestreo.

```mermaid
flowchart LR
    S0["Servidor: modelo w en ronda t"] --> G0["Clientes: un gradiente en el mismo modelo"]
    G0 --> A0["Servidor: agregar gradientes y actualizar"]
    A0 --> S1["Distribuir nuevo modelo"]
    S1 --> G1["Clientes: siguiente gradiente"]
    G1 --> A1["Nueva agregacion global"]
```

### 5.2. Agregación de modelos: FedAvg

Se conserva $w_i^{t,k}$ para el modelo del cliente $i$ tras $k$ pasos locales en la ronda $t$ y $\tau_i^t$ para su número de pasos. Con SGD sin momentum, tasa común $\eta$ constante en la derivación y participación completa,

$$
w_i^{t,0}=w^t,\qquad
w_i^{t,k+1}=w_i^{t,k}-\eta g_i^{t,k},\qquad
w^{t+1}=\sum_{i=1}^{N}p_iw_i^{t,\tau_i^t}.
$$

FedAvg permite varios pasos locales antes de enviar el modelo final o su diferencia respecto al inicio común. No se supone que todos los clientes ejecuten el mismo número de pasos. La generalización con $\tau_i^t$ explícitos es la formulación de trabajo de estos apuntes.

```mermaid
flowchart LR
    S["Servidor: distribuir modelo comun"] --> L0["Clientes: primer paso local"]
    L0 --> L1["Pasos locales adicionales sin agregacion global"]
    L1 --> F["Clientes: modelos finales o diferencias"]
    F --> A["Servidor: agregar una vez al finalizar la ronda"]
    A --> R["Siguiente ronda"]
```

Los diagramas son elaboraciones didácticas; los nodos de clientes representan trabajo potencialmente paralelo, no un protocolo implementado.

| Aspecto | FedSGD considerado | FedAvg considerado |
|---|---|---|
| Trabajo local entre agregaciones | Un cálculo de gradiente por cliente | Uno o varios pasos de optimización |
| Comunicación | Una agregación por actualización global | Menos agregaciones para una cantidad dada de pasos locales cuando se agrupan varios |
| Coste potencial | Coordinación frecuente, cálculo local por intercambio | Más cómputo local por intercambio y posible ahorro de comunicación |
| Deriva local | Gradientes evaluados en el modelo común | Las trayectorias pueden separarse antes de agregar |
| Convergencia | Depende de objetivos, estimadores, tasa y participación | Depende además de frecuencia de agregación y trabajo local; sin garantía universal |
| Recursos | La sincronía puede hacer esperar a clientes rápidos | Más trabajo entre comunicaciones; puede agravar retrasos si se espera a lentos |

La tabla 4.1 de Yang sirve como referencia conceptual, no como garantía incondicional. Reducir intercambios por paso local no demuestra reducir las rondas o el tiempo necesarios para una calidad común.

### 5.3. Demostración para un único paso

Supóngase que todos parten de $w^t$, realizan un paso con los mismos gradientes que se agregarían en FedSGD, usan tasa $\eta$ común y pesos iguales en ambos procedimientos, con $\sum_i p_i=1$. Entonces

$$
\begin{aligned}
\sum_i p_iw_i^{t,1}
&=\sum_i p_i(w^t-\eta g_i^t)\\
&=w^t\sum_i p_i-\eta\sum_i p_i g_i^t\\
&=w^t-\eta\sum_i p_i g_i^t.
\end{aligned}
$$

Es una identidad para gradientes exactos o para realizaciones concretas de los mismos gradientes estocásticos. No precisa IID. Si se comparan dos ejecuciones con minibatches distintos, la identidad no obliga a obtener la misma realización numérica. Con varios pasos, $g_i^{t,k}$ se calcula generalmente en un $w_i^{t,k}$ distinto entre clientes; por ello no se reproduce en general una secuencia de pasos globales sincronizados.

### 5.4. Precisión matemática propia sobre IID

El material comunicado sitúa en Yang, p. 58, una relación entre agregación de gradientes y gradiente global acompañada de una mención a IID. Para el **objetivo empírico definido**, con pesos constantes y funciones diferenciables, la linealidad da exactamente

$$
\nabla F(w)=\nabla\!\left(\sum_i p_iF_i(w)\right)
=\sum_i p_i\nabla F_i(w).
$$

Esta identidad determinista no necesita igualdad de distribuciones: usa todos los gradientes exactos, en el mismo punto y con los pesos del objetivo. Debe distinguirse de estimar ese gradiente a partir de minibatches o de una selección de clientes. Normalizar los pesos en un subconjunto garantiza una media de ese subconjunto, no su representatividad respecto a todos. Muestreo, probabilidades de inclusión, correlación entre disponibilidad y datos, y normalización determinan el posible sesgo; non-IID por sí solo no invalida la identidad anterior ni implica que todo estimador sea sesgado.

## 6. Hiperparámetros y cantidad de entrenamiento local

**Fundamento:** Yang, §4.3.2, pp. 58–60. Se explicita la correspondencia para evitar confundir las épocas con pasos individuales.

| Yang | Notación habitual aquí | Significado |
|---|---|---|
| $\rho$ | $C$ | Fracción de clientes participantes |
| $S$ | $E$ | Número de épocas locales |
| $M$ | $B$ | Tamaño del minibatch |

Según la descripción comunicada, Yang utiliza $S$ para épocas, aunque también emplea la expresión *training steps over its local dataset*. Se interpreta como recorridos del dataset en este contexto. $S$ no es nuestro conjunto $S_t$ de actualizaciones agregadas. La tasa $\eta$ regula la magnitud de los cambios; es otro hiperparámetro, distinto de los tres controles de trabajo enumerados.

Una muestra es un registro; un minibatch es un grupo de registros utilizado para calcular un gradiente; un paso de optimización actualiza parámetros; una época es un recorrido convencional del dataset; una ronda global coordina trabajo local y agregación. Los participantes disponibles no son necesariamente los seleccionados, ni estos necesariamente los que completan y son aceptados.

### 6.1. Pasos, último lote y caso de lote completo

La expresión comunicada de Yang, p. 60, es $u_i=(n_i/M)S$. Con nuestra notación,

$$
\tau_i=E\frac{n_i}{B}\quad\text{si }B\mid n_i.
$$

Con $E$ épocas enteras, un paso por lote, recorrido convencional sin reemplazo por época y sin acumulación de gradientes:

$$
\tau_i=E\left\lceil\frac{n_i}{B}\right\rceil
\quad\text{si se conserva el último lote},\qquad
\tau_i=E\left\lfloor\frac{n_i}{B}\right\rfloor
\quad\text{si se descarta}.
$$

`drop_last` cambia los pasos y los ejemplos procesados. Por ejemplo, para $n_i=100$, $B=32$, $E=2$, conservar el lote final da $2\cdot4=8$ pasos y 200 ejemplos procesados contando repeticiones; descartarlo da $2\cdot3=6$ pasos y 192 ejemplos procesados. Con $n_i<B$ y descarte pueden realizarse cero pasos. Muestreo con reemplazo, acumulación de gradientes o recorridos truncados exigen otra contabilización.

Yang emplea $M=\infty$ como notación de lote que contiene todo el dataset local. No se sustituye literalmente infinito en la división: el caso de lote completo tiene un paso por época, por tanto $\tau_i=E$ bajo los supuestos anteriores.

### 6.2. Mismas épocas, distinto trabajo

**Ejemplo hipotético**, todos los tamaños divisibles por 32:

| Cliente | Muestras $n_i$ | Épocas $E$ | Minibatch $B$ | Pasos $E n_i/B$ |
|---|---:|---:|---:|---:|
| A | 3200 | 5 | 32 | 500 |
| B | 1600 | 5 | 32 | 250 |
| C | 640 | 5 | 32 | 100 |

La diferencia procede del volumen de datos: un recorrido de A contiene más lotes. Otra causa sería adaptar el trabajo a recursos o a un plazo común. **Heterogeneidad computacional no implica automáticamente trabajo desigual**: si se asignan 100 pasos a todos y todos completan, los pasos coinciden aunque los tiempos difieran. Se propone controlar por separado tamaño local, distribución estadística, velocidad, comunicación y presupuesto de pasos; no se fija todavía cómo hacerlo experimentalmente.

## 7. FedAvg explicativo y participación parcial

### 7.1. Pesos y notación

Se conservan $N$ clientes, $n=\sum_i n_i$, $p_i=n_i/n$ para el objetivo completo. $S_t$ es el conjunto no vacío de clientes **cuyas actualizaciones se agregan** en la ronda $t$. Para agregar exclusivamente modelos recibidos mediante media por muestras,

$$
q_i^t=\frac{n_i}{\sum_{j\in S_t}n_j},\quad i\in S_t,
\qquad
\sum_{i\in S_t}q_i^t
=\frac{\sum_{i\in S_t}n_i}{\sum_{j\in S_t}n_j}=1.
$$

$q_i^t$ es el peso que el enunciado de la jornada denomina $p_i^t$; se usa $q_i^t$ para mantener la distinción con los pesos globales de los apuntes anteriores. Con participación completa, $q_i^t=p_i$. Seleccionados, recibidos y aceptados pueden diferir; la política ante retrasos y fallos debe especificarse antes de implementar.

Según la lectura comunicada del algoritmo 4.1 de Yang, p. 59, se selecciona un subconjunto, mientras la agregación se escribe con suma sobre los $K$ participantes y total $n$. Se registra la necesidad de resolver explícitamente el significado de esos índices, el denominador y el tratamiento de no participantes en una futura implementación. La media exclusiva sobre recibidos anterior es una elección explicativa de estos apuntes, no una transcripción ni una corrección atribuida al artículo original de McMahan, que no se ha inspeccionado de nuevo.

Normalizar no elimina sesgo de selección. **Contraejemplo didáctico:** con cuatro clientes de tamaños 100, 200, 300 y 400, si solo B y D son siempre elegidos, $q_B=1/3$, $q_D=2/3$, aunque A y C nunca contribuyen. Los pesos suman uno pero no se reconstruye en general el objetivo completo. Con pesos globales 0,2 y 0,4 su suma sería 0,6: no formarían por sí solos una media exclusiva de dos modelos. Usarlos requeriría otra regla declarada para la contribución restante.

### 7.2. Pseudocódigo no ejecutable

Adaptación explicativa del algoritmo 4.1 con evaluación y parada añadidas como requisitos metodológicos; no fija selección, métricas ni criterios definitivos.

```text
Definir datos locales, tamaños y objetivo; inicializar modelo global w^0.
Para cada ronda t mientras no se cumpla la parada declarada:
    Identificar clientes disponibles y seleccionar candidatos.
    Distribuir el mismo modelo w^t a los seleccionados.
    En cada cliente seleccionado, en paralelo:
        Copiar w^t como modelo local inicial.
        Realizar el trabajo local declarado con SGD y registrar sus pasos.
        Enviar modelo final o diferencia respecto a w^t.
    Recibir y aceptar contribuciones según la política síncrona declarada.
    Definir S_t con las contribuciones que se agregarán.
    Si S_t está vacío:
        Registrar ronda fallida y continuar o detener según la política declarada.
        Omitir la agregación de esa ronda, sin dividir por cero.
    Calcular q_i^t normalizando tamaños de entrenamiento en S_t.
    Agregar modelos: w^(t+1) = suma_i q_i^t w_i_final.
    Evaluar la versión global según el protocolo de test declarado.
    Registrar costes, configuración y métricas; comprobar la parada.
Devolver modelo e historial de evaluación y costes.
```

Una parada por presupuesto máximo es distinta de alcanzar una calidad objetivo. La evaluación debe evitar usar el test para ajustar decisiones durante el entrenamiento sin una separación adecuada de validación. Estas cautelas son propuestas para trazabilidad, no un protocolo seleccionado.

## 8. Formalización propia del trabajo local desigual

Estos desarrollos recuperan SGD y FedAvg y amplían el [análisis de semana 2, día 3](../semana2/semana_02_dia_03.md). **No son resultados extraídos literalmente de Yang ni pruebas nuevas de originalidad.**

### 8.1. Desarrollo telescópico

Con $\tau_i^t\in\mathbb Z_{\ge0}$ pasos y tasa $\eta$ constante,

$$
w_i^{t,1}-w_i^{t,0}=-\eta g_i^{t,0},\qquad
w_i^{t,2}-w_i^{t,1}=-\eta g_i^{t,1},\quad\ldots
$$

Sumando las diferencias se cancelan los modelos intermedios:

$$
\begin{aligned}
\Delta_i^t
&=w_i^{t,\tau_i^t}-w^t
=\sum_{k=0}^{\tau_i^t-1}(w_i^{t,k+1}-w_i^{t,k})\\
&=-\eta\sum_{k=0}^{\tau_i^t-1}g_i^{t,k}.
\end{aligned}
$$

Si $\tau_i^t=0$, la suma es vacía y $\Delta_i^t=0$. El signo es final menos inicial, como en los días 12 y 13. Con tasas variables habría que mantener cada tasa dentro de la suma; con momentum, el desplazamiento no sería esta suma simple de gradientes sin introducir el estado del optimizador.

### 8.2. Sustitución y dos formulaciones de FedAvg

Con participación completa y $\sum_i p_i=1$,

$$
\begin{aligned}
w^{t+1}
&=\sum_i p_iw_i^{t,\tau_i^t}
=\sum_i p_i(w^t+\Delta_i^t)\\
&=w^t+\sum_i p_i\Delta_i^t
=w^t-\eta\sum_i p_i\sum_{k=0}^{\tau_i^t-1}g_i^{t,k}.
\end{aligned}
$$

La igualdad entre media de modelos y suma de diferencias exige referencia inicial común y suma de pesos uno. Con participación parcial se sustituye $p_i$ por $q_i^t$ y se suma en $S_t$. El peso explícito $p_i$ sigue dependiendo de muestras; la contribución ponderada es el vector $p_i\Delta_i^t$. Más pasos modifican la trayectoria que genera ese vector, sin cambiar automáticamente $p_i$.

### 8.3. Aproximación de gradientes constantes y sus límites

Si el movimiento local es pequeño y el ruido estocástico es suficientemente pequeño o se controla en la interpretación, puede emplearse la aproximación

$$
g_i^{t,k}\approx\nabla F_i(w^t),\qquad
\Delta_i^t\approx-\eta\tau_i^t\nabla F_i(w^t),
$$

$$
w^{t+1}\approx w^t-\eta\sum_i p_i\tau_i^t\nabla F_i(w^t).
$$

El producto $p_i\tau_i^t$ es un **factor efectivo bajo esta aproximación**, no un peso normalizado de FedAvg. Para verlo con precisión, definiendo $r_i^{t,k}=g_i^{t,k}-\nabla F_i(w^t)$ se tiene la identidad

$$
\Delta_i^t=-\eta\tau_i^t\nabla F_i(w^t)
-\eta\sum_{k=0}^{\tau_i^t-1}r_i^{t,k}.
$$

La aproximación omite el último término. $r_i^{t,k}$ contiene tanto la variación del gradiente al moverse como el error del estimador. Con gradientes exactos y $\nabla F_i$ Lipschitz de constante $L_i$, su norma se acota por $L_i\|w_i^{t,k}-w^t\|$; esta precisión propia explica por qué una trayectoria alejada del punto inicial puede invalidar la simplificación. Una tasa pequeña por sí sola no garantiza un error acumulado pequeño si se dan muchos pasos.

Si $\bar\tau=\sum_i p_i\tau_i>0$ y pesos y presupuestos son fijos, puede definirse $\alpha_i=p_i\tau_i/\bar\tau$. Estos coeficientes sí suman uno y la aproximación se escribiría como un paso de tamaño $\eta\bar\tau$ sobre $\widetilde F=\sum_i\alpha_iF_i$. **Es un objetivo aproximado**, no una identidad general sobre la dinámica exacta de FedAvg. Si todos los pasos son cero no se define esa normalización. Si cambian por ronda o dependen del modelo, no se deduce un único objetivo sustituto fijo.

Los gradientes reales cambian de magnitud y dirección y pueden compensarse. Por tanto, ni $\tau_A=10\tau_B$ implica $\|\Delta_A\|=10\|\Delta_B\|$, ni los productos $p_i\tau_i$ definen una fracción universal de influencia. La relación con la inconsistencia del objetivo motiva revisar el artículo original de FedNova, cuya clave ya existe en el repositorio; no se atribuyen aquí garantías concretas ni se selecciona el método.

## 9. Ejemplo central: abandonar el óptimo global con pesos constantes

**Ejemplo sintético, determinista y resuelto algebraicamente; no experimento ejecutado.** Se usa descenso por gradiente completo para separar el efecto de los pasos del ruido de minibatches. Dos clientes tienen igual número de muestras y $p_A=p_B=1/2$.

### 9.1. Objetivos y óptimo

$$
F_A(w)=\frac12(w-8)^2,\qquad
F_B(w)=\frac12(w-2)^2.
$$

Los mínimos locales son 8 y 2. El objetivo global es

$$
\begin{aligned}
F(w)&=\frac12F_A(w)+\frac12F_B(w)\\
&=\frac14[(w-8)^2+(w-2)^2]\\
&=\frac12w^2-5w+17
=\frac12(w-5)^2+\frac92.
\end{aligned}
$$

Así $\nabla F(w)=w-5$, $F''(w)=1>0$, el mínimo único es $w^*=5$ y $F(5)=4{,}5$. Se parte de $w^t=5$ con $\eta=0{,}1$ en los tres casos.

### 9.2. Caso A: un paso por cliente

$$
\nabla F_A(5)=-3,\qquad\nabla F_B(5)=3,
$$

$$
w_A^{t,1}=5-0{,}1(-3)=5{,}3,\qquad
w_B^{t,1}=5-0{,}1(3)=4{,}7.
$$

Sus diferencias son $+0{,}3$ y $-0{,}3$. Tanto $0{,}5(5{,}3)+0{,}5(4{,}7)=5$ como $5+0{,}5(0{,}3)+0{,}5(-0{,}3)=5$. El modelo permanece en el óptimo y la pérdida sigue en 4,5.

### 9.3. Soluciones cerradas y caso B: diez pasos en A, uno en B

Para A, $w_A(k+1)=w_A(k)-0{,}1(w_A(k)-8)=0{,}9w_A(k)+0{,}8$. Restando su punto fijo:

$$
w_A(k+1)-8=0{,}9[w_A(k)-8].
$$

Como $w_A(0)-8=-3$, iterar o aplicar inducción da $w_A(k)-8=-3\cdot0{,}9^k$. Análogamente, $w_B(k+1)=0{,}9w_B(k)+0{,}2$, de donde $w_B(k+1)-2=0{,}9[w_B(k)-2]$ y $w_B(0)-2=3$. Por tanto,

$$
w_A(k)=8-3\cdot0{,}9^k,\qquad
w_B(k)=2+3\cdot0{,}9^k.
$$

Ambas expresiones cumplen el caso inicial $k=0$ y, al sustituirlas en la recurrencia, producen el exponente $k+1$, lo que completa la demostración por inducción.

Con $\tau_A=10$ y $\tau_B=1$,

$$
0{,}9^{10}=0{,}3486784401,\quad
w_A(10)=6{,}9539646797,\quad w_B(1)=4{,}7.
$$

La agregación por modelos es

$$
w^{t+1}=\frac{6{,}9539646797+4{,}7}{2}
=5{,}82698233985.
$$

Por diferencias, $\Delta_A=1{,}9539646797$, $\Delta_B=-0{,}3$; sus contribuciones ponderadas son $0{,}97698233985$ y $-0{,}15$. Su suma es $0{,}82698233985$ y, al añadirla a 5, coincide con la media de modelos. La distancia al óptimo es esa misma cantidad positiva. La pérdida se calcula sin redondear prematuramente:

$$
F(w^{t+1})=4{,}5+\frac12(0{,}82698233985)^2
=4{,}84194989521189044901125
\approx4{,}84194990.
$$

La pérdida aumenta aproximadamente 0,34194990. No se han alterado los pesos explícitos: siguen siendo 0,5 y 0,5.

### 9.4. Caso C: diez pasos en ambos

$$
w_A(10)=6{,}9539646797,\qquad w_B(10)=3{,}0460353203,
$$

$$
\frac12w_A(10)+\frac12w_B(10)
=\frac12[8-3\cdot0{,}9^{10}+2+3\cdot0{,}9^{10}]=5.
$$

Las diferencias $+1{,}9539646797$ y $-1{,}9539646797$ se cancelan exactamente. La pérdida global sigue siendo 4,5.

| Caso | Pasos A / B | Modelo final A | Modelo final B | Modelo agregado | Distancia a 5 | Pérdida global |
|---|---|---:|---:|---:|---:|---:|
| A | 1 / 1 | 5,3 | 4,7 | 5 | 0 | 4,5 |
| B | 10 / 1 | 6,9539646797 | 4,7 | 5,82698233985 | 0,82698233985 | 4,8419498952 |
| C | 10 / 10 | 6,9539646797 | 3,0460353203 | 5 | 0 | 4,5 |

### 9.5. Qué demuestra y qué no

Al pasar de A a B se mantienen objetivos locales, inicio, tasa, pesos y participantes; cambia el trabajo local de A. Los gradientes locales no son cero en el óptimo global, aunque su suma ponderada sí lo sea al inicio. Las trayectorias desiguales rompen la compensación de sus desplazamientos finales. Esto demuestra la **posibilidad** de abandonar un óptimo global en un problema convexo sencillo por cantidades diferentes de trabajo local.

La cancelación del caso C depende de la simetría y las curvaturas iguales de este ejemplo. Igualar los pasos no garantiza consistencia para cualquier objetivo: el [ejemplo con curvaturas diferentes de semana 2, día 3, §5](../semana2/semana_02_dia_03.md) ya documenta otra situación. El caso de hoy tampoco prueba que el fenómeno ocurra siempre, que FedAvg sea inadecuado en todo escenario heterogéneo, que un candidato lo resuelva automáticamente ni que exista una contribución original del TFG.

Se distingue del [ejercicio de cambio explícito de pesos del día 12](semana_03_dia_02.md): aquí los coeficientes permanecen constantes. Una ronda que sale del óptimo tampoco basta para caracterizar por sí sola el límite de una secuencia infinita de rondas. Deriva local e inconsistencia respecto a un objetivo requieren identificar la referencia y el mecanismo, no solo observar que los modelos locales difieren.

## 10. Comunicación, selección y estrategias de coordinación

### 10.1. Eficiencia de comunicación

Yang, §4.4.1, pp. 62–64, sitúa técnicas para reducir el coste de los mensajes. En una actualización **sketched**, se calcula primero una actualización y luego se representa de forma comprimida. Una actualización **structured** restringe la estructura de la actualización admisible durante su obtención, por ejemplo a una representación con menos grados de libertad. Son enfoques conceptuales, sin afirmar una equivalencia universal entre sus variantes.

La **cuantización** reduce la precisión o el conjunto de valores utilizados para representar componentes. La **esparsificación** comunica un subconjunto de componentes y requiere declarar qué ocurre con las omitidas. Puede comprimirse un gradiente o un vector de parámetros/diferencias; es necesario indicar qué objeto se transmite y cómo se reconstruye. Los posibles errores de representación y sus efectos sobre optimización dependen de cada técnica; no se presupone conservación exacta ni mejora garantizada.

Reducir bytes por mensaje es distinto de cambiar los pasos locales o la frecuencia de agregación. Estas estrategias pueden interactuar, pero la compresión **no se incorpora como nueva línea obligatoria** del TFG. El Secured FedAvg de §4.3.3, pp. 60–62, algoritmo 4.2, p. 61, se conserva como contexto de protección de las contribuciones, conectado con el [día 13](semana_03_dia_03.md). Agregar de forma segura tampoco elimina por sí solo la heterogeneidad de objetivos ni el efecto del trabajo desigual.

### 10.2. Selección de clientes según recursos

**Descripción indirecta mediante Yang, §4.4.2, p. 64:** el trabajo identificado como Nishio y Yonetani (2018) considera recursos disponibles, volumen de datos relevante, estimaciones del entrenamiento local y comunicación y selección bajo presupuesto temporal. No se ha leído su publicación original ni se reconstruye aquí su algoritmo completo.

**Ejemplo hipotético de elegibilidad simplificada**, con tiempos ya estimados y sin restricciones adicionales:

| Cliente | Tiempo estimado | ¿Cumple el presupuesto de 10 s? |
|---|---:|---|
| A | 4 s | Sí |
| B | 7 s | Sí |
| C | 9 s | Sí |
| D | 15 s | No |
| E | 23 s | No |

Aplicando únicamente $t_i\le10$, serían elegibles A, B y C. Si se ejecutan paralelamente y esos tiempos incluyen todos los costes relevantes, su máximo sería 9 s; no se suman 4+7+9 para describir esa barrera. Contención, comunicaciones compartidas y otras restricciones podrían cambiar el resultado. El ejemplo no reproduce el método completo de Nishio y Yonetani.

**Implicaciones metodológicas propias:** excluir repetidamente D y E puede reducir duración, diversidad y cobertura. Si lentitud y distribución de datos se relacionan, algunas muestras pueden quedar infrarrepresentadas y cambiar la dirección media de actualización respecto al objetivo deseado. No se afirma que toda selección rápida cause necesariamente pérdida de calidad. La normalización en seleccionados no elimina por sí sola estos efectos; deben observarse participación, calidad global, rendimiento por cliente y tiempo hasta un objetivo.

### 10.3. Comparación de estrategias sin selección definitiva

| Estrategia | Mecanismo principal | Ventaja potencial | Limitación potencial | Variables afectadas | Relevancia para el TFG |
|---|---|---|---|---|---|
| Esperar a los requeridos | Completar la barrera declarada | Conservar sus contribuciones | Stragglers prolongan la ronda | Duración y cobertura | Referencia síncrona; requeridos no significa todos los existentes |
| Seleccionar rápidos | Elegir según costes estimados | Acortar espera | Exclusión sistemática o sesgo | Participación, distribución y tiempo | Factor que debe separarse de agregación |
| Adaptar pasos al plazo | Presupuesto temporal común | Aprovechar distinta velocidad | Trabajo desigual y trayectorias diferentes | $\tau_i^t$, costes y actualizaciones | Relación directa con la pregunta de investigación |
| Modificar agregación | Cambiar cómo se combinan contribuciones | Abordar un efecto de optimización identificado | Puede alterar el objetivo o requerir información extra | Pesos, direcciones y estado del servidor | Exige formulación y validación antes de implementar |
| Cambiar frecuencia | Variar trabajo entre agregaciones | Compromiso comunicación/cómputo | Mayor deriva o más rondas por calidad | Épocas/pasos por ronda y comunicaciones | Literatura pertinente, sin método elegido |

### 10.4. Rondas y tiempo hasta una calidad común

Como repaso del modelo temporal idealizado, $T_t=T_{\mathrm{fijo},t}+\max_{i\in S_t}T_{i,t}$ supone ejecución paralela, espera síncrona y descomposición de costes sin doble contarlos. Sea $A(w^r)$ la accuracy evaluada tras $r$ rondas completadas, de forma que la ronda $t$ transforma $w^t$ en $w^{t+1}$. Para un umbral prefijado $\alpha$, se define $R_\alpha=\min\{r\ge0:A(w^r)\ge\alpha\}$ entre las versiones efectivamente evaluadas. El tiempo acumulado hasta ese punto sería $\sum_{t=0}^{R_\alpha-1}T_t$, con evaluación incluida o separada de manera declarada. Si el modelo inicial cumple y se evalúa, $R_\alpha=0$ y esa suma es vacía; el coste de evaluación debe contabilizarse si forma parte del presupuesto. Si no se alcanza el umbral dentro del presupuesto, debe registrarse ese hecho, no asignar arbitrariamente un tiempo exitoso.

**Comparación temporal hipotética:** 100 rondas de 30 s suman 3000 s; 250 rondas de 15 s suman 3750 s. La ronda disminuye $(30-15)/30=50\,\%$, pero el tiempo hasta el mismo objetivo aumenta $(3750-3000)/3000=25\,\%$. No se han medido esos tiempos.

El tiempo de pared (*wall-clock*) es el transcurrido en una ejecución; tiempo de CPU contabiliza uso del procesador y no coincide necesariamente con él; tiempo virtual es el estimado por un modelo de federación. Un simulador secuencial en un PC no mide directamente el máximo de clientes que entrenan en paralelo. Deben mantenerse separados y calibrarse los supuestos antes de interpretar eficiencia.

## 11. Literatura identificada indirectamente

Se revisaron las cinco entradas de [references.bib](../../../references/references.bib) y la [matriz de literatura](../../papers/literature-matrix.csv): estas tres candidatas no figuraban en ellas al inicio. Se registran en la matriz con identificadores internos de seguimiento, campos bibliográficos no contrastados vacíos y estado de **candidata identificada mediante Yang; original no leído**. No se añade BibTeX ni se inventan títulos, DOI o URL.

| Identificación comunicada en Yang | Contenido que motiva la lectura | Relevancia | Estado y procedencia |
|---|---|---|---|
| Wang y Joshi (2019), AdaComm | Comunicación adaptativa; variar frecuencia de agregación y estudiar compromiso error-tiempo y convergencia respecto al wall-clock | Muy alta para comparar calidad y tiempo | Yang, §4.5, pp. 64–65; referencia indirecta, original y metadatos pendientes |
| Nishio y Yonetani (2018) | Selección según recursos, costes de cómputo/comunicación y presupuesto temporal | Alta para estudiar stragglers y cobertura | Yang, §4.4.2, p. 64, y §4.5; referencia indirecta, original y metadatos pendientes |
| Xie et al. (2019) | Optimización federada asíncrona; recepción sin barrera global y staleness de actualizaciones | Contextual | Yang, §4.5, pp. 64–65; referencia indirecta, original y metadatos pendientes |

Los años son los identificados en el material de Yang comunicado, no una nueva verificación de la edición final de cada publicación. *Staleness* indica antigüedad de una actualización respecto al estado que se utiliza al incorporarla. La asincronía queda fuera del escenario principal. AdaComm se describe como motivación de lectura, sin atribuirle una mejora cuantitativa, un teorema o garantía no inspeccionados. Las cuestiones de §4.6, pp. 66–67, se mantienen como contexto abierto; no se afirma haber extraído resultados específicos adicionales de esas páginas.

## 12. Autoevaluación: doce preguntas y respuestas de referencia

Los enunciados y soluciones desarrollan los doce ejercicios facilitados para esta jornada. **Son respuestas de referencia, no respuestas individuales del estudiante.** Todos los datos numéricos de los ejercicios son hipotéticos. Se incluyen las soluciones completas para permitir su consulta sin remitir a otros apartados.

### Pregunta 1. Definición matemática de HFL

**Enunciado:** Explica qué representa la ecuación $X_i=X_j$, $Y_i=Y_j$, $I_i\ne I_j$. ¿Implica que los datos sean IID?

**Respuesta de referencia:** Los participantes tienen espacios de características y etiquetas compatibles, pero conjuntos de identificadores diferentes. Es una partición horizontal por muestras. La igualdad de espacios no exige igualdad de distribuciones: dos hospitales pueden describir pacientes mediante las mismas variables y atender poblaciones con edades o proporciones de diagnósticos diferentes. Tampoco exige igual tamaño local. $I_i\ne I_j$ no obliga a que los conjuntos sean disjuntos: pueden compartir algunas entidades. HFL es compatible tanto con IID como con non-IID; determinar ese supuesto requiere información sobre generación o partición de datos, no solo el esquema.

**Fuente:** Yang, §4.1, ecuación (4.1), p. 49. Las precisiones sobre solapamiento y distribuciones son explicación matemática propia coherente con el día 12.

### Pregunta 2. Evaluación global

**Enunciado:** Tenemos dos clientes:

| Cliente | Muestras de test | Accuracy |
|---|---:|---:|
| A | 100 | 90 % |
| B | 900 | 80 % |

Calcula la media aritmética de las accuracies y la accuracy global ponderada por muestras. ¿Por qué son diferentes?

**Respuesta de referencia:** La media por cliente es $(90+80)/2=85\,\%$. A acierta $100\cdot0{,}9=90$ predicciones y B acierta $900\cdot0{,}8=720$. Por tanto,

$$
A_{\text{global}}=\frac{90+720}{100+900}
=\frac{810}{1000}=81\,\%.
$$

El 85 % asigna igual peso a cada cliente; el 81 % asigna igual peso a cada muestra de test. B contiene el 90 % de esas muestras, por lo que su menor accuracy tiene mayor influencia en el segundo promedio. Se usan tamaños de test $m_i$, no tamaños de entrenamiento $n_i$. La media macro-cliente no es una media macro entre clases.

**Fuente conceptual:** Yang, §4.2.3, pp. 54–55. Fórmulas y datos numéricos didácticos propios.

### Pregunta 3. FedSGD y FedAvg

**Enunciado:** Explica las diferencias entre ambos algoritmos y por qué FedAvg puede reducir la necesidad de comunicación.

**Respuesta de referencia:** FedSGD recoge gradientes calculados por los clientes a partir del modelo global común y realiza una actualización global con su combinación. FedAvg permite que cada cliente realice uno o varios pasos de entrenamiento antes de enviar el modelo final o la diferencia respecto al inicio común. Al agrupar pasos locales puede reducir comunicaciones para una cantidad dada de trabajo. Esto no demuestra que necesite menos rondas para una calidad determinada: más entrenamiento local puede alargar cada ronda, separar las trayectorias y alterar la calidad o la convergencia. La reducción de frecuencia de comunicación debe evaluarse junto con trabajo, costes y tiempo hasta una calidad común.

**Fuentes:** Yang, §§4.2.1 y 4.3.2, pp. 51–52 y 58–60; cautelas de interpretación propias.

### Pregunta 4. Equivalencia matemática

**Enunciado:** ¿Bajo qué condiciones promediar los gradientes es equivalente a promediar los modelos locales? ¿Por qué esta equivalencia no se mantiene necesariamente cuando realizamos múltiples pasos locales?

**Respuesta de referencia:** Los clientes deben partir del mismo modelo $w$, hacer un único paso con tasa $\eta$ común y utilizar en ambos procedimientos los mismos gradientes y los mismos pesos, que suman uno. Para cada cliente, $w_i=w-\eta g_i$. Así,

$$
\begin{aligned}
\sum_i p_iw_i
&=\sum_i p_i(w-\eta g_i)\\
&=w\sum_i p_i-\eta\sum_i p_i g_i
=w-\eta\sum_i p_i g_i.
\end{aligned}
$$

La media de modelos coincide con aplicar el gradiente ponderado al modelo inicial. No hace falta IID para esa identidad. Si los gradientes son estocásticos, se comparan las mismas realizaciones. Con múltiples pasos, los gradientes siguientes se calculan sobre modelos locales que han evolucionado de manera diferente; en general no equivalen a los gradientes de una secuencia global sincronizada. Existen casos particulares con equivalencia o cancelación, pero no una garantía general.

**Fuente conceptual:** Yang, ecuaciones (4.4)–(4.6), pp. 58–60. Demostración y precisión sobre IID propias.

### Pregunta 5. Hiperparámetros

**Enunciado:** Identifica los tres parámetros que Yang señala como responsables de controlar la cantidad de trabajo computacional en FedAvg. Explica qué efecto tiene cada uno.

**Respuesta de referencia:** La fracción de clientes $\rho$ o $C$ determina cuántos participantes se seleccionan y afecta al trabajo total, coordinación y cobertura de datos. Las épocas locales $S$ o $E$ determinan cuántos recorridos del dataset se hacen por ronda. El tamaño de minibatch $M$ o $B$ determina cuántas muestras intervienen en cada cálculo y condiciona el número de pasos por recorrido. Para igual $n_i$ y $E$, reducir $B$ suele aumentar el número de pasos bajo el recorrido convencional, pero el coste por paso también cambia. La tasa $\eta$ regula la magnitud de las actualizaciones y es fundamental, aunque no pertenece al conjunto de tres controles de trabajo enumerados en esa sección. No se confunde $S$ de Yang con el conjunto $S_t$ de clientes agregados.

**Fuente:** Yang, §4.3.2, p. 58; correspondencia de notación explicada en estos apuntes.

### Pregunta 6. Cálculo de pasos locales

**Enunciado:** Tenemos tres clientes que realizan cuatro épocas locales con un batch size de 32:

| Cliente | Muestras |
|---|---:|
| A | 3200 |
| B | 1600 |
| C | 800 |

¿Cuántos pasos locales realiza cada cliente? ¿Realizar las mismas épocas garantiza realizar el mismo trabajo?

**Respuesta de referencia:** Con una actualización por minibatch y tamaños divisibles por 32,

$$
\tau_A=4\frac{3200}{32}=4\cdot100=400,\quad
\tau_B=4\frac{1600}{32}=4\cdot50=200,\quad
\tau_C=4\frac{800}{32}=4\cdot25=100.
$$

El trabajo total contado en pasos es $400+200+100=700$. Las mismas épocas no implican igual número de pasos: los datasets grandes contienen más lotes por época. En este ejemplo no hay lote final incompleto. Bajo esos supuestos se procesan, contando recorridos repetidos, $4(3200+1600+800)=22400$ ejemplos. Pasos y ejemplos procesados son unidades diferentes, y ninguno determina por sí solo el tiempo de ejecución.

**Fuente conceptual:** Yang, §4.3.2, p. 60. Ejemplo matemático propio.

### Pregunta 7. Participación parcial

**Enunciado:** Tenemos cuatro clientes con 100, 200, 300 y 400 muestras. Durante una ronda participan únicamente B y D. ¿Qué pesos explícitos debemos utilizar si agregamos exclusivamente sus modelos mediante una media ponderada normalizada por muestras?

**Respuesta de referencia:** El total de todos los clientes es $100+200+300+400=1000$, pero el total de los agregados es $200+400=600$. Por tanto,

$$
q_B=\frac{200}{600}=\frac13\approx33{,}33\,\%,\qquad
q_D=\frac{400}{600}=\frac23\approx66{,}67\,\%,\qquad
q_B+q_D=1.
$$

Los pesos globales 20 % y 40 % suman 60 % y no construyen por sí solos una media exclusiva de esos dos modelos; requerirían otra regla declarada para el resto. Normalizar asegura una combinación convexa de los modelos recibidos, sin garantizar representatividad ni un estimador insesgado del gradiente del objetivo completo. A y C podrían quedar sistemáticamente excluidos. Aquí se usa $q_i$ para el peso que el enunciado denomina $p_i^t$, conservando $p_i$ para el objetivo global.

**Fuente conceptual:** Yang, algoritmo 4.1, p. 59; normalización y cautela sobre participación parcial son precisiones matemáticas propias.

### Pregunta 8. Ejercicio de FedSGD y FedAvg

**Enunciado:** El modelo global inicial es $w^t=10$, la tasa $\eta=0{,}1$ y dos clientes con igual cantidad de muestras calculan $g_A=-4$ y $g_B=2$.

A. Calcula el gradiente global ponderado. B. Calcula el nuevo modelo mediante FedSGD. C. Calcula los dos modelos locales tras un paso de SGD. D. Agrega ambos modelos mediante FedAvg y comprueba la equivalencia.

**Respuesta de referencia:** Ambos pesos son 0,5.

**A.** El gradiente ponderado es $g=0{,}5(-4)+0{,}5(2)=-2+1=-1$.

**B.** FedSGD obtiene $w^{t+1}=10-0{,}1(-1)=10{,}1$.

**C.** Los modelos locales son $w_A=10-0{,}1(-4)=10{,}4$ y $w_B=10-0{,}1(2)=9{,}8$.

**D.** FedAvg obtiene $0{,}5(10{,}4)+0{,}5(9{,}8)=5{,}2+4{,}9=10{,}1$. Con diferencias $\Delta_A=0{,}4$, $\Delta_B=-0{,}2$, también resulta $10+0{,}5(0{,}4)+0{,}5(-0{,}2)=10{,}1$. Los procedimientos coinciden porque usan el mismo inicio, un paso, la misma tasa y los mismos pesos y gradientes. El signo negativo de $g_A$ hace que el modelo de A aumente; no significa una tasa negativa.

**Fuentes conceptuales:** Yang, ecuaciones (4.4)–(4.6), pp. 58–60. Ejemplo propio, sin entrenamiento ejecutado.

### Pregunta 9. Influencia efectiva

**Enunciado:** Dos clientes con el mismo número de muestras realizan 100 y 10 pasos locales, respectivamente. ¿Por qué pueden tener una influencia efectiva diferente aunque sus pesos explícitos sean iguales? Relaciona la respuesta con $\Delta_i^t=-\eta\sum_{k=0}^{\tau_i^t-1}g_i^{t,k}$.

**Respuesta de referencia:** Con ambos participantes y el mismo número de muestras, los pesos son 0,5. El cliente de 100 pasos acumula 100 términos de gradiente, frente a los 10 del otro. Sus modelos finales y sus contribuciones $p_i\Delta_i^t$ pueden diferir en magnitud y dirección aunque los pesos no cambien. Si se aproximan los gradientes de trayectoria por $\nabla F_i(w^t)$,

$$
\Delta_i^t\approx-\eta\tau_i^t\nabla F_i(w^t),\qquad
p_i\Delta_i^t\approx-\eta p_i\tau_i^t\nabla F_i(w^t).
$$

El factor $p_i\tau_i^t$ no es el peso normalizado de FedAvg. No puede concluirse una actualización diez veces mayor: los gradientes pueden cambiar de módulo, dirección y compensarse, y los objetivos locales tampoco tienen por qué coincidir. Incluso con gradientes iniciales iguales, muchos pasos pueden invalidar la aproximación constante. La influencia efectiva describe el efecto de vectores dentro de la dinámica; no es una fracción escalar universal deducible de muestras y pasos.

**Procedencia:** elaboración matemática propia basada en SGD y FedAvg, con fundamento en Yang, §4.3.2, pp. 58–60, y repaso de semana 2, día 3. No se atribuye como resultado literal del libro.

### Pregunta 10. Óptimo global

**Enunciado:** En el ejemplo central se ha comprobado que es posible comenzar en el óptimo global y alejarse de él después de una ronda de FedAvg. ¿Por qué ocurre? ¿Ha sido necesario modificar los pesos explícitos para que aparezca este fenómeno?

**Respuesta de referencia:** En el ejemplo $F_A(w)=0{,}5(w-8)^2$, $F_B(w)=0{,}5(w-2)^2$ y $F(w)=0{,}5(w-5)^2+4{,}5$. El óptimo global es 5, donde el gradiente global es cero. Los gradientes locales no lo son: valen $-3$ y $+3$. Con un paso y tasa 0,1, los modelos 5,3 y 4,7 se promedian a 5, compensando las diferencias.

Con diez pasos en A y uno en B, las recurrencias dan $w_A(10)=8-3\cdot0{,}9^{10}=6{,}9539646797$ y $w_B(1)=2+3\cdot0{,}9=4{,}7$. Con los mismos pesos 0,5,

$$
w^{t+1}=5{,}82698233985,\qquad
F(w^{t+1})\approx4{,}8419498952>4{,}5.
$$

El cambio de trayectoria rompe la cancelación de actualizaciones finales. No se modifican pesos, objetivos, tasa, inicio ni participantes. Con diez pasos en ambos, el modelo B sería $3{,}0460353203$ y el promedio volvería a 5 por la simetría particular. Es una demostración sintética de posibilidad, no un fenómeno universal ni una prueba de superioridad de otro método. Tampoco identifica por una sola ronda el comportamiento asintótico.

**Procedencia:** ejemplo y demostración propios basados en SGD y FedAvg; conexión con el análisis de semana 2, día 3. No se atribuye este resultado numérico a Yang.

### Pregunta 11. Selección de clientes

**Enunciado:** ¿Por qué seleccionar exclusivamente a los clientes más rápidos puede resultar beneficioso temporalmente, pero perjudicial para el aprendizaje global?

**Respuesta de referencia:** Puede disminuir el máximo tiempo de los participantes requeridos y la espera en una ronda síncrona. Pero excluir sistemáticamente a lentos reduce cobertura y diversidad. Si la capacidad está relacionada con la distribución de sus datos, estos pueden quedar infrarrepresentados y el aprendizaje orientarse principalmente hacia los clientes rápidos. La normalización de pesos entre elegidos no elimina necesariamente el sesgo del mecanismo de selección.

Por ejemplo, con tiempos estimados 4, 7, 9, 15 y 23 s, un filtro simplificado de 10 s admite los tres primeros y excluye los dos últimos; no es el algoritmo completo de una publicación. Deben examinarse duración de ronda, representatividad, calidad global, rendimiento por cliente, convergencia y tiempo hasta una calidad común. No se afirma que toda selección rápida sea perjudicial: se identifica un riesgo que depende de los datos y de la política.

**Fuente conceptual:** Yang, §4.4.2, p. 64, referencia indirecta a Nishio y Yonetani. Las consecuencias sobre representatividad y el ejemplo son razonamientos metodológicos propios, no resultados contrastados del original.

### Pregunta 12. Razonamiento científico

**Enunciado:** Imagina una modificación de FedAvg que permite a todos los clientes entrenar durante el mismo intervalo de tiempo, independientemente de su velocidad. ¿Por qué no bastaría reducir la duración de cada ronda para concluir que el algoritmo es mejor? ¿Qué métricas y comparaciones necesitaríamos?

**Respuesta de referencia:** Un presupuesto temporal común puede reducir espera, pero permite que clientes de velocidades diferentes completen números distintos de pasos. Eso puede cambiar actualizaciones, trayectoria y calidad. Una ronda más rápida puede exigir más rondas, o no alcanzar una calidad comparable. La ventaja temporal tampoco es automática si comunicación o costes fijos dominan.

En el ejemplo hipotético, FedAvg convencional necesita $100\cdot30=3000$ s y el alternativo $250\cdot15=3750$ s para el mismo objetivo. Las rondas son un 50 % más cortas, pero el tiempo hasta el objetivo es un 25 % mayor: $(3750-3000)/3000=0{,}25$. No son tiempos medidos ni un resultado de un método implementado.

Como **candidatos de evaluación**, sin escoger todavía métricas definitivas o umbrales, habría que considerar:

1. Accuracy frente a rondas.
2. Loss frente a rondas.
3. Accuracy frente a tiempo acumulado.
4. Loss frente a tiempo acumulado.
5. Tiempo hasta alcanzar una calidad objetivo y casos que no la alcancen.
6. Rendimiento bajo un presupuesto temporal común.
7. Número total de pasos locales y ejemplos procesados cuando sea pertinente.
8. Número de rondas realizadas.
9. Duración media y distribución de tiempos de ronda.
10. Costes computacionales y comunicativos.
11. Variabilidad entre semillas.
12. Respuesta a diferentes niveles de heterogeneidad computacional.
13. Comportamiento bajo escenarios IID y non-IID controlados.

Se requieren baselines comparables, mismas condiciones que no se estudian, particiones y semillas reproducibles, presupuestos y criterios de parada explícitos. Igual tiempo, igual número de pasos e igual número de rondas son comparaciones distintas; deben declararse y no presentarse como equivalentes. El tiempo de CPU, el wall-clock de una ejecución en el PC y el tiempo virtual de clientes paralelos tampoco son intercambiables.

**Fuente conceptual:** Yang, §4.5, pp. 64–65, descripción indirecta de AdaComm y compromiso error-tiempo. El ejemplo y la propuesta de evaluación son propios, no resultados del original.

## 13. Registro real de la evaluación personal

Según la indicación del usuario, el estudiante decidió pasar directamente a documentación sin responder individualmente la autoevaluación.

| Elemento | Registro real |
|---|---|
| Preguntas propuestas | 12 |
| Respuestas de referencia documentadas | 12 |
| Preguntas respondidas individualmente por el estudiante | 0 |
| Calificación | No realizada |
| Dominio personal verificado mediante evaluación | No evaluado |

No se atribuyen al estudiante las soluciones, errores conceptuales ni resultados de aprendizaje que no se han observado. La omisión voluntaria de la evaluación limita la verificación del aprendizaje, pero no impide completar la documentación solicitada. Tampoco se certifica que se hayan completado todas las lecturas personales o las tres horas previstas. Los conocimientos desarrollados en el apunte son avances documentales, distintos del dominio personal verificado.

## 14. Glosario técnico

Las definiciones sintetizan conceptos de los fundamentos estudiados. «Influencia efectiva», «contribución ponderada» y «accuracy media por cliente» se explicitan en el sentido didáctico adoptado aquí; no designan un nuevo método ni una métrica universal de influencia.

| N.º | Término | Definición |
|---|---|---|
| 1 | Horizontal Federated Learning | Colaboración con partición por muestras y espacios de características/etiquetas compatibles; no presupone IID. |
| 2 | Federated optimization | Optimización coordinada de un objetivo con datos y cálculo locales sometidos a restricciones de participación y comunicación. |
| 3 | Distributed optimization | Optimización mediante varias unidades de cálculo que intercambian información según una arquitectura y un protocolo. |
| 4 | Finite-sum objective | Objetivo expresado como suma o promedio de pérdidas de un conjunto finito de observaciones. |
| 5 | Función objetivo local | Criterio $F_i$ construido con los datos del cliente $i$. |
| 6 | Función objetivo global | Criterio conjunto $F=\sum_i p_iF_i$ con pesos declarados. |
| 7 | Objetivo empírico | Criterio calculado sobre las observaciones finitas disponibles. |
| 8 | Objetivo poblacional | Esperanza de pérdida respecto a una distribución de datos. |
| 9 | FedSGD | Agregación de gradientes calculados en un modelo común para actualizarlo globalmente. |
| 10 | FedAvg | Entrenamiento local seguido de agregación ponderada de modelos o diferencias con referencia común. |
| 11 | Gradient averaging | Combinación ponderada de gradientes, con punto de evaluación y pesos especificados. |
| 12 | Model averaging | Combinación ponderada de vectores de parámetros compatibles. |
| 13 | Gradiente exacto | Derivada del objetivo considerado utilizando todos sus términos, cuando es diferenciable. |
| 14 | Gradiente estocástico | Estimador aleatorio del gradiente; su insesgadez depende del procedimiento de muestreo. |
| 15 | Learning rate | Factor que escala el paso de actualización del optimizador. |
| 16 | Minibatch | Subconjunto o lote de muestras utilizado en un cálculo de gradiente. |
| 17 | Época local | Recorrido convencional del dataset de un cliente, con política de lotes declarada. |
| 18 | Paso de optimización | Una actualización de los parámetros; no equivale necesariamente a un lote si hay acumulación u otras reglas. |
| 19 | Ronda global | Ciclo de coordinación, trabajo local y agregación bajo una política declarada. |
| 20 | Fracción de participación | Proporción de clientes seleccionados respecto al conjunto de referencia. |
| 21 | Participación completa | Contribución de todos los clientes del conjunto definido para el objetivo considerado. |
| 22 | Participación parcial | Agregación de contribuciones de un subconjunto de esos clientes. |
| 23 | Client selection | Política que decide qué clientes se invitan o aceptan según información y restricciones declaradas. |
| 24 | Peso explícito | Coeficiente asignado al combinar modelos o actualizaciones; en FedAvg por muestras depende de sus tamaños. |
| 25 | Actualización local | Diferencia $\Delta_i^t=w_i^{t,\tau_i^t}-w^t$ en la convención adoptada. |
| 26 | Contribución ponderada | Vector $q_i^t\Delta_i^t$ que interviene en la actualización global. |
| 27 | Influencia efectiva | Efecto de una contribución y su trayectoria sobre la dinámica conjunta; no se deduce de un único peso o de los pasos. |
| 28 | Client drift | Separación de trayectorias locales respecto a una dinámica o referencia global especificada. |
| 29 | Inconsistencia del objetivo | Desajuste entre el objetivo global deseado y el que refleja la dinámica o su solución bajo supuestos concretos. |
| 30 | Heterogeneidad computacional | Diferencias de recursos, velocidad o disponibilidad de cálculo entre clientes. |
| 31 | Heterogeneidad estadística | Diferencias entre distribuciones de datos de clientes, distintas del ruido por muestreo finito. |
| 32 | Trabajo local desigual | Cantidades diferentes de entrenamiento, medidas en pasos u otra unidad expresamente definida. |
| 33 | Straggler | Cliente cuyo resultado llega tarde respecto a la política de coordinación y puede retrasar la barrera. |
| 34 | Sesgo de selección | Desajuste sistemático entre la selección observada y la población u objetivo que se pretende representar. |
| 35 | Accuracy global | Fracción de predicciones correctas sobre la colección global de evaluación especificada. |
| 36 | Accuracy media por cliente | Media de accuracies locales; con pesos iguales responde por el cliente medio, no por la muestra media. |
| 37 | Matriz de confusión | Recuentos de predicciones frente a etiquetas verdaderas con clases y convenciones fijadas. |
| 38 | Wall-clock time | Tiempo transcurrido de una ejecución entre instantes definidos, distinto del uso acumulado de CPU. |
| 39 | Presupuesto temporal | Límite de tiempo definido para una tarea, ronda o comparación; requiere indicar qué costes incluye. |
| 40 | Time-to-accuracy | Tiempo hasta el primer alcance evaluado de una accuracy prefijada, con tratamiento explícito si no se alcanza. |
| 41 | Sketched updates | Actualizaciones calculadas y después representadas mediante una forma comprimida. |
| 42 | Structured updates | Actualizaciones cuya estructura admisible se restringe durante su obtención. |
| 43 | Quantization | Representación mediante un conjunto reducido de valores o menor precisión numérica. |
| 44 | Sparsification | Representación o transmisión de un subconjunto de componentes, con regla para los omitidos. |
| 45 | AdaComm | Trabajo identificado indirectamente en Yang sobre comunicación adaptativa y compromiso error-tiempo; original pendiente. |

## 15. Trazabilidad para la futura memoria

«Yang» en la columna de procedencia significa contenido del libro según los localizadores contrastados mediante ChatGPT y comunicados por el usuario; no inspección directa del PDF por Codex. Las demostraciones y resultados numéricos propios no se convierten en resultados del libro.

| Concepto | Fuente | Localizador impreso | Utilidad para el TFG | Procedencia del desarrollo |
|---|---|---|---|---|
| Definición de HFL | Yang | Ec. (4.1), p. 49; fig. 4.1, p. 50 | Delimitar organización de datos | Yang; precisión propia sobre solapamiento e IID |
| Cliente-servidor y pares | Yang | §§4.2.1–4.2.2, pp. 51–54; fig. 4.2, p. 51 | Separar arquitectura de sincronía | Yang; relación con el escenario del TFG |
| Evaluación global distribuida | Yang | §4.2.3, pp. 54–55 | Diseñar evaluación y cobertura | Yang; fórmulas, cautelas y ejemplos didácticos |
| Objetivo de suma finita | Yang | Ec. (4.2), p. 56 | Definir el criterio empírico | Yang, adaptado a $F$ |
| Objetivos local y global | Yang | Ec. (4.3), p. 57 | Ponderación por muestras | Yang; demostración algebraica propia |
| Agregación de gradientes | Yang | Ec. (4.4), p. 58 | Comprender FedSGD | Yang; precisión propia sobre IID y estimadores |
| Hiperparámetros | Yang | §4.3.2, p. 58 | Controlar trabajo y participación | Yang; correspondencia $\rho,S,M$ con $C,E,B$ |
| FedAvg | Yang | Alg. 4.1, p. 59 | Baseline candidato, sin selección | Yang; pseudocódigo adaptado y pesos parciales explicitados |
| Actualización y agregación de modelos | Yang | Ecs. (4.5)–(4.6), p. 60 | Formalizar la dinámica | Yang; equivalencias y telescopado propios |
| Número de pasos locales | Yang | §4.3.2, p. 60 | Separar épocas de pasos | Yang; precisión sobre divisibilidad y último lote |
| Secured FedAvg | Yang | §4.3.3, pp. 60–62; alg. 4.2, p. 61 | Contexto de protección de contribuciones | Yang y repaso del día 13; sin implementación |
| Eficiencia de comunicación | Yang | §4.4.1, pp. 62–64 | Distinguir bytes, pasos y frecuencia | Yang; síntesis conceptual, sin nueva línea obligatoria |
| Selección de clientes | Yang / Nishio y Yonetani | §4.4.2, p. 64 | Relacionar recursos, stragglers y cobertura | Referencia indirecta; ejemplo de elegibilidad propio |
| Compromiso error-tiempo | Yang / Wang y Joshi, AdaComm | §4.5, pp. 64–65 | Evaluar calidad respecto al tiempo | Referencia indirecta; comparación temporal propia |
| Asincronía y staleness | Yang / Xie et al. | §4.5, pp. 64–65 | Contextualizar límites del escenario síncrono | Referencia indirecta; fuera del foco principal |
| Efecto de pasos desiguales | Elaboración del proyecto | §§8–9 de este apunte; semana 2, día 3 | Distinguir peso explícito de dinámica efectiva | Demostraciones y ejemplo sintético propios |

## 16. Implicaciones científicas y cuestiones abiertas

### 16.1. Conocimientos documentados

El mismo número de épocas no garantiza los mismos pasos; la capacidad computacional tampoco determina por sí sola el trabajo asignado. Los pesos explícitos por muestras y el trabajo local actúan de maneras diferentes. La suma de gradientes exactos en el punto común reproduce el gradiente del objetivo empírico ponderado sin exigir IID, mientras múltiples trayectorias locales generalmente no reproducen una secuencia global sincronizada.

El ejemplo cuadrático demuestra que puede abandonarse un óptimo global con los pesos intactos al cambiar el trabajo local. Su alcance es limitado al problema y condiciones descritos. La aproximación $p_i\tau_i$ ayuda a interpretar una dinámica, pero no es un cambio de pesos de FedAvg ni una representación exacta general. Las trayectorias, la selección y la cobertura condicionan qué puede inferirse sobre el objetivo deseado.

La selección rápida puede reducir una ronda y simultáneamente alterar representatividad. Por ello, rondas y tiempo acumulado deben estudiarse junto con calidad, costes y variabilidad. Estas son implicaciones documentales, no una verificación del dominio personal, un resultado experimental o una mejora demostrada sobre FedAvg, FedProx o FedNova.

### 16.2. Preguntas pendientes, sin resolver artificialmente

1. ¿Cuándo aparece inconsistencia respecto al objetivo global y bajo qué definición y supuestos?
2. ¿Cómo formaliza FedNova el efecto del trabajo local desigual en su publicación original?
3. ¿Qué condiciones garantizan que una estrategia de agregación optimice el objetivo deseado?
4. ¿Cómo separar el efecto de la heterogeneidad computacional del volumen de datos?
5. ¿Cómo distinguir client drift e inconsistencia del objetivo en cada comparación?
6. ¿Cómo calibrar un modelo temporal realista y examinar su sensibilidad?
7. ¿Qué información adicional debería comunicar cada cliente y qué coste tendría?
8. ¿Cómo comparar métodos bajo presupuestos computacionales y temporales equivalentes?
9. ¿Qué interacción existe entre trabajo local desigual y heterogeneidad estadística?
10. ¿Qué contribución científica sencilla y justificable puede plantearse tras revisar antecedentes y consultar al tutor?

Las cuestiones complementan [questions.md](../../questions.md); muchas ya están recogidas allí. No se duplican como decisiones ni se formula una aportación original sin revisión. La lectura detallada de FedAvg, FedNova y las candidatas identificadas sigue pendiente; una formulación didáctica no sustituye esa revisión.

## 17. Seguimiento del proyecto

- Se crea este apunte y se actualiza [MEMORIA_PROYECTO_TFG.md](../../../MEMORIA_PROYECTO_TFG.md) para dar continuidad al día 14, separando documentación y evaluación personal.
- Se añaden únicamente las tres candidatas indirectas a la matriz existente. Se conservan las cinco entradas de BibTeX; la identificación de una obra no implica revisión de su original.
- Se revisan [scope.md](../../scope.md), [decisions.md](../../decisions.md) y [questions.md](../../questions.md). Sus límites y decisiones pendientes siguen siendo válidos; no requieren duplicar aquí los desarrollos ni modificar el alcance.
- Se mantiene el seguimiento con el tutor previsto para el **07/12/2026**. No constan envío, respuesta ni aprobación de propuestas metodológicas.
- No se seleccionan definitivamente algoritmos, modelos, datasets, framework, métricas o umbrales. No se implementa ni experimenta, no se instalan herramientas ni se modifica Serena, que ya estaba versionado.
- No se adelantan actividades del día 15. Durante la preparación inicial se conservaron los cambios sin añadir al índice, sin commit y sin push. La instrucción posterior de cierre autoriza versionar selectivamente este apunte, la memoria y la matriz tras validar y revisar el índice, seguido de `git push origin main` sin forzar ni reescribir el historial. El hash y la publicación se comprueban en Git y en el informe de cierre.

## 18. Validación documental y límites

Se comprueban por separado estructura y contenido: doce preguntas con sus doce soluciones de referencia, 45 términos del glosario, tablas y localizadores coherentes con el material aportado. La verificación de cálculos utiliza aritmética independiente de las cifras redondeadas del texto: accuracies, lotes, pesos parciales, actualización por un paso, recurrencias de los tres casos, diferencias, pérdidas y comparación temporal. Esa comprobación aritmética no es un experimento de entrenamiento.

Las demostraciones algebraicas se revisan bajo sus supuestos: partición de índices para la suma finita, pesos constantes para derivar, inicio común y suma uno para equivalencias de agregación, SGD sin momentum y tasa constante para telescopado, y gradientes aproximadamente constantes solo como aproximación. Se contrastan las soluciones cerradas con la recurrencia y la simetría del ejemplo, sin convertir esos casos en una garantía general.

Se revisan claves en BibTeX, enlaces internos y correspondencias de páginas comunicadas. **La verificación del original de Yang sigue atribuida a ChatGPT según el usuario**; no se afirma inspección directa por Codex ni contraste de los tres artículos candidatos. Sus metadatos quedan pendientes.

Los bloques LaTeX se revisan estructuralmente mediante delimitadores, grupos y entornos; los dos diagramas Mermaid mediante sus bloques, declaración y nodos/aristas. **No se han compilado las fórmulas ni renderizado los diagramas**; la validación estructural no demuestra su representación visual correcta en cada visor.

En la preparación y la validación previa al cierre se ejecutan `git status` y `git diff --check`. Mientras este apunte es nuevo y todavía no está versionado, se comprueba por separado con `git diff --no-index --check -- /dev/null research/notes/semana3/semana_03_dia_04.md`; el código 1 por diferencia de contenido se distingue de los diagnósticos de espacios. Antes de preparar el commit se verifica índice vacío, HEAD igual al commit de referencia y cambios limitados al apunte, la memoria y la matriz. El cierre exige revisar los tres contenidos completos del índice, excluir Serena, AGENTS.md y BibTeX, y verificar la publicación y sincronización sin forzar. Los avisos de acceso al archivo global de exclusiones de Git se distinguen de los errores de contenido; no se cambia esa configuración.

## 19. Referencias y lecturas pendientes

- **Yang, Q.; Liu, Y.; Cheng, Y.; Kang, Y.; Chen, T.; Yu, H. (2019).** *Federated Learning*. Morgan & Claypool Publishers. DOI registrado: `10.2200/S00960ED2V01Y201910AIM043`; clave `2019YangFederated`. Fuente principal: capítulo 4, pp. 49–67; verificación de localizadores comunicada mediante ChatGPT.
- **McMahan et al. (2017).** *Communication-Efficient Learning of Deep Networks from Decentralized Data*. Clave existente `pmlr-v54-mcmahan17a`. Referencia de FedAvg recuperada de jornadas anteriores, sin nueva lectura directa declarada en esta sesión ni atribución al original de las dudas de notación del libro.
- **Wang et al. (2020).** *Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization*. Clave existente `NEURIPS2020_564127c0`. Motivación para la futura lectura detallada de FedNova, sin extraer aquí garantías no estudiadas.
- **Candidatas indirectas:** Wang y Joshi (2019), AdaComm; Nishio y Yonetani (2018); Xie et al. (2019), según Yang, §§4.4.2–4.5. Originales y metadatos completos pendientes. No se crean citas primarias nuevas con identificadores no contrastados.

Se reutilizan los [metadatos existentes](../../../references/references.bib) y el seguimiento en la [matriz de literatura](../../papers/literature-matrix.csv). No se certifica que estas lecturas personales estén completadas.
