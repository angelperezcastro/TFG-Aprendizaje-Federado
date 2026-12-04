# Semana 4 — Día 2: Ficha técnica de FedAvg y trabajo local desigual

**Fase:** Revisión bibliográfica y preparación de la propuesta\
**Fecha planificada:** 15/12/2026\
**Fecha real de realización:** 04/12/2026\
**Jornada:** 17 de 121 previstas; semana 4, día de trabajo 2\
**Dedicación prevista:** 3 horas; no es un registro de horas reales\
**Referencia Git de partida:** `af300db023fcde0487f1bf561cf69fb6f9b984f2`\
**Estado:** estudio técnico documentado y revisión científica preliminar aprobada; implementación y reproducción pendientes. Día 17 cerrado documentalmente por instrucción expresa del usuario tras aprobar la actualización científica. No se cierra la semana 4 ni se aprueba el protocolo. Sin staging, commit ni push; versionado pendiente de autorización posterior.

## 1. Referencia bibliográfica, fuentes y procedencia

McMahan, H. Brendan; Moore, Eider; Ramage, Daniel; Hampson, Seth; Agüera y Arcas, Blaise (2017). *Communication-Efficient Learning of Deep Networks from Decentralized Data*. AISTATS 2017, Proceedings of Machine Learning Research, 54, 1273–1282.

- **Clave Better BibTeX:** `pmlr-v54-mcmahan17a`.
- **Identificador asociado del preprint:** `arXiv:1602.05629`; no se confunde su fecha con AISTATS 2017 ni su identificador con un DOI editorial.
- [Publicación oficial](https://proceedings.mlr.press/v54/mcmahan17a.html).
- [PDF original oficial](https://proceedings.mlr.press/v54/mcmahan17a/mcmahan17a.pdf).
- [Suplemento oficial, apéndice A](https://proceedings.mlr.press/v54/mcmahan17a/mcmahan17a-supp.pdf).
- [Matriz bibliográfica](../../papers/literature-matrix.csv), [BibTeX](../../../references/references.bib) y [antecedente del día 16](semana_04_dia_01.md).

Se revisaron las diez páginas del PDF original, incluidas las referencias, y la página del suplemento. Las páginas con algoritmo, figuras y tablas se inspeccionaron visualmente durante el estudio técnico. Ninguna parte de esos dos archivos quedó inaccesible. Los localizadores de esta ficha son **páginas PDF, contando la primera como 1**, no las páginas 1273–1282 del volumen. En esta consolidación se reutiliza la evidencia de la revisión anterior, sin repetir búsquedas bibliográficas, consultas OpenAlex ni auditorías externas.

Se aplican AGENTS.md y la skill local `literature-audit`: propuesta antes de modificar, revisión humana y aplicación posterior autorizada. El usuario comunica valoraciones externas de **9,6/10 para el informe técnico** y **9,8/10 para la propuesta de actualización**. No son notas del estudiante ni sustituyen la aprobación metodológica del tutor.

| Tipo de contenido | Significado y límite |
|---|---|
| Original | Formulación, configuración o resultado de McMahan et al. (2017) |
| Suplemento | Material adicional oficial del apéndice A |
| Derivación propia | Desarrollo matemático de este informe; no reivindica novedad científica |
| Ejemplo didáctico | Caso construido aquí, ajeno a los experimentos publicados |
| Interpretación preliminar | Implicación para el TFG todavía pendiente de contraste |
| Decisión metodológica candidata | Recomendación provisional, no protocolo definitivo |
| Pendiente | Información o validación que no debe darse por resuelta |

El estado aprobado para la fila de FedAvg es:

```text
estudio_tecnico_realizado; revision_cientifica_preliminar_aprobada; implementacion_y_reproduccion_pendientes
```

Describe el trabajo técnico documentado, no la superación de la autoevaluación personal. En el paso de incorporación científica no se actualizaron memoria persistente, decisiones, preguntas, scope ni BibTeX. El cierre documental posterior se registra en §16.4; conserva matriz, BibTeX y scope, y actualiza únicamente el contexto necesario.

## 2. Motivación, aportaciones y alcance

### 2.1. Problema original

El artículo estudia entrenamiento compartido con datos conservados en dispositivos, restricciones de comunicación y datos potencialmente non-IID y desbalanceados. Propone combinar SGD local y promedio iterativo para reducir rondas de comunicación. Sus aportaciones son el planteamiento del escenario, la selección de un algoritmo práctico y la evaluación empírica. No presenta una teoría general de convergencia bajo trabajo local desigual. **Evidencia:** introducción, PDF 1–2; §2, PDF 3–4; §3, PDF 5–8.

Frente al entorno de centro de datos descrito por los autores, destacan distribuciones locales diferentes, tamaños desiguales, muchos clientes y comunicaciones limitadas. La hipótesis operativa de que el cálculo local es relativamente barato motiva cambiar cálculo por comunicación. Esa premisa no debe trasladarse automáticamente a la CPU del TFG.

### 2.2. Supuestos y problemas excluidos

| Elemento | Tratamiento original y localizador |
|---|---|
| Coordinación | Síncrona, por rondas; §1, PDF 2 |
| Población y datos | K clientes y datasets locales fijos; §1, PDF 2 |
| Participación | Fracción aleatoria C por ronda; §1, PDF 2; algoritmo 1, PDF 5 |
| Objetivo | Riesgo empírico de suma finita, con interés en redes no convexas; ecuación (1), PDF 3 |
| Datos | Comparaciones IID/non-IID y desbalance; §3, PDF 5–8 |
| Fuera del alcance | Datasets cambiantes, disponibilidad correlacionada con datos y clientes que no responden o envían actualizaciones corruptas; §1, PDF 2 |
| Privacidad | Retención local no equivale a garantía formal; posibles filtraciones discutidas en PDF 2; garantías adicionales como trabajo futuro en §4, PDF 8 |

### 2.3. Relación con el TFG

**Interpretación preliminar propia:** nuestro interés central es separar capacidad computacional, cantidad de entrenamiento y agregación. En el artículo, comunicación, datos y cálculo local son parte del planteamiento general; no se aísla experimentalmente la velocidad heterogénea del hardware como variable principal.

| Aspecto | Consecuencia para nuestro estudio |
|---|---|
| Comunicación dominante en el planteamiento original | Medirla o modelarla, sin asumir ese dominio en una simulación CPU |
| Non-IID y desbalance | Separar distribución estadística y volumen, cruzándolos con trabajo local |
| Participación parcial | Introducirla con una convención explícita y sin confundirla con abandono |
| Cantidad de entrenamiento | Variable principal de estudio, con unidades y presupuestos definidos |
| Resultados por rondas | Complementarlos con trabajo y tiempo hasta calidad cuando se apruebe el protocolo |

No se selecciona una contribución, framework o conjunto definitivo de baselines. Las recomendaciones iniciales de participación completa y diseño factorial se mantienen provisionales.

## 3. Notación matemática y temporal

Se utiliza F para el objetivo global que el original denota f. Las numeraciones y símbolos adicionales de esta ficha son propios, salvo identificación expresa de una ecuación original.

| Símbolo | Definición |
|---|---|
| $K$ | Número total de clientes |
| $D_k$ | Dataset del cliente k |
| $n_k=\lvert D_k\rvert$ | Número de muestras locales, positivo |
| $n=\sum_k n_k$ | Total de muestras, contando sus apariciones en los datasets |
| $p_k=n_k/n$ | Peso global por muestras |
| $w\in\mathbb R^d$ | Vector de parámetros de dimensión d |
| $z$ y $\ell(w;z)$ | Muestra y pérdida individual |
| $F_k(w)$ y $F(w)$ | Objetivos empíricos local y global |
| $t$ y $S_t$ | Ronda y conjunto de participantes |
| $m_t=\lvert S_t\rvert$ | Número de participantes |
| $C$ | Fracción nominal de participación |
| $E$ y $B$ | Épocas locales enteras y tamaño nominal del minibatch |
| $\eta$ | Tasa de aprendizaje local común en las derivaciones básicas |
| $\tau_k^t$ | Número de actualizaciones locales efectivamente realizadas |
| $w_k^{t,j}$ | Modelo del cliente k después de j pasos de la ronda t |
| $u_k^t=w_k^{t,\tau_k^t}$ | Modelo local final; este símbolo no se reutiliza para tiempos |
| $\Delta_k^t=u_k^t-w^t$ | Diferencia respecto al modelo global recibido |
| $\mathcal B_{k,j}^t$ | Minibatch utilizado en el paso j |
| $g_{k,j}^t(w)$ | Gradiente medio del minibatch correspondiente |
| $P_t=\sum_{k\in S_t}p_k$ | Masa global de muestras situada en los participantes |
| $\alpha_k^t$ | Peso de una agregación genérica |
| $\bar\tau^t=\sum_kp_k\tau_k^t$ | Promedio ponderado de pasos |
| $q_k^t=p_k\tau_k^t/\bar\tau^t$ | Coeficiente efectivo de la aproximación por gradientes iniciales |
| $v_k$ | Velocidad efectiva idealizada, en pasos/s |
| $T_{\mathrm{dist}}^t$ | Tiempo de distribución del modelo |
| $T_{\mathrm{calc},k}^t$ | Tiempo de cálculo del cliente k |
| $T_{\mathrm{sub},k}^t$ | Tiempo de subida de su contribución |
| $T_{\mathrm{agg}}^t$ | Tiempo de agregación en el servidor |
| $T_{\mathrm{ronda}}^{t,\mathrm{virt}}$ | Duración virtual de la ronda bajo el modelo declarado |

En las cuadráticas, $h_k>0$ es la curvatura, $a_k$ el mínimo local y $r_k=1-\eta h_k$. Estos símbolos no se confunden con tasas de participación o pesos.

## 4. Formulación de FedSGD, FedAvg y derivaciones

### 4.1. Objetivo global y ponderación

**Original:** ecuación (1) y reescritura por clientes, PDF 3. Con nuestra notación:

$$
F_k(w)=\frac1{n_k}\sum_{z\in D_k}\ell(w;z),\qquad
F(w)=\frac1n\sum_{k=1}^{K}\sum_{z\in D_k}\ell(w;z).
$$

**Derivación propia:**

$$
F(w)=\sum_{k=1}^{K}\frac{n_k}{n}
\left[\frac1{n_k}\sum_{z\in D_k}\ell(w;z)\right]
=\sum_{k=1}^{K}p_kF_k(w),
\qquad \sum_kp_k=1.
$$

Cada aparición de una muestra recibe igual importancia en el objetivo. Si existen duplicados o solapamientos, esta igualdad cuenta multiplicidades; no demuestra que las observaciones sean únicas.

El promedio uniforme entre clientes es otro criterio:

$$
F_{\mathrm{clientes}}(w)=\frac1K\sum_kF_k(w).
$$

Coincide con el objetivo por muestras si todos los tamaños son iguales; con tamaños diferentes, no en general. Elegir uno u otro implica definir qué se desea optimizar.

### 4.2. Gradiente global

**Derivación propia**, suponiendo diferenciabilidad:

$$
\nabla F(w)=\sum_kp_k\nabla F_k(w).
$$

Todos los gradientes se evalúan en el mismo punto. Promediar gradientes evaluados en modelos locales diferentes no produce, en general, el gradiente global en un modelo común.

### 4.3. FedSGD con participación completa

La construcción y equivalencia con promediar modelos después de un paso local se explican en §2, PDF 4:

$$
g_k^t=\nabla F_k(w^t),\qquad
w^{t+1}=w^t-\eta\sum_kp_kg_k^t
=w^t-\eta\nabla F(w^t).
$$

Si cada cliente calcula $u_k^t=w^t-\eta g_k^t$, entonces:

$$
\sum_kp_ku_k^t
=\left(\sum_kp_k\right)w^t-\eta\sum_kp_kg_k^t
=w^t-\eta\nabla F(w^t).
$$

Con C=1, el gradiente usa todos los datasets y corresponde al gradiente completo del objetivo empírico. Con participación parcial hay aleatoriedad de selección y deben especificarse pesos y muestreo (§5).

### 4.4. Minibatch SGD local y telescopado

**Notación y desarrollo propios a partir de la actualización del algoritmo 1, PDF 5:**

$$
g_{k,j}^t(w)=\frac1{\lvert\mathcal B_{k,j}^t\rvert}
\sum_{z\in\mathcal B_{k,j}^t}\nabla\ell(w;z),
\qquad w_k^{t,0}=w^t,
$$

$$
w_k^{t,j+1}=w_k^{t,j}-\eta g_{k,j}^t(w_k^{t,j}).
$$

Sumando las diferencias sucesivas:

$$
\Delta_k^t=w_k^{t,\tau_k^t}-w_k^{t,0}
=-\eta\sum_{j=0}^{\tau_k^t-1}g_{k,j}^t(w_k^{t,j}).
$$

Es una identidad exacta de la actualización escrita. Sustituir todos esos gradientes por uno inicial es una aproximación posterior, no parte del telescopado.

### 4.5. Parámetros frente a diferencias

**Derivación propia:** para una colección de modelos finales con diferencias respecto al mismo $w^t$:

$$
\sum_k\alpha_k^tu_k^t
=w^t\sum_k\alpha_k^t+\sum_k\alpha_k^t\Delta_k^t.
$$

Por tanto, si $\sum_k\alpha_k^t=1$:

$$
w^{t+1}=\sum_k\alpha_k^tu_k^t
\quad\Longleftrightarrow\quad
w^{t+1}=w^t+\sum_k\alpha_k^t\Delta_k^t.
$$

Se requieren el mismo modelo base, los mismos modelos finales y pesos, y suma de pesos uno. La identidad no exige un optimizador concreto. Si la suma es $P_t<1$, las expresiones difieren en $(1-P_t)w^t$; no se pueden intercambiar silenciosamente.

### 4.6. Condiciones de reducción a FedSGD

**Original:** E=1 y B=infinito, entendido como todo el dataset local en un solo lote; §2, PDF 4. La equivalencia exige además modelo inicial, participantes, tasa y convención de agregación consistentes.

Una época por sí sola puede contener muchos pasos. Un único paso sobre un minibatch pequeño tampoco reproduce necesariamente el FedSGD definido con todo el dataset local. Tasas diferentes entre clientes o reglas de agregación distintas requieren otro análisis; no se cubren con esta equivalencia básica.

## 5. Algoritmo y participación parcial

### 5.1. Texto, pseudocódigo y límite de la evidencia

El algoritmo 1, PDF 5, selecciona $S_t$, ejecuta ClientUpdate para sus integrantes y escribe el sumatorio:

$$
w^{t+1}=\sum_{k=1}^{K}\frac{n_k}{n}w_k^{t+1}.
$$

Ese bloque no define los modelos finales de los ausentes ni escribe expresamente una renormalización sobre los participantes. La descripción textual de **FedSGD**, §2, PDF 4, habla de calcular el gradiente de la pérdida sobre todos los datos de los clientes seleccionados.

**Interpretación matemática propia apoyada por ese texto:** si se trata de la pérdida media de sus muestras reunidas, con $n_{S_t}=\sum_{k\in S_t}n_k$:

$$
F_{S_t}(w)=\frac1{n_{S_t}}\sum_{k\in S_t}\sum_{z\in D_k}\ell(w;z)
=\sum_{k\in S_t}\frac{n_k}{n_{S_t}}F_k(w).
$$

Su gradiente usa pesos normalizados entre participantes. Esto **apoya esa lectura**, especialmente para FedSGD y su equivalencia con FedAvg cuando E=1 y B=infinito, pero no demuestra inequívocamente qué convención se ejecutó en todos los experimentos. El suplemento tampoco proporciona esa resolución. La implementación histórica permanece pendiente de verificar.

### 5.2. Pseudocódigo explicativo del original

Esta es una reescritura didáctica, con índice temporal homogeneizado desde cero. No es una implementación ni sustituye la notación original:

```text
Inicializar el modelo global w^0.
Para cada ronda t:
    m <- max(C*K, 1)
    Seleccionar aleatoriamente S_t con m clientes.
    Para cada k de S_t, en paralelo:
        Iniciar el modelo local en w^t.
        Dividir el dataset local en minibatches de tamano B.
        Repetir E epocas:
            Recorrer los minibatches y aplicar un paso SGD por lote.
        Devolver el modelo final u_k^t.
    Agregar con el sumatorio publicado sobre k = 1,...,K.
    El bloque no especifica u_k^t para k fuera de S_t.
```

El redondeo de CK cuando no es entero no se define ahí. El pseudocódigo tampoco debe leerse como especificación exhaustiva de barajado o del último minibatch.

### 5.3. Tres reglas caracterizadas

**Derivaciones propias**, suponiendo $P_t>0$ y modelos recibidos $u_k^t=w^t+\Delta_k^t$.

**A. Media normalizada entre participantes:**

$$
N_t=\sum_{k\in S_t}\frac{p_k}{P_t}u_k^t
=w^t+\frac1{P_t}\sum_{k\in S_t}p_k\Delta_k^t.
$$

Es una combinación convexa de modelos recibidos. Es la alternativa apoyada por la lectura textual anterior de FedSGD, no una confirmación de toda implementación histórica.

**B. Pesos globales sobre modelos, sin compensación:**

$$
Z_t=\sum_{k\in S_t}p_ku_k^t
=P_tw^t+\sum_{k\in S_t}p_k\Delta_k^t.
$$

Si todos devuelven exactamente el modelo recibido, $Z_t=P_tw^t$: puede modificar el modelo incluso sin entrenamiento. Los pesos suman menos de uno.

**C. Ausentes conservando el modelo global:** se define $u_k^t=w^t$ para $k\notin S_t$:

$$
R_t=\sum_{k\in S_t}p_ku_k^t+(1-P_t)w^t
=w^t+\sum_{k\in S_t}p_k\Delta_k^t.
$$

Es equivalente a aplicar pesos globales a las diferencias conservando el modelo base. Conservar otro modelo local antiguo sería otra regla con información obsoleta; no se asume aquí.

### 5.4. Equivalencias y diferencias

$$
Z_t=P_tN_t,\qquad
R_t=(1-P_t)w^t+P_tN_t,
\qquad R_t-w^t=P_t(N_t-w^t).
$$

| Comparación | Condición de igualdad |
|---|---|
| Las tres reglas | P_t=1 |
| A y C | Además, cuando N_t=w^t |
| A y B | Además, cuando N_t es el vector cero |
| B y C | Además, cuando w^t es el vector cero |

Las condiciones adicionales se refieren a esa ronda. Con los mismos desplazamientos locales, C escala el desplazamiento de A por P_t; no establece equivalencia general de dinámicas, especialmente si P_t varía o se correlaciona con las actualizaciones.

### 5.5. Contraejemplo de insesgadez

**Ejemplo matemático propio:** dos clientes con $p_1=0{,}1$ y $p_2=0{,}9$; se elige uno uniformemente. Al normalizar al único participante se le asigna peso uno:

$$
\mathbb E[\widehat g]=\tfrac12g_1+\tfrac12g_2,
\qquad \nabla F=0{,}1g_1+0{,}9g_2.
$$

No coinciden en general. Por ejemplo, si $g_1=0$ y $g_2=10$, la esperanza es 5 y el gradiente global es 9. Normalizar no garantiza por sí solo insesgadez.

La nota al pie 2, PDF 4, afirma insesgadez en su construcción de FedSGD. No se traslada automáticamente a cualquier combinación de muestreo y normalización que añadamos. Con tamaños iguales y muestreo uniforme de un subconjunto de tamaño fijo, la media de gradientes de un paso sí tiene la insesgadez correspondiente; esa condición es distinta del contraejemplo con tamaños desiguales.

### 5.6. Convención provisional candidata

Comenzar con participación completa elimina la ambigüedad y ayuda a aislar trabajo desigual. Si después se introduce participación parcial, debe declararse la regla y el objetivo del muestreo. La media A es explícita y verificable; la regla C debe identificarse como actualización por diferencias con pesos globales. La regla B introduce una contracción y no se usaría como promedio sin justificarla.

Una adaptación provisional A se expresaría así, sin atribuirla literalmente al algoritmo original:

```text
Elegir y declarar una regla entera para m, por ejemplo max(1, floor(C*K)).
Seleccionar S_t y ejecutar las actualizaciones locales declaradas.
n_S <- suma de n_k para k en S_t.
w^(t+1) <- suma de (n_k/n_S)*u_k^t para k en S_t.
```

Son recomendaciones pendientes de protocolo, no una decisión definitiva ni una resolución del código histórico.

## 6. Hiperparámetros y unidades de trabajo

| Parámetro | Efecto que debe distinguirse |
|---|---|
| K | Población total; no equivale a participantes por ronda |
| C | Fracción nominal de participación; no cantidad de entrenamiento local |
| E | Recorridos del dataset local |
| B | Ejemplos de un cálculo de gradiente; también afecta al coste de cada paso |
| eta | Magnitud de actualización y separación de trayectorias |
| n_k | Peso global y cantidad de minibatches por época |
| tau_k | Actualizaciones efectivamente realizadas |

### 6.1. Épocas, lotes y pasos

**Derivación propia**, para E entero y un paso por lote:

$$
\tau_k=E\frac{n_k}{B}\quad\text{si }B\mid n_k;
\qquad
\tau_k=E\left\lceil\frac{n_k}{B}\right\rceil
\quad\text{si se conserva el último lote};
$$

$$
\tau_k=E\left\lfloor\frac{n_k}{B}\right\rfloor
\quad\text{si se descarta el último lote}.
$$

Con $n_k=13$, B=5 y E=2:

| Política | Pasos | Apariciones de ejemplos procesadas |
|---|---:|---:|
| Conservar último lote | 6 | 26 |
| Descartarlo | 4 | 20 |

Si $n_k<B$, descartar puede producir cero pasos. Conservar lotes incompletos requiere usar su tamaño real al calcular la pérdida media. El artículo escribe $u_k=En_k/B$ (§2, PDF 4), usando u para número de actualizaciones; en esta ficha se reserva tau a esa cantidad y u al modelo final. La expresión original no desarrolla los casos de redondeo. Su B=infinito significa un lote completo, no sustituir infinito en la división.

### 6.2. Pasos y ejemplos no son lo mismo

Con $n_k=600$:

$$
(E=1,B=10)\Rightarrow\tau_k=60,\quad600\text{ ejemplos};
$$

$$
(E=5,B=50)\Rightarrow\tau_k=60,\quad3000\text{ ejemplos}.
$$

Igual número de pasos no implica igual exposición a datos ni igual coste de cálculo. La cantidad exacta de ejemplos procesados se obtiene sumando los tamaños reales de los minibatches, contando repeticiones.

### 6.3. Velocidad y plazo

En un modelo idealizado con velocidad efectiva constante $v_k$:

$$
T_{\mathrm{calc},k}^t\approx\frac{\tau_k^t}{v_k},
\qquad \tau_k^t\approx\lfloor v_kT\rfloor
$$

para un plazo de cálculo común T, si se omiten otros costes. La velocidad depende potencialmente del modelo, B, hardware y carga. Iguales épocas, pasos, ejemplos y tiempos representan restricciones diferentes; ninguna debe sustituir a otra sin declararlo.

## 7. Configuración experimental del artículo

**Evidencia:** §3, PDF 5–8; figuras 1–5, tablas 1–3 y suplemento A.

| Dataset | Arquitectura | Clientes, muestras y partición | Participación |
|---|---|---|---|
| MNIST | MLP 2NN: dos capas de 200 unidades ReLU, 199.210 parámetros; CNN: convoluciones 5x5 con 32 y 64 canales y pooling, capa de 512 unidades, 1.663.370 parámetros | 100 clientes, 600 muestras cada uno. IID aleatorio; non-IID: ordenar etiquetas, crear 200 fragmentos de 300 y asignar dos por cliente. Ambos casos principales son balanceados | C variable; habitualmente 0,1 |
| Shakespeare | LSTM de caracteres: embedding 8, dos capas de 256 unidades, secuencias de 80; 866.578 parámetros | 1.146 clientes por obra/personaje; partición natural desbalanceada y versión IID balanceada. División cronológica por personaje: 80 % inicial de líneas para entrenamiento y 20 % restante para test, redondeado según el texto | C=0,1 en figuras 2–3 |
| CIFAR-10 | CNN del tutorial TensorFlow citado: dos convoluciones, dos capas completamente conectadas y transformación final; aproximadamente un millón de parámetros | 50.000 imágenes de entrenamiento y 10.000 de test; diez clases, 32x32 RGB. 100 clientes, 500 muestras de entrenamiento y 100 de test por cliente; IID balanceado | Diez clientes por ronda |
| Texto de red social | LSTM de 256 unidades, embeddings de entrada/salida de 192, vocabulario 10.000, secuencias de 10; 4.950.544 parámetros | Diez millones de publicaciones, más de 500.000 clientes por autor; máximo 5.000 palabras por cliente. Test: 100.000 publicaciones de autores distintos de los de entrenamiento | 200 clientes por ronda |

En Shakespeare se describen 3.564.579 caracteres de entrenamiento y 870.014 de test. La partición natural no es simplemente un muestreo aleatorio de líneas. La arquitectura de caracteres de FedAvg no se confunde con la usada posteriormente en FedProx.

En CIFAR-10 se describen recorte a 24x24, volteo horizontal aleatorio, ajustes de contraste y brillo y blanqueamiento. Los detalles restantes del tutorial y su versión no se han inspeccionado para reproducir la arquitectura. Para el modelo social no se presume disponibilidad reproducible del corpus por ser publicaciones públicas.

### 7.1. Selección de tasas y criterio de umbral

El texto de §3, PDF 6, describe búsquedas normalmente de 11–13 tasas, con rejillas multiplicativas de resolución $10^{1/3}$ o $10^{1/6}$, comprobando que los mejores valores no quedaran en sus extremos. Salvo indicación contraria, selecciona el valor de mejor rendimiento para cada posición del eje horizontal. Para contar rondas hasta un umbral toma la mejor exactitud histórica y aplica interpolación lineal.

| Comprobado en la fuente | Interpretación o pendiente |
|---|---|
| Selección de tasa por valor del eje horizontal, salvo excepciones | Puede formar una envolvente de ejecuciones, no una única trayectoria con tasa fija |
| Mejor exactitud histórica para el criterio descrito | La monotonización oculta retrocesos de la curva original |
| Interpolación lineal entre evaluaciones | Un umbral reportado no implica evaluación exacta en esa ronda |
| Figura 3 con tasa fija y sin forzar monotonía | No aplicar automáticamente a esa figura el tratamiento de otras curvas |
| Figura 5 monotonizada; figura 10 del suplemento con evaluación cada 20 rondas | Conservar la diferencia entre curva procesada y evaluaciones observadas |
| Más de 2.000 modelos entrenados en el estudio descrito | No equivale a 2.000 repeticiones independientes de cada configuración |
| No se localizó especificación sistemática de semillas y réplicas para todo el estudio | No afirmar ausencia total ni inventar un número de semillas |

Quedan pendientes el protocolo completo de selección y separación de datos, tasas exactas por configuración, datos brutos e incertidumbre entre ejecuciones. La posible selección sobre métricas de test merece revisión; no se inventa una validación independiente no descrita en la evidencia consultada. Una reproducción debe distinguir último modelo, mejor modelo observado, envolvente y umbral interpolado.

## 8. Análisis individual de figuras, tablas y suplemento

Cada bloque distingue configuración, controles, observación, interpretación de los autores y límites propios. Los resultados pertenecen a los artículos, no a experimentos del TFG. Los cocientes de rondas se recalcularon mediante Python estándar.

### 8.1. Figura 1 — Inicialización y promedio de parámetros

**Localizador:** §2, PDF 4.

- **Pregunta:** cómo afecta la inicialización a la interpolación entre dos modelos.
- **Configuración:** MNIST 2NN; dos subconjuntos IID disjuntos de 600 muestras; B=50, eta=0,1, 240 pasos, equivalentes a 20 épocas en ese caso.
- **Control:** se comparan inicializaciones independientes y compartidas manteniendo la configuración descrita.
- **Resultado observado:** se evalúan 50 posiciones de interpolación entre -0,2 y 1,2. Con inicio común, el promedio reduce la pérdida respecto a los modelos parentales; la escala vertical cambia entre paneles.
- **Interpretación de autores:** apoya la intuición de iniciar cada ronda desde un modelo compartido.
- **Límite propio:** dos modelos y una trayectoria de interpolación no demuestran una propiedad universal de redes no convexas; no se interpretan posiciones fuera de [0,1] como promedios convexos.
- **TFG:** conservar inicio común y separar esa condición de la desigualdad posterior de trabajo.

### 8.2. Tabla 1 — Fracción de clientes

**Localizador:** §3, PDF 5.

- **Pregunta:** efecto de C en las rondas hasta exactitud objetivo.
- **Configuración:** MNIST 2NN con E=1 y CNN con E=5; comparación de B=infinito y B=10.
- **Controles:** arquitectura, partición, E y B dentro de cada bloque; eta ajustada conforme al procedimiento descrito.
- **Resultados:** rondas para 97 % en 2NN y 99 % en CNN. C=0 significa un cliente por ronda, no cero participantes.

| C | Clientes | 2NN IID, B=infinito | 2NN IID, B=10 | 2NN non-IID, B=infinito | 2NN non-IID, B=10 |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1455 | 316 | 4278 | 3275 |
| 0,1 | 10 | 1474 | 87 | 1796 | 664 |
| 0,2 | 20 | 1658 | 77 | 1528 | 619 |
| 0,5 | 50 | — | 75 | — | 443 |
| 1 | 100 | — | 70 | — | 380 |

| C | Clientes | CNN IID, B=infinito | CNN IID, B=10 | CNN non-IID, B=infinito | CNN non-IID, B=10 |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 387 | 50 | 1181 | 956 |
| 0,1 | 10 | 339 | 18 | 1100 | 206 |
| 0,2 | 20 | 337 | 18 | 978 | 200 |
| 0,5 | 50 | 164 | 18 | 1067 | 261 |
| 1 | 100 | 246 | 16 | — | 97 |

- **Interpretación de autores:** adoptan C=0,1 como compromiso para buena parte del estudio.
- **Límites propios:** más participantes no mejora monótonamente todos los casos y aumenta el trabajo agregado. Los guiones indican objetivos no alcanzados en el presupuesto de las ejecuciones, no imposibilidad matemática ni tiempo físico medido. B=infinito con E=5 en el bloque CNN no es el FedSGD de un paso.
- **TFG:** declarar el presupuesto al comparar participación, y no confundir esta tabla con la referencia E=1 de la tabla 2.

### 8.3. Tabla 2 — Más cálculo local por ronda

**Localizador:** §3, PDF 6.

- **Pregunta:** efecto de E y B sobre rondas hasta calidad común.
- **Configuración/control:** C=0,1; MNIST CNN y Shakespeare LSTM; tasas ajustadas. La columna u del original es una descripción del trabajo medio, no tiempo.

| MNIST CNN, objetivo 99 % | E | B | u | Rondas IID | Rondas non-IID |
|---|---:|---:|---:|---:|---:|
| FedSGD | 1 | infinito | 1 | 626 | 483 |
| FedAvg | 5 | infinito | 5 | 179 | 1000 |
| FedAvg | 1 | 50 | 12 | 65 | 600 |
| FedAvg | 20 | infinito | 20 | 234 | 672 |
| FedAvg | 1 | 10 | 60 | 34 | 350 |
| FedAvg | 5 | 50 | 60 | 29 | 334 |
| FedAvg | 20 | 50 | 240 | 32 | 426 |
| FedAvg | 5 | 10 | 300 | 20 | 229 |
| FedAvg | 20 | 10 | 1200 | 18 | 173 |

| Shakespeare LSTM, objetivo 54 % | E | B | u | Rondas IID | Rondas non-IID |
|---|---:|---:|---:|---:|---:|
| FedSGD | 1 | infinito | 1,0 | 2488 | 3906 |
| FedAvg | 1 | 50 | 1,5 | 1635 | 549 |
| FedAvg | 5 | infinito | 5,0 | 613 | 597 |
| FedAvg | 1 | 10 | 7,4 | 460 | 164 |
| FedAvg | 5 | 50 | 7,4 | 401 | 152 |
| FedAvg | 5 | 10 | 37,1 | 192 | 41 |

Resultados seleccionados y cocientes propios:

$$
626/18\approx34{,}8,\qquad483/173\approx2{,}8,
\qquad2488/192\approx13{,}0,\qquad3906/41\approx95{,}3.
$$

- **Interpretación de autores:** aumentar cálculo local puede reducir mucho la comunicación. Para Shakespeare plantean la utilidad de clientes grandes como conjetura explicativa, no mecanismo demostrado de forma aislada.
- **Límites propios:** las filas non-IID con 1000, 600 o 672 rondas son peores que la referencia de 483. Igual u no implica iguales ejemplos, como muestra §6.2. Los valores medios fraccionarios de u no son conteos individuales exactos; dependen de la descripción idealizada del artículo.
- **TFG:** conservar resultados negativos y separar rondas, pasos, exposición a datos y coste. Los factores no son aceleraciones temporales.

### 8.4. Figura 2 — Curvas de exactitud y particiones

**Localizador:** §3, PDF 6; discusión en PDF 7.

- **Pregunta:** interacción de cálculo local y partición estadística.
- **Configuración:** MNIST CNN y Shakespeare, cada uno en versión IID y non-IID; C=0,1.
- **Controles:** comparación de pares (E,B) y eta optimizada; líneas de referencia para 99 % y 54 % de la tabla 2.
- **Resultado:** curvas con reducciones de rondas dependientes de tarea y configuración; la mejora non-IID de Shakespeare no se reproduce con igual magnitud en MNIST.
- **Interpretación de autores:** robustez empírica y conjetura sobre beneficio de clientes grandes en Shakespeare.
- **Límites propios:** no prueba que non-IID sea intrínsecamente beneficioso; se combinan características de distribución y volumen. La curva procesada puede seleccionar distintas ejecuciones.
- **TFG:** cruzar factores sin atribuir conjuntamente sus efectos a la etiqueta non-IID.

El texto de PDF 7 también informa, para el CNN, de 99,22 % con FedSGD tras 1200 rondas, sin mejora adicional indicada hasta 6000, y 99,44 % con FedAvg, B=10 y E=20, tras 300 rondas. Su posible efecto regularizador se presenta como conjetura de los autores, no garantía general.

### 8.5. Figura 3 — Muchas épocas locales

**Localizador:** §3, PDF 7, incluida nota al pie 6.

- **Pregunta:** si aumentar E puede perjudicar la optimización.
- **Configuración:** Shakespeare LSTM, B=10, C=0,1, eta=1,47.
- **Controles:** tasa fija, comparación de E y curvas sin forzar monotonía.
- **Resultado:** determinadas configuraciones de E elevado se estancan o divergen.
- **Interpretación de autores:** considerar reducir trabajo local durante el entrenamiento.
- **Límites propios:** no todas las configuraciones/tasas se ejecutaron durante el mismo recorrido completo; no es una afirmación universal sobre E. El contraste con MNIST CNN del suplemento importa.
- **TFG:** estudiar la interacción entre tasa, trabajo y fase de entrenamiento; no excluir configuraciones desfavorables por conveniencia.

### 8.6. Figura 4 — CIFAR-10 frente a rondas

**Localizador:** §3, PDF 7.

- **Pregunta:** comparación de FedAvg con FedSGD.
- **Configuración:** CIFAR-10 IID; FedAvg E=5, B=50.
- **Controles:** arquitectura y partición; se ajustan tasa inicial y decaimiento.
- **Datos:** tasas iniciales mostradas de FedAvg: 0,05, 0,15 y 0,25; FedSGD: 0,45, 0,6 y 0,7. Decaimientos por ronda: 0,99 y 0,9934, respectivamente.
- **Interpretación de autores:** FedAvg alcanza antes, en rondas, los niveles considerados.
- **Límites propios:** las rondas contienen cantidades distintas de cálculo y los calendarios de tasa son diferentes; no demuestra ahorro temporal equivalente.
- **TFG:** acompañar rondas con trabajo y tiempo hasta calidad.

### 8.7. Tabla 3 — CIFAR-10 y denominadores de comparación

**Localizador:** §3, PDF 8.

| Método | Rondas para 80 % | Rondas para 82 % | Rondas para 85 % |
|---|---:|---:|---:|
| SGD | 18.000 | 31.000 | 99.000 |
| FedSGD | 3750 | 6600 | N/A |
| FedAvg | 280 | 630 | 2000 |

- **Pregunta:** rondas para tres calidades comunes.
- **Configuración:** SGD con lote 100; FedSGD/FedAvg con C=0,1; FedAvg E=5, B=50.
- **Controles:** dataset, modelo y umbral dentro de cada columna; tasas y decaimientos ajustados.
- **Resultado:** $99.000/2000=49{,}5$ compara FedAvg con SGD, no con FedSGD. Frente a FedSGD los cocientes disponibles son $3750/280\approx13{,}39$ y $6600/630\approx10{,}48$.
- **Interpretación de autores:** reducción de comunicación; no buscan el mejor resultado de clasificación conocido para CIFAR-10.
- **Límites propios:** N/A no demuestra imposibilidad de alcanzar 85 %. El texto menciona 86 % de SGD tras 197.500 actualizaciones frente a 85 % de FedAvg tras 2000 rondas: esas dos cifras no son una comparación de calidad exactamente igual.
- **TFG:** identificar referencia, umbral y presupuesto antes de calcular mejoras.

**Recuento didáctico propio de trabajo, sin entrenamiento nuevo:** con diez participantes de 500 muestras:

$$
\tau_k=5(500/50)=50,
\qquad\sum_{k\in S_t}\tau_k=500\text{ pasos locales/ronda},
$$

$$
\text{ejemplos/ronda}=10\cdot5\cdot500=25.000.
$$

En las 2000 rondas tabuladas son 50.000.000 de apariciones de ejemplos. El SGD de 99.000 pasos y lote 100 procesa 9.900.000. Así, 49,5 veces menos rondas coexiste, bajo este recuento, con aproximadamente 5,05 veces más apariciones procesadas. No es un recuento exacto de FLOPs ni tiempo medido. Los cálculos de gradientes de lotes de tamaños diferentes tampoco son unidades homogéneas de coste.

### 8.8. Figura 5 — Modelo de lenguaje a gran escala

**Localizador:** §3, PDF 8; figura 10 del suplemento.

- **Pregunta:** comportamiento en una partición por autores de mayor escala.
- **Configuración:** corpus social y LSTM descritos en §7; 200 clientes por ronda; FedAvg E=1, B=8.
- **Controles:** tarea y calidad de referencia; comparación de tasas.
- **Resultado:** para 10,5 % de exactitud se reportan 820 rondas de FedSGD con eta=18 y 35 de FedAvg con eta=9; $820/35\approx23{,}4$.
- **Interpretación de autores:** utilidad en un escenario de mayor escala, con exploración de hiperparámetros limitada por recursos.
- **Límites propios:** curvas monotonizadas; según el suplemento se evalúa cada 20 rondas, de modo que el umbral debe leerse junto con la interpolación. Menor variación entre evaluaciones no equivale a incertidumbre entre semillas. No prueba factibilidad en nuestra CPU.
- **TFG:** evidencia publicada, no configuración inicial automáticamente viable.

### 8.9. Suplemento A — Figuras 6–10 y tabla 4

**Localizador:** página única del suplemento oficial.

| Elemento | Configuración/pregunta | Observación o aportación a la lectura | Límite y relevancia para el TFG |
|---|---|---|---|
| Figura 6 | Pérdida de entrenamiento MNIST CNN, C=0,1; eje vertical logarítmico y más rondas que figura 2 | Permite separar optimización de entrenamiento de la exactitud de test | Seguir bajando pérdida no implica seguir mejorando generalización |
| Figura 7 | Exactitud de MNIST 2NN, IID/non-IID, C=0,1 y eta optimizada | Complementa la figura 2 y tabla 4 | Mismos cuidados sobre selección de tasa y presupuesto |
| Figura 8 | MNIST CNN, B=10, C=0,1, E variable; tasas y escalas distintas entre paneles | Los autores no observan el mismo deterioro importante por E elevado que en Shakespeare | No convertir el resultado de figura 3 en regla universal |
| Figura 9 | CIFAR-10; exactitud frente a número de cálculos de gradientes de minibatches, B=50 | Compara SGD secuencial con variantes FedAvg de C y E; el texto indica progreso comparable por cálculo en regímenes modestos | Es presupuesto computacional aproximado distinto de rondas, FLOPs, tiempo físico y virtual; múltiples clientes suavizan oscilaciones observadas |
| Figura 10 | Curvas del LSTM social sin monotonizar; evaluación cada 20 rondas; E=1 y E=5 | E=1 funciona mejor en esta comparación y FedAvg fluctúa menos entre evaluaciones que FedSGD | La variación de una trayectoria no estima por sí sola incertidumbre entre ejecuciones |

Tabla 4, MNIST 2NN, objetivo de exactitud 97 %:

| Método | E | B | u | Rondas IID | Rondas non-IID |
|---|---:|---:|---:|---:|---:|
| FedSGD | 1 | infinito | 1 | 1468 | 1817 |
| FedAvg | 10 | infinito | 10 | 156 | 1100 |
| FedAvg | 1 | 50 | 12 | 144 | 1183 |
| FedAvg | 20 | infinito | 20 | 92 | 957 |
| FedAvg | 1 | 10 | 60 | 92 | 831 |
| FedAvg | 10 | 50 | 120 | 45 | 881 |
| FedAvg | 20 | 50 | 240 | 39 | 835 |
| FedAvg | 10 | 10 | 600 | 34 | 497 |
| FedAvg | 20 | 10 | 1200 | 32 | 738 |

La reducción IID $1468/32\approx45{,}9$ no se traslada a non-IID: la mejor fila non-IID tabulada es 497, con E=10 y B=10, y $1817/497\approx3{,}7$. Aumentar a E=20 en ese bloque no mejora el resultado. No se mezclan las referencias de tablas distintas como si fueran ejecuciones idénticas.

## 9. Ejercicios matemáticos completos

Son ejemplos didácticos propios, no experimentos del artículo. Los cálculos se verificaron con aritmética exacta mediante `fractions.Fraction` de Python estándar, sin archivos permanentes de código ni entrenamiento.

### 9.1. Ejercicio 1 — Agregación ponderada

| Cliente | Muestras n_k | Modelo final u_k | Peso p_k |
|---|---:|---|---|
| 1 | 10 | (1,0) | 1/6 |
| 2 | 20 | (0,2) | 1/3 |
| 3 | 30 | (3,4) | 1/2 |

El total es n=60. El promedio uniforme es:

$$
u_{\mathrm{uniforme}}=\frac{(1,0)+(0,2)+(3,4)}3
=\left(\frac43,2\right).
$$

El ponderado por muestras es:

$$
u_{\mathrm{muestras}}=\frac16(1,0)+\frac13(0,2)+\frac12(3,4)
=\left(\frac53,\frac83\right).
$$

Su diferencia:

$$
u_{\mathrm{muestras}}-u_{\mathrm{uniforme}}
=\left(\frac13,\frac23\right).
$$

El tercer cliente influye más por su tamaño. La operación por sí sola no demuestra cuál predice mejor ni garantiza descenso de la pérdida de una red no convexa. Los criterios de objetivo son distintos (§4.1).

### 9.2. Ejercicio 2 — Cuatro clientes y dos participantes

$$
(n_1,n_2,n_3,n_4)=(10,20,30,40),
\qquad p=(0{,}1,0{,}2,0{,}3,0{,}4).
$$

Participan 1 y 3. Modelo inicial $w=(2,2)$; modelos devueltos $u_1=(4,0)$ y $u_3=(0,4)$. La masa participante es P=0,4.

**A. Normalización entre participantes:**

$$
N=\frac{0{,}1}{0{,}4}(4,0)+\frac{0{,}3}{0{,}4}(0,4)=(1,3).
$$

**B. Pesos globales sin compensación:**

$$
Z=0{,}1(4,0)+0{,}3(0,4)=(0{,}4,1{,}2).
$$

**C. Ausentes conservando el global:**

$$
R=Z+0{,}6(2,2)=(1{,}6,2{,}4).
$$

Por diferencias, $\Delta_1=(2,-2)$ y $\Delta_3=(-2,2)$:

$$
w+0{,}1\Delta_1+0{,}3\Delta_3=(1{,}6,2{,}4).
$$

A desplaza el modelo en $(-1,1)$; C, en $(-2/5,2/5)$. B incluye una contracción del modelo base y puede alterar coordenadas incluso sin progreso local agregado. Los tres resultados verifican las relaciones de §5.4.

### 9.3. Ejercicio 3 — Cuadráticas y trabajo desigual

$$
F_1(w)=\frac12w^2,\qquad
F_2(w)=\frac12(w-2)^2,\qquad p_1=p_2=\frac12.
$$

Entonces:

$$
F(w)=\frac14w^2+\frac14(w-2)^2,
\qquad F'(w)=w-1,\qquad w^\star=1.
$$

Gradientes locales: $F_1'(w)=w$, $F_2'(w)=w-2$. Usamos eta=1/2, GD determinista y modelo inicial $w^0=1$, que ya es el óptimo global.

Con **dos pasos en cada cliente**:

$$
1\longrightarrow\frac12\longrightarrow\frac14,
\qquad
1\longrightarrow\frac32\longrightarrow\frac74.
$$

La agregación da:

$$
\frac12\left(\frac14+\frac74\right)=1,
\qquad\lvert w^1-w^\star\rvert=0.
$$

Con **un paso en el cliente 1 y tres en el 2**:

$$
1\longrightarrow\frac12,
\qquad
1\longrightarrow\frac32\longrightarrow\frac74\longrightarrow\frac{15}{8}.
$$

Ahora:

$$
w^1=\frac12\left(\frac12+\frac{15}{8}\right)
=\frac{19}{16}=1{,}1875,
\qquad\lvert w^1-w^\star\rvert=\frac3{16}.
$$

El cliente con mínimo en 2 realiza más trabajo y desplaza la actualización hacia su mínimo, manteniéndose los pesos explícitos 1/2. En la primera actualización local sus desplazamientos opuestos se compensan; las dos actualizaciones adicionales del segundo rompen esa compensación. El punto fijo de repetir esta política se deriva en §11: es 14/11, no 1.

## 10. Trabajo local desigual e influencia efectiva aproximada

### 10.1. De la identidad a la aproximación

**Derivación propia:** participación completa, tasa común y pasos fijados para la ronda. Del telescopado:

$$
\Delta_{\mathrm{global}}^t
=-\eta\sum_kp_k\sum_{j=0}^{\tau_k^t-1}g_{k,j}^t(w_k^{t,j}).
$$

Si la trayectoria se mueve poco y los gradientes cambian poco, puede aproximarse el progreso de cada cliente por su gradiente inicial $g_k^t=\nabla F_k(w^t)$, tratando además el ruido estocástico de forma explícita:

$$
\boxed{\Delta_{\mathrm{global}}^t\approx
-\eta\sum_kp_k\tau_k^tg_k^t}.
$$

Para $\bar\tau^t=\sum_kp_k\tau_k^t>0$:

$$
q_k^t=\frac{p_k\tau_k^t}{\bar\tau^t},
\qquad
\Delta_{\mathrm{global}}^t\approx
-\eta\bar\tau^t\sum_kq_k^t\nabla F_k(w^t).
$$

Los q son coeficientes efectivos de esta aproximación, no pesos explícitos que el servidor haya sustituido. Si todas las cantidades de pasos son iguales y positivas, q=p. Si todas son cero, no se define q mediante esa división y la actualización es cero. Si cambian entre rondas, no se deduce automáticamente un único objetivo sustituto fijo.

### 10.2. Ruido y condiciones de validez

La identidad permite escribir $g_{k,j}(w_k^j)=\nabla F_k(w_k^j)+\xi_{k,j}$, con ruido $\xi_{k,j}$. La aproximación contiene tanto un resto de trayectoria como ruido acumulado. Gradientes estocásticos insesgados, pasos prefijados y condiciones adecuadas permiten estudiar su esperanza, pero tomar esperanza no elimina la deriva de la trayectoria. Si la parada depende de datos o gradientes, hace falta justificar separadamente ese razonamiento.

Tasas grandes, muchos pasos, curvatura elevada, ruido fuerte o trayectorias separadas pueden hacer inadecuado congelar gradientes. La aproximación de una ronda no sustituye un teorema general de convergencia.

### 10.3. Cota del error por congelar gradientes

**Desarrollo matemático propio, caso determinista.** Suponemos $\nabla F_k$ L_k-Lipschitz y las actualizaciones locales de GD con tasa común. Definimos:

$$
R_t=-\eta\sum_kp_k\sum_{j=0}^{\tau_k^t-1}
\left[\nabla F_k(w_k^{t,j})-\nabla F_k(w^t)\right].
$$

Así:

$$
\Delta_{\mathrm{global}}^t
=-\eta\sum_kp_k\tau_k^t\nabla F_k(w^t)+R_t.
$$

Por desigualdad triangular y suavidad:

$$
\lVert R_t\rVert\le
\eta\sum_kp_kL_k\sum_{j=0}^{\tau_k^t-1}
\lVert w_k^{t,j}-w^t\rVert.
$$

Si adicionalmente los gradientes locales a lo largo de las trayectorias están acotados por una constante común G:

$$
\lVert w_k^{t,j}-w^t\rVert
\le\eta\sum_{r=0}^{j-1}\lVert\nabla F_k(w_k^{t,r})\rVert
\le\eta jG.
$$

Usando $\sum_{j=0}^{\tau-1}j=\tau(\tau-1)/2$:

$$
\boxed{\lVert R_t\rVert\le
\frac{\eta^2G}{2}\sum_kp_kL_k\tau_k^t(\tau_k^t-1)}.
$$

Es una cota bajo esos supuestos, no un resultado atribuido a McMahan et al. ni una garantía estocástica sin hipótesis adicionales. Explica por qué el error potencial crece con el recorrido local.

### 10.4. Funciones coincidentes e IID

Si todas las funciones coinciden exactamente, $F_k=F$, la aproximación queda:

$$
\Delta_{\mathrm{global}}\approx-\eta\bar\tau\nabla F(w).
$$

Cambia la escala, no la combinación de funciones. En GD determinista, un punto estacionario común permanece inmóvil en cada cliente, independientemente de cuántos pasos ejecute. No demuestra convergencia universal a un mínimo global ni elimina oscilaciones o ruido.

IID es una propiedad de la distribución generadora o del procedimiento de partición, no la identidad exacta de objetivos empíricos finitos. Dos muestras IID pueden producir F_k diferentes. Por ello, trabajo desigual bajo IID no implica necesariamente otro óptimo, pero tampoco garantiza ausencia de efectos con datos finitos.

## 11. Punto fijo cuadrático y sus límites

**Derivación propia**, participación completa y cantidades de pasos constantes. Para:

$$
F_k(w)=\frac{h_k}{2}(w-a_k)^2,\quad h_k>0,
\quad r_k=1-\eta h_k,
$$

un paso satisface $w_k^{j+1}-a_k=r_k(w_k^j-a_k)$. Por inducción:

$$
u_k=a_k+r_k^{\tau_k}(w-a_k).
$$

Agregando con pesos p que suman uno:

$$
w^+=Aw+b,\qquad
A=\sum_kp_kr_k^{\tau_k},
\qquad b=\sum_kp_k(1-r_k^{\tau_k})a_k.
$$

Si A no es uno, el punto fijo es:

$$
\boxed{\bar w=
\frac{\sum_kp_k(1-r_k^{\tau_k})a_k}
{\sum_kp_k(1-r_k^{\tau_k})}}.
$$

Con $\lvert A\rvert<1$, $w^t-\bar w=A^t(w^0-\bar w)$ y la iteración afín converge a ese punto. El óptimo del objetivo global es:

$$
w^\star=\frac{\sum_kp_kh_ka_k}{\sum_kp_kh_k}.
$$

No coinciden en general. Para tasas y recorridos suficientemente pequeños, $1-(1-\eta h_k)^{\tau_k}\approx\eta h_k\tau_k$, y aparece una ponderación aproximada por trabajo; sigue siendo una aproximación, no identidad para tasas finitas.

En el ejercicio 3, $h_1=h_2=1$, eta=1/2, $a_1=0$, $a_2=2$, pasos 1 y 3:

$$
A=\tfrac12\left(\tfrac12+\tfrac18\right)=\frac5{16},
\qquad b=\tfrac12\left(1-\tfrac18\right)2=\frac78,
$$

$$
\boxed{\bar w=\frac{7/8}{1-5/16}=\frac{14}{11}},
\qquad\boxed{\lvert\bar w-w^\star\rvert=\frac3{11}}.
$$

En ese punto, $F'(\bar w)=3/11\ne0$: no es el óptimo global. Como A=5/16, sí hay convergencia de la iteración especificada hacia él. El caso igual de dos pasos y curvaturas coincidentes conserva el óptimo 1; con curvaturas diferentes y pasos iguales los factores $1-(1-\eta h_k)^\tau$ no son en general proporcionales a h_k. No se concluye que trabajo igual resuelva cualquier sesgo multietapa.

Si todos los mínimos y funciones coinciden, el mínimo común permanece fijo. El análisis es escalar, determinista y cuadrático; no demuestra un resultado universal para redes ni es un teorema tomado del artículo original.

## 12. Escenarios relevantes y recomendaciones provisionales

### 12.1. Matriz conceptual de heterogeneidad

**Interpretaciones preliminares propias, no resultados experimentales de McMahan et al.:**

| Escenario | Influencia y posible deriva | Objetivo y convergencia | Tiempo y controles |
|---|---|---|---|
| A. IID y pasos iguales | q=p en la aproximación; diferencias empíricas y ruido todavía posibles | Caso de control; no garantiza convergencia para cualquier tasa/modelo | Controlar muestras, lote, tasa, semillas, participación y velocidades |
| B. IID y pasos desiguales | q proporcional a p*tau; puede favorecer ciertos objetivos empíricos | No necesariamente cambia el óptimo si las funciones coinciden; con datos finitos puede alterar la dinámica | Separar pasos, volumen y velocidad; registrar correlaciones |
| C. Non-IID y pasos iguales | Sin reponderación por cantidades en la aproximación; posibles trayectorias locales divergentes | No concluir ausencia de sesgo: curvatura y dinámica multietapa quedan fuera de la aproximación | Medir pérdida, calidad y estabilidad bajo presupuestos definidos |
| D. Non-IID y pasos desiguales | Diferencias de trayectorias e influencia efectiva pueden coexistir | Puede haber desajuste respecto al objetivo deseado, según condiciones | Estudiar interacción entre partición y trabajo manteniendo controles |

La deriva local describe divergencia de trayectorias; la inconsistencia del objetivo describe un desajuste respecto al objetivo pretendido. No son sinónimos. Los ejemplos propios caracterizan casos concretos; no se atribuye al artículo de 2017 una teoría posterior de estos fenómenos.

### 12.2. Decisiones metodológicas candidatas

1. Comenzar el análisis experimental con participación completa para aislar trabajo desigual.
2. Introducir participación parcial después si está justificado y se declara su convención.
3. Considerar un diseño factorial IID/non-IID por trabajo igual/desigual.
4. Separar capacidad computacional, pasos, volumen y distribución estadística.
5. Evaluar rondas, pasos, ejemplos, calidad, tiempo físico y tiempo virtual mediante presupuestos explícitos.

Son recomendaciones provisionales pendientes del protocolo y de la revisión humana/tutor. No se aplican como decisiones definitivas ni se copian en decisions.md en este paso.

### 12.3. Continuidad científica

Para FedProx queda estudiar qué cambia la proximalidad en las trayectorias, qué aporta retener trabajo parcial y bajo qué hipótesis se obtienen garantías. Para FedNova, qué se normaliza según el optimizador, qué desajuste se corrige y qué queda fuera. En ambos casos deben revisarse información requerida y coste. Normalizar actualizaciones no constituye por sí solo una política óptima de asignación del presupuesto local. No se seleccionan aún baselines ni contribución.

## 13. Modelo temporal idealizado, físico y virtual

### 13.1. Ejemplo de barrera síncrona

**Ejemplo didáctico propio:** velocidades constantes de 20, 10 y 5 pasos/s; comunicación y agregación omitidas. Con 20 pasos por cliente:

| Cliente | Velocidad | Tiempo de cálculo | Espera hasta la barrera |
|---|---:|---:|---:|
| 1 | 20 pasos/s | 1 s | 3 s |
| 2 | 10 pasos/s | 2 s | 2 s |
| 3 | 5 pasos/s | 4 s | 0 s |

La ronda dura cuatro segundos y completa 60 pasos. Con plazo común de dos segundos y trabajo hasta ese plazo:

$$
(\tau_1,\tau_2,\tau_3)=(40,20,10),
\qquad\sum_k\tau_k=70.
$$

No son políticas comparadas con igual trabajo total. Exigir 20 pasos a todos y terminar en dos segundos es incompatible con la velocidad del tercer cliente. Haría falta aceptar trabajo parcial, excluirlo o ampliar la espera, y cada elección cambia el protocolo. Una ronda más corta no garantiza menos tiempo hasta calidad.

### 13.2. Modelo y símbolos corregidos

**Modelo temporal propio, idealizado y no calibrado:**

$$
T_{\mathrm{ronda}}^{t,\mathrm{virt}}
=T_{\mathrm{dist}}^t+
\max_{k\in S_t}\left(T_{\mathrm{calc},k}^t+T_{\mathrm{sub},k}^t\right)
+T_{\mathrm{agg}}^t,
\qquad T_{\mathrm{calc},k}^t=\frac{\tau_k^t}{v_k}.
$$

Se asume una fase de distribución común previa, clientes concurrentes, subida posterior a su cálculo, costes de subida definidos sin contención adicional no modelada, y agregación tras todas las contribuciones requeridas. No se asume un solapamiento adicional con distribución o agregación. Con timeouts, exclusión o contención de red debe redefinirse el conjunto que determina la espera y el modelo.

Si el conjunto de espera coincide con S_t, la espera ideal hasta finalizar la fase de clientes sería:

$$
W_k^t=\max_{i\in S_t}
\left(T_{\mathrm{calc},i}^t+T_{\mathrm{sub},i}^t\right)
-\left(T_{\mathrm{calc},k}^t+T_{\mathrm{sub},k}^t\right).
$$

Estos símbolos evitan reutilizar $u_k^t$, reservado al modelo local final. Las fórmulas no proceden del artículo ni constituyen mediciones. Una simulación que ejecuta clientes secuencialmente en una CPU tendrá otro tiempo físico. Las velocidades y costes requieren calibración y análisis de sensibilidad antes de interpretar eficiencia virtual.

Rondas, pasos, ejemplos procesados y cálculos de gradientes son presupuestos diferentes. Los cálculos de minibatches de la figura 9 no son FLOPs ni tiempo físico o virtual. Consistencia del objetivo, convergencia por rondas y eficiencia temporal hasta calidad son propiedades distintas.

## 14. Limitaciones y conclusiones científicas

### 14.1. Qué permite concluir la publicación

FedAvg es una referencia de entrenamiento local y agregación con evaluación empírica en varias tareas. La publicación muestra reducciones de rondas y resultados predictivos particulares, no garantías universales de convergencia, robustez o rapidez física. La figura 9 añade una comparación por cálculos de minibatches, sin convertir ese indicador en tiempo.

### 14.2. Límites reconocidos o explícitos en la fuente

- Alcance de sistemas restringido, §1, PDF 2.
- Promediar parámetros puede ser problemático en objetivos no convexos, §2, PDF 4.
- Determinadas configuraciones de mucho entrenamiento local empeoran, figura 3 y nota 6, PDF 7; contraste en figura 8 del suplemento.
- Necesidad de ajuste de hiperparámetros, §3, PDF 6 y 8.
- Garantías adicionales de privacidad pendientes, §4, PDF 8.

### 14.3. Limitaciones preliminares propias

- La participación parcial está insuficientemente especificada en el bloque del algoritmo; el texto de FedSGD apoya una lectura, pero no identifica todos los experimentos.
- No se intercambian rondas y trabajo sin presupuestos explícitos.
- Selección de tasas, envolventes, monotonización e interpolación afectan a la interpretación y reproducción de curvas.
- No se dispone de una caracterización sistemática de incertidumbre entre ejecuciones en la evidencia consultada.
- La extrapolación al hardware, tiempos y política de asignación del TFG no está validada.
- Los ejemplos propios y cotas no sustituyen teoremas generales ni justifican novedad científica.

No hay algoritmos implementados, experimentos propios ni contribución definitiva aprobada. El estudio técnico documentado y las valoraciones externas no certifican dominio personal del estudiante ni aprobación del tutor del diseño experimental.

## 15. Preguntas abiertas y afirmaciones pendientes de verificar

| Pendiente | Qué falta y por qué importa |
|---|---|
| Convención histórica con C menor que uno | Tratamiento de ausentes y normalización efectivamente ejecutada; permanece pendiente pese al apoyo textual a la media participante |
| Redondeo de m | Regla entera cuando CK no es entero |
| Minibatches | Último lote, barajado y recorrido exactos en las implementaciones |
| Semillas y repeticiones | Valores, réplicas independientes e incertidumbre por configuración; no inventarlos |
| Selección de eta | Protocolo completo, separación de datos y tasas elegidas por configuración/eje |
| Curvas y umbrales | Datos brutos y reproducción de envolventes, monotonización e interpolación |
| CNN de CIFAR-10 | Detalles de la versión del tutorial y de su implementación referenciada |
| Corpus social | Disponibilidad y preprocesamiento suficientes para reproducción |
| Eficiencia temporal | Mediciones o modelo calibrado, costes de comunicación y comparación hasta calidad |
| Protocolo del TFG | Presupuestos, controles, semillas, datos, modelos, baselines y validación del tutor |

No se consultaron implementaciones de terceros para resolver artificialmente estas ausencias. Las preguntas para FedProx y FedNova se conservan en §12.3. El contenido de la matriz se mantiene resumido; esta ficha conserva el desarrollo técnico y sus procedencias sin duplicarlo en la memoria persistente.

## 16. Autoevaluación, soluciones y registro de validación

### 16.1. Diez preguntas por dificultad creciente

**Pendiente de realizar por el estudiante. No está superada ni calificada.**

1. ¿Por qué p_k=n_k/n representa un objetivo diferente del promedio uniforme entre clientes cuando los tamaños difieren?
2. Con n_k=13, B=5 y E=2, ¿cuántos pasos y ejemplos se procesan conservando o descartando el último lote?
3. ¿Por qué E=1 no basta para que FedAvg sea FedSGD?
4. Demuestra la equivalencia entre promediar parámetros y agregar diferencias. ¿Qué ocurre si los pesos no suman uno?
5. En participación parcial, ¿por qué aplicar pesos globales a modelos es distinto de aplicarlos a diferencias?
6. ¿Normalizar entre participantes garantiza insesgadez respecto al objetivo global? Construye un contraejemplo.
7. ¿Qué significa el factor 49,5 de la tabla 3 y por qué no permite afirmar una aceleración temporal de 49,5 veces?
8. Deriva los coeficientes efectivos q y explica qué aproximación utilizas y cuándo puede fallar.
9. Para las cuadráticas del ejercicio 3, deriva el punto fijo 14/11 con pasos 1 y 3 y comprueba su estabilidad.
10. ¿Cómo diseñarías un control para separar capacidad computacional, trabajo local y heterogeneidad estadística, incluyendo sus métricas temporales?

### 16.2. Soluciones razonadas, separadas de las preguntas

**1. Objetivo.** Los pesos por muestras asignan igual importancia a cada aparición de observación. El promedio uniforme asigna igual importancia a cada cliente; una muestra de un cliente pequeño pesa más dentro de ese objetivo. Coinciden con tamaños iguales, no en general.

**2. Lotes.** Conservando: $2\lceil13/5\rceil=6$ pasos y 26 apariciones de muestras. Descartando: $2\lfloor13/5\rfloor=4$ pasos y 20 apariciones. Los pasos se cuentan por actualizaciones, no por el cociente real 26/5.

**3. FedSGD.** Una época puede contener muchos minibatches y gradientes evaluados en modelos locales sucesivos. La equivalencia original usa una época y un único lote con todo el dataset local, además de modelo inicial, tasa y agregación consistentes.

**4. Parámetros y diferencias.** Sustituir $u_k=w+\Delta_k$ da $\sum\alpha_ku_k=w\sum\alpha_k+\sum\alpha_k\Delta_k$. Coincide con $w+\sum\alpha_k\Delta_k$ si la suma de pesos es uno. Si es P menor que uno, cambia el término del modelo base.

**5. Participación parcial.** Sumar modelos con masa P produce $Pw+\sum p_k\Delta_k$; agregar diferencias conserva $w+\sum p_k\Delta_k$. La diferencia entre ambas expresiones es $(1-P)w$. Asignar w a los ausentes proporciona la segunda regla.

**6. Insesgadez.** Con pesos globales 0,1 y 0,9 y selección uniforme de uno, normalizar al participante produce esperanza $0{,}5g_1+0{,}5g_2$, distinta de $0{,}1g_1+0{,}9g_2$. Para gradientes 0 y 10 son 5 y 9. Muestreo y pesos deben analizarse conjuntamente.

**7. Métricas.** Es $99.000/2000$, rondas de SGD frente a FedAvg para 85 % en esa tabla. Contienen diferente cálculo; bajo el recuento de §8.7 FedAvg procesa 50 millones de apariciones frente a 9,9 millones. Ninguna cifra mide el tiempo físico. La figura 9 usa otro presupuesto, cálculos de minibatches, también distinto de FLOPs y tiempo.

**8. Influencia efectiva.** Se aproxima cada secuencia por $\sum_jg_{k,j}(w_k^j)\approx\tau_k\nabla F_k(w)$. Separando $\bar\tau=\sum p_k\tau_k>0$ aparece $q_k=p_k\tau_k/\bar\tau$. No es identidad general; el resto crece con el recorrido local bajo las condiciones de §10 y hay ruido en SGD.

**9. Punto fijo.** Las trayectorias dan $w^+=(5/16)w+7/8$. Imponer $w^+=w$ produce $(11/16)w=7/8$ y $w=14/11$. Como $\lvert5/16\rvert<1$, converge a ese punto, separado del óptimo 1 por 3/11. Es una propiedad del ejemplo, no un teorema general de FedAvg.

**10. Diseño.** Una posibilidad provisional es cruzar IID/non-IID y pasos iguales/desiguales; mantener inicialmente tamaños, lote, tasa y participación; variar velocidades separadamente; y registrar rondas, pasos, ejemplos, calidad, tiempo físico y virtual. Deben fijarse presupuestos y criterios de parada antes de experimentar. La capacidad no equivale a trabajo realizado y el tiempo virtual requiere supuestos y calibración.

### 16.3. Evaluación personal y validaciones de esta actualización

| Registro | Estado |
|---|---|
| Revisión externa del informe técnico | 9,6/10, comunicada por el usuario |
| Revisión externa de la propuesta de actualización | 9,8/10, comunicada por el usuario |
| Autoevaluación del estudiante | Pendiente; sin respuestas individuales ni calificación |
| Implementación y reproducción | Pendientes |
| Cierre documental definitivo del día 17 | Aprobado por instrucción expresa; staging, commit y push pendientes de autorización posterior |

Las valoraciones documentales no se convierten en notas personales. Las operaciones de los tres ejercicios, punto fijo, relaciones parciales, ejemplo temporal, cocientes y recuentos se contrastan con Python estándar; son verificaciones matemáticas, no entrenamiento.

La incorporación científica previa se limitó a esta nota y a la fila exacta aprobada de FedAvg en la matriz. Se comprobaron lector CSV estricto, 15 columnas, seis registros, claves únicas, correspondencia BibTeX, metadatos y otros cinco registros conservados, UTF-8, 16 apartados, símbolos, localizadores y enlaces. Se revisaron Git y el archivo nuevo por separado, porque el diff normal no incluye archivos sin seguimiento. Los resultados se comunicaron en el informe de aplicación; en aquel paso no se modificaron archivos persistentes adicionales ni se hizo commit o push.

### 16.4. Cierre documental del día 17 — 04/12/2026

El usuario aprueba la actualización científica y autoriza el cierre documental de la jornada planificada para el 15/12/2026. La versión técnica previa al cierre tenía **1059 líneas, 16 apartados y 59 bloques matemáticos**. Esas cifras describen la versión revisada, no la longitud posterior a añadir este registro. Los apartados técnicos y sus derivaciones se conservan; no se repite la revisión del artículo ni del suplemento.

| Trabajo realizado y validado | Consulta bajo demanda |
|---|---|
| Lectura técnica del original y suplemento; motivación, aportaciones, supuestos y exclusiones | §§1–2 |
| Objetivo global, pesos por muestras, FedSGD, FedAvg y equivalencia parámetros–diferencias con pesos normalizados | §§3–4 |
| Tres convenciones parciales, apoyo textual a la normalización participante y contraejemplo de insesgadez | §5 |
| Épocas, lotes, pasos, ejemplos y presupuestos; configuración y análisis individual de figuras/tablas | §§6–8 |
| Tres ejercicios propios verificados con aritmética exacta | §9 |
| Influencia efectiva aproximada, cota de error y punto fijo cuadrático | §§10–11 |
| Cuatro escenarios, recomendaciones candidatas y modelo síncrono idealizado no calibrado | §§12–13 |
| Limitaciones, preguntas, diez cuestiones de autoevaluación y soluciones separadas | §§14–16 |
| Fila exacta aprobada de FedAvg, con metadatos y otros cinco registros conservados | Matriz bibliográfica; validación del paso de incorporación |

Se actualizan concisamente [MEMORIA_PROYECTO_TFG.md](../../../MEMORIA_PROYECTO_TFG.md), [decisions.md](../../decisions.md) y [questions.md](../../questions.md). La memoria conserva las conclusiones y referencias a esta ficha, sin copiar derivaciones, ejercicios o resultados cuantitativos detallados. Para recuperar el contexto general no hace falta cargar la ficha completa.

Las conclusiones persistentes son: pesos explícitos derivados del objetivo por muestras; influencia efectiva aproximada dependiente de pasos sin modificar explícitamente la agregación; posible desplazamiento del punto fijo bajo condiciones concretas, no necesario en todos los casos; IID distinto de igualdad exacta de objetivos empíricos; convención histórica parcial pendiente; épocas, pasos, ejemplos y tiempos diferentes; y reducción de rondas distinta de reducción de cálculo o tiempo. El artículo principal compara fundamentalmente rondas y el suplemento también cálculos de gradientes de minibatches. Las derivaciones propias no se atribuyen a McMahan et al. ni se reivindican como originales científicamente.

Se conservan como **recomendaciones provisionales**: participación inicial completa C=1, participación parcial posterior si está justificada, diseño 2x2 IID/non-IID × trabajo igual/desigual y separación de capacidad, volumen, distribución y pasos. Los presupuestos deben ser explícitos; se consideran rondas, pasos, ejemplos, calidad predictiva, tiempo físico y virtual, tiempo hasta calidad común, semillas, repeticiones e incertidumbre. No se aprueba el protocolo por cerrar la jornada.

Las valoraciones externas 9,6/10 y 9,8/10 corresponden al informe y a la propuesta, respectivamente. La autoevaluación individual sigue pendiente y no se declaran competencias adquiridas. También siguen pendientes implementación y reproducción, convención histórica parcial, calibración temporal, factibilidad CPU, protocolo definitivo, validación metodológica del tutor y contribución científica. El seguimiento del tutor continúa previsto para el 07/12/2026, sin comunicación, respuesta ni aprobación acreditadas.

La validación de este cierre comprueba coherencia entre memoria, decisiones, preguntas, nota y matriz; conservación íntegra del núcleo técnico y sus 59 bloques matemáticos; fila aprobada y otros cinco registros; CSV de seis registros y 15 columnas; UTF-8 y enlaces locales; ausencia de cambios en BibTeX, scope y matriz durante este cierre; y ausencia de credenciales o archivos no autorizados. Se ejecutan `git status --short`, `git diff --stat` y `git diff --check`, y se comprueba la nota nueva separadamente mientras siga sin seguimiento. Se informa del resultado concreto, distinguiendo avisos conocidos de Git de errores de contenido.

Se cierra documentalmente el **día 17**, no la semana 4 ni la fase bibliográfica. La cobertura documental es 17/121 jornadas, aproximadamente 14,05 %, con 104 jornadas del calendario base restantes y once días naturales de adelanto respecto a la fecha planificada. No representa progreso científico porcentual ni horas reales. **No se realiza staging, commit ni push; el versionado requiere autorización humana posterior.**

### 16.5. Preparación del día 18 — FedProx, sin adelantar su estudio

**Fecha planificada:** 16/12/2026. No se registra una fecha real de una jornada aún no realizada.

1. Estudiar el artículo original de Li et al. (2020).
2. Analizar heterogeneidad estadística y de sistemas.
3. Formular el término proximal y estudiar el efecto de mu.
4. Analizar la inexactitud de las soluciones locales.
5. Estudiar las condiciones de convergencia.
6. Diferenciar la agregación teórica de la experimental.
7. Examinar los escenarios con clientes lentos y trabajo parcial.
8. Comparar FedProx con FedAvg, separando mecanismos y supuestos.
9. Proponer la actualización de su ficha en la matriz y aplicarla tras revisión humana.

Son objetivos de continuidad, no tareas ejecutadas ni decisiones definitivas sobre baselines. La siguiente sesión debe recuperar primero el contexto persistente breve y consultar solo las secciones técnicas necesarias.
