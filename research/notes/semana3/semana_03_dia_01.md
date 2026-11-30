# Semana 3 — Día 1: Motivaciones del aprendizaje federado y relación con el TFG

**Fase:** Fundamentos\
**Fecha planificada:** 07/12/2026\
**Fecha real de realización:** 30/11/2026\
**Jornada:** 11 de 121 previstas\
**Tema:** Motivación del FL, privacidad, procesamiento local y compromiso entre calidad, trabajo y tiempo.

## 1. Objetivo, fuentes y procedencia de la evidencia

La jornada relaciona la motivación del aprendizaje federado con el problema provisional del TFG: la agregación cuando los clientes realizan cantidades desiguales de entrenamiento local. Se repasan las matemáticas de la semana 2 y se refuerzan dos dificultades detectadas en la autoevaluación: distinguir ponderación por muestras de influencia de las actualizaciones y comparar tiempo total hasta una accuracy común.

### 1.1. Fuentes estudiadas según la información aportada por el usuario

| Referencia existente | Localización de estudio contrastada | Uso en esta jornada y procedencia de la comprobación |
|---|---|---|
| Yang et al. (2019), `2019YangFederated` | §1.1, *Motivation*, pp. impresas 1–2; pp. 21–22 del PDF | Motivación y fragmentación de datos. Localizadores verificados en el PDF original mediante ChatGPT, según confirmación comunicada por el usuario al cerrar la jornada. |
| Luzón et al. (2024), `luzonTutorialFederatedLearning2024` | §II, pp. 825–826 | Comparación conceptual. Localizador verificado en el PDF original mediante ChatGPT, según confirmación del usuario. |
| Luzón et al. (2024), misma clave | §III-D, pp. 828–829 | Privacidad y limitaciones. Localizador verificado en el PDF original mediante ChatGPT, según confirmación del usuario. |
| Luzón et al. (2024), misma clave | Sección V, apartado c), *Aggregation Strategy*, p. 832; p. 9 del PDF | Refuerzo sobre agregación. Denominación y páginas verificadas en el PDF original mediante ChatGPT, según confirmación del usuario. |
| Yang et al. (2019) y McMahan et al. (2017), `pmlr-v54-mcmahan17a` | Localizaciones ya documentadas en semana 2: Yang, §§4.3.1–4.3.2, pp. 56–60; McMahan, §2 y algoritmo 1 | Repaso del objetivo y FedAvg a partir de las notas existentes, sin declarar una nueva lectura detallada de los originales. |

**Procedencia de la verificación documental (cierre del 30/11/2026):** el usuario comunica que ChatGPT ha contrastado los PDF originales y confirma los cuatro localizadores anteriores. Se registra como verificación externa realizada mediante **ChatGPT, no directamente mediante Codex**. Codex ha consultado la [ficha editorial de Luzón](https://www.ieee-jas.net/en/article/doi/10.1109/JAS.2024.124215) y los documentos locales; no hay PDF de estas obras en el repositorio ni se atribuye a Codex su inspección. Se mantienen las claves y los metadatos de [references.bib](../../../references/references.bib).

### 1.2. Cómo interpretar estos apuntes

- **Lectura y verificación comunicadas:** el usuario identifica las fuentes estudiadas y confirma su contraste con los PDF mediante ChatGPT; no equivale a una inspección directa del original por Codex.
- **Síntesis conceptual:** los apartados 2–4 explican los temas solicitados con redacción propia; no contienen citas textuales ni atribuyen cada desarrollo a una página no comprobada.
- **Repaso:** los apartados 5–7 reutilizan conceptos y notación de [semana 2, día 5, §§3–7](../semana2/semana_02_dia_05.md), con sus supuestos.
- **Ejemplos didácticos:** los cuatro casos del apartado 8 son hipotéticos. No son ejecuciones, benchmarks ni resultados predictivos.
- **Evaluación personal:** las puntuaciones y observaciones del apartado 9 son resultados comunicados por el usuario, no una evaluación realizada de nuevo en esta sesión.

## 2. Paradoja del Big Data, silos y costes de acceso

### 2.1. Abundancia global y escasez de datos utilizables

La expresión «paradoja del Big Data» se utiliza aquí para describir una tensión: puede existir una gran cantidad de datos en conjunto y, aun así, una organización no disponer de suficientes datos pertinentes y accesibles para una tarea concreta. Volumen total, disponibilidad efectiva y utilidad para entrenar son propiedades diferentes.

Los *data silos* son conjuntos de datos separados por fronteras organizativas, técnicas o de acceso. Una entidad puede conservar información útil que otra no puede consultar o integrar directamente. La fragmentación no significa necesariamente que los datos sean non-IID; esa es una propiedad de sus distribuciones. Tampoco implica que todos los silos tengan el mismo tamaño o formato.

**Ilustración conceptual hipotética:** tres hospitales conservan registros propios. El conjunto potencial de información es mayor que el disponible para cada hospital, pero eso no autoriza su transferencia ni asegura que los registros sean compatibles. El ejemplo explica la motivación colaborativa, no afirma la viabilidad de un proyecto sanitario concreto.

Esta es la cuestión de motivación asociada a la lectura de Yang, §1.1, pp. 1–2. Su localizador está verificado externamente mediante ChatGPT según la confirmación del usuario. La explicación anterior es una síntesis didáctica, no una transcripción literal.

### 2.2. Propiedad, privacidad, confidencialidad y acceso

Conviene separar dimensiones que a menudo se mezclan:

| Dimensión | Pregunta conceptual | Consecuencia para la colaboración |
|---|---|---|
| Propiedad, custodia y control | ¿Quién conserva los datos y puede autorizar sus usos? | Tener una copia o custodiarla no permite asumir derechos ilimitados de uso o cesión. |
| Privacidad | ¿Qué información sobre personas puede revelarse o inferirse? | Evitar transferir registros brutos no elimina todas las vías de revelación. |
| Confidencialidad | ¿Qué información debe mantenerse restringida frente a otros participantes? | También puede afectar a información organizativa o comercial. |
| Limitaciones de acceso | ¿Qué usos y transferencias se permiten bajo las condiciones aplicables? | La colaboración necesita un marco de acceso definido; no basta con que sea técnicamente posible. |

Son distinciones conceptuales, no una evaluación jurídica ni una afirmación sobre una normativa concreta. FL cambia el mecanismo de colaboración y los intercambios; no concede automáticamente permisos sobre los datos ni resuelve por sí solo todas estas restricciones.

### 2.3. Obtención, etiquetado e integración

Disponer de datos útiles puede exigir tres tipos de trabajo:

1. **Obtención:** recoger, seleccionar y mantener observaciones pertinentes, con la calidad necesaria para la tarea.
2. **Etiquetado:** asignar y revisar las respuestas objetivo en un problema supervisado. Las etiquetas pueden requerir conocimiento experto y presentar errores.
3. **Integración:** armonizar formatos, unidades y significado de variables, detectar duplicados y comprobar compatibilidad entre colecciones.

El entrenamiento federado permite plantear una colaboración sin reunir los registros originales, pero no crea etiquetas ausentes ni hace automáticamente compatibles las variables. Puede evitar parte de la transferencia central de datos y, al mismo tiempo, introducir comunicación repetida de modelos y coordinación. No se presupone un ahorro económico o temporal universal.

## 3. Aprendizaje centralizado, federado y edge computing

### 3.1. Centralizado frente a federado

| Aspecto | Aprendizaje centralizado considerado | Aprendizaje federado considerado |
|---|---|---|
| Datos de entrenamiento | Se reúnen en una ubicación accesible al entrenamiento central. | Los participantes conservan y utilizan sus datos localmente. |
| Cálculo | Se organiza sobre los datos reunidos. | Se reparte entrenamiento entre clientes y se coordinan sus contribuciones. |
| Intercambio característico | Transferencia de datos para reunir la colección. | Comunicación de parámetros o actualizaciones durante el aprendizaje. |
| Dificultades a controlar | Acceso, transferencia e integración de las colecciones. | Acceso local, coordinación, comunicación y heterogeneidad de datos y recursos. |
| Privacidad | Depende de las medidas y condiciones aplicadas. | Tampoco queda garantizada únicamente por mantener los registros en origen. |

La comparación distingue el lugar de los datos del lugar del cálculo; un entrenamiento centralizado también puede usar varias máquinas. Para FL se mantiene el escenario provisional cliente-servidor síncrono del TFG, sin presentarlo como la única arquitectura posible.

### 3.2. Edge computing y FL

*Edge computing* describe la ubicación del procesamiento cerca de donde se generan o utilizan los datos, por ejemplo en un dispositivo o un nodo próximo. FL describe una forma de aprendizaje colaborativo entre participantes con datos locales. Responden a preguntas distintas: **dónde se procesa** y **cómo se entrena conjuntamente**.

- Un dispositivo puede ejecutar inferencia local con un modelo ya entrenado sin participar en FL.
- Varios dispositivos de borde pueden entrenar colaborativamente mediante FL.
- La colaboración federada también puede organizarse entre instituciones con servidores propios; no requiere que todos los clientes sean teléfonos o dispositivos pequeños.

Estos casos son ejemplos conceptuales, no despliegues realizados. Situar cálculo en los clientes hace relevantes sus recursos, pero no obliga por definición a asignarles distintos pasos ni garantiza menos comunicación.

### 3.3. Motivaciones de las dos lecturas y relación con el TFG

La lectura de Yang, §1.1, se registra como punto de partida para estudiar cómo colaborar ante datos fragmentados y restricciones para reunirlos. El repaso de Luzón, §II, según la trazabilidad de semana 2, organiza la motivación alrededor de privacidad, comunicación y acceso a datos; §III-D obliga a considerar las limitaciones de privacidad y la sección V, apartado c), *Aggregation Strategy*, conecta con el diseño de la agregación. Se comparan los temas de estudio indicados con los localizadores confirmados mediante ChatGPT; la redacción explicativa es propia de estos apuntes.

Para el TFG, esta motivación conduce a una cuestión más acotada: si el entrenamiento se realiza localmente, ¿cómo afecta el trabajo desigual de los clientes al modelo agregado y al tiempo necesario para obtener una calidad determinada? La pregunta conserva el alcance provisional; no demuestra novedad ni selecciona una solución.

## 4. Riesgos de inferencia a partir de las actualizaciones

Un parámetro o gradiente comunicado es información derivada de los datos utilizados para entrenar. Por tanto, no puede suponerse que sea independiente de ellos. Un observador podría intentar deducir propiedades de los datos, la participación de una observación o información sobre su contenido; la posibilidad y el alcance dependen de lo que observa y de los supuestos del escenario.

Como razonamiento conceptual, enviar el cambio del modelo en vez de un registro bruto reduce la información compartida de forma directa, pero no demuestra que ese cambio sea imposible de analizar. «Los datos no salen del cliente» y «no se puede inferir información privada» son afirmaciones diferentes.

La semana 2 ya recoge esta precaución con referencia a Luzón, §III-D. Mecanismos adicionales de protección requieren sus propios supuestos y evaluación. Aquí no se introduce ninguno ni se realiza una prueba de ataque o de privacidad; estas cuestiones sirven para interpretar la motivación, sin ampliar el alcance experimental del TFG.

## 5. Procesamiento local y heterogeneidad computacional

### 5.1. Capacidad, cantidad de trabajo y datos

La capacidad computacional afecta al tiempo necesario para ejecutar un entrenamiento. El número de pasos es una cantidad de trabajo configurada o efectivamente realizada. Pueden variar por separado:

- Distintas velocidades con los mismos pasos producen tiempos diferentes bajo un modelo de coste por paso.
- Distintos pasos con la misma velocidad producen duraciones diferentes.
- Distintos tamaños de datos o minibatches pueden cambiar los pasos de una época, incluso con el mismo hardware.

La velocidad tampoco describe la distribución estadística de los datos. Para aislar variables deben controlarse o registrarse, según la comparación, datos y tamaños locales, inicialización, optimizador, batch, participación, pasos y costes de comunicación.

### 5.2. Pasos fijos frente a presupuesto temporal común

Sea $\tau_k^t$ el número de pasos del cliente $k$ en la ronda $t$, y $v_k^t>0$ su velocidad idealizada en pasos/s.

**Número fijo común de pasos:** si $\tau_k^t=\tau$ para todos, el tiempo local idealizado es

$$
T_{k,\mathrm{loc}}^t=\frac{\tau}{v_k^t}.
$$

El trabajo en pasos es igual, pero los clientes lentos tardan más. Igual número de pasos no implica igual número de ejemplos procesados si los minibatches difieren.

**Presupuesto temporal local común:** si se dispone de $D>0$ segundos, los pasos son indivisibles, su coste es constante y solo se contabilizan los completados,

$$
\tau_k^t=\lfloor v_k^tD\rfloor.
$$

Los clientes rápidos pueden completar más pasos. No se exige terminar épocas enteras y puede quedar tiempo residual. Si ningún paso cabe, hay que definir qué hace el protocolo; no se presupone una contribución de entrenamiento positiva. El presupuesto anterior corresponde al cálculo local, no incluye automáticamente descarga, subida ni servidor.

Ambos modelos proceden del repaso de [semana 2, día 2, §§6–7](../semana2/semana_02_dia_02.md). Son idealizaciones didácticas, no velocidades medidas ni una política seleccionada para el TFG.

## 6. Repaso matemático: objetivo y agregación

### 6.1. Función objetivo global ponderada por muestras

Sea $K\in\mathbb Z_{>0}$ el número de clientes, $D_k=\{(x_{k,j},y_{k,j})\}_{j=1}^{n_k}$ su colección local, con $n_k\in\mathbb Z_{>0}$, y $w\in\mathbb R^d$ el vector de parámetros. Para una pérdida individual $\ell$, se define

$$
F_k(w)=\frac{1}{n_k}\sum_{j=1}^{n_k}\ell(w;x_{k,j},y_{k,j}),\qquad
N=\sum_{k=1}^K n_k.
$$

Con igual peso por observación, contabilizada una vez en la colección distribuida,

$$
\min_w F(w),\qquad F(w)=\sum_{k=1}^K p_kF_k(w),\qquad p_k=\frac{n_k}{N}.
$$

Los pesos son positivos y suman uno. Sustituyendo $F_k$, se obtiene $F(w)=N^{-1}\sum_k\sum_j\ell(w;x_{k,j},y_{k,j})$. La identidad no exige IID ni centralizar físicamente los datos. Ponderar por cliente definiría, en general, otro objetivo.

**Procedencia:** repaso de semana 2, día 1 y síntesis, §3; estas notas remiten a Yang, §4.3.1, ecuaciones (4.2)–(4.3), pp. 56–57. No se atribuye esta formalización a las páginas 1–2 estudiadas hoy.

### 6.2. Regla de FedAvg y diferencias de parámetros

Sea $S_t\ne\varnothing$ el conjunto de participantes de la ronda. Se supone que todos devuelven resultados compatibles y son aceptados. Si $w^t$ es el modelo inicial común y $w_k^t=w_{k,\tau_k^t}^t$ el modelo local final, en la variante ponderada por muestras de los participantes,

$$
q_k^t=\frac{n_k}{\sum_{h\in S_t}n_h},\qquad
w^{t+1}=\sum_{k\in S_t}q_k^t w_k^t.
$$

Definiendo el desplazamiento con la convención de signo de semana 2,

$$
\delta_k^t=w_k^t-w^t,
$$

y usando que $\sum_{k\in S_t}q_k^t=1$, se obtiene la forma equivalente

$$
w^{t+1}=w^t+\sum_{k\in S_t}q_k^t\delta_k^t.
$$

Con participación completa, $q_k^t=p_k$. Con participación parcial no tienen por qué coincidir, y normalizar por muestras participantes no garantiza por sí solo insesgadez respecto al objetivo global. Si se rechazan resultados o hay plazos, hay que distinguir seleccionados de aceptados y definir el caso sin contribuciones.

**Procedencia:** repaso de semana 2, síntesis, §4, que remite a Yang, algoritmo 4.1, y McMahan et al. (2017), §2 y algoritmo 1. No se modifica la regla de agregación.

### 6.3. Peso explícito e influencia de la actualización

El **peso explícito** es $q_k^t$; depende de las muestras bajo la convención anterior. La contribución vectorial a la actualización de esa ronda es

$$
c_k^t=q_k^t\delta_k^t.
$$

Para explicar la «influencia efectiva» se examinan aquí $c_k^t$, su magnitud y su dirección respecto de las otras contribuciones. No se define una métrica causal universal de importancia. Un peso mayor no garantiza mayor $\|c_k^t\|$; además, contribuciones de gran magnitud pueden cancelarse. La norma de cada término no determina por sí sola la calidad del resultado.

Con SGD sin momentum y tasa común constante $\eta>0$,

$$
\delta_k^t=-\eta\sum_{s=0}^{\tau_k^t-1}g_{k,s}^t.
$$

Aquí $\tau_k^t\in\mathbb Z_{\geq0}$ y $g_{k,s}^t$ es el gradiente medio del minibatch del paso $s$, evaluado en el modelo local $w_{k,s}^t$; si no se realizan pasos, la suma es vacía y el desplazamiento es cero. Los gradientes se evalúan en estados locales que evolucionan. Los pasos afectan al desplazamiento, pero no permiten deducir su magnitud o dirección sin información adicional. Solo bajo el supuesto artificial de un mismo gradiente constante no nulo $g$ en todos los pasos y clientes se tendría exactamente $c_k^t=-\eta q_k^t\tau_k^t g$.

La distinción es un repaso de los días 2–3 de semana 2. No justifica sustituir los pesos por una ponderación por pasos ni demuestra que una normalización concreta sea superior.

## 7. Repaso matemático: duración y tiempo hasta objetivo

### 7.1. Duración idealizada de una ronda síncrona

Con inicio simultáneo, ejecución paralela, velocidades constantes, recepción de todos los resultados seleccionados y costes de comunicación y servidor despreciables,

$$
T_{\mathrm{ronda}}^t
=\max_{k\in S_t} T_{k,\mathrm{loc}}^t
=\max_{k\in S_t}\frac{\tau_k^t}{v_k^t}.
$$

El máximo representa la barrera de finalización paralela. La suma de tiempos locales mediría tiempo-cliente acumulado o una ejecución secuencial bajo los supuestos correspondientes. Si hay comunicación, contención, tareas de servidor o una política distinta de espera, el modelo debe ampliarse.

Esta duración es virtual cuando se calcula mediante velocidades supuestas. El tiempo de pared mide duración transcurrida; el tiempo de CPU contabiliza ejecución de procesador. Ejecutar clientes lógicos en una máquina no hace equivalentes estas tres magnitudes.

### 7.2. Tiempo acumulado hasta un umbral de accuracy

La ronda $t$ transforma $w^t$ en $w^{t+1}$. Tras $R\in\mathbb Z_{\geq0}$ rondas completadas,

$$
T_{\mathrm{acum}}(R)=\sum_{t=0}^{R-1}T_{\mathrm{ronda}}^t,\qquad
T_{\mathrm{acum}}(0)=0.
$$

Sea $A(w^R)\in[0,1]$ la accuracy sobre una evaluación común y $A_\star\in[0,1]$ un umbral prefijado. Si se observa la métrica en cada ronda, incluido el estado inicial, el primer alcance es

$$
R_\star=\min\{R\in\mathbb Z_{\geq0}:A(w^R)\geq A_\star\},
$$

si ese conjunto no está vacío. El tiempo hasta objetivo en el modelo sin costes externos es

$$
T_\star=T_{\mathrm{acum}}(R_\star).
$$

Si la duración por ronda es constante, $T_\star=R_\star T_{\mathrm{ronda}}$. Si varía, se usa la suma. Los costes adicionales incluidos en una medición extremo a extremo deben declararse y contabilizarse con la misma frontera en las comparaciones.

Si el umbral no se alcanza dentro del presupuesto, se informa de ese hecho, del presupuesto y de la calidad observada; no se asigna un tiempo de éxito ficticio. Una evaluación menos frecuente limita la precisión del primer alcance observado. Alcanzar el umbral una vez no prueba convergencia matemática ni estabilidad posterior.

**Procedencia de ambos modelos:** elaboraciones didácticas ya documentadas en [semana 2, día 4, §§4 y 6–7](../semana2/semana_02_dia_04.md), no fórmulas atribuidas a Yang, §1.1, ni a una sección de Luzón no inspeccionada.

## 8. Cuatro ejemplos resueltos

**Todos los valores de este apartado son hipotéticos y facilitados como ejercicios. No se ha ejecutado ningún entrenamiento.** En A y B participan y se aceptan los tres clientes, por lo que $q_k^t=p_k$. Se omiten los superíndices de ronda en las tablas.

### A. Mismas muestras y distinto número de pasos

| Cliente | Muestras $n_k$ | Pasos $\tau_k$ | Peso explícito $q_k$ |
|---|---:|---:|---:|
| A | 1000 | 100 | $1/3$ |
| B | 1000 | 50 | $1/3$ |
| C | 1000 | 10 | $1/3$ |

Como $N=3000$, los tres pesos son $1000/3000=1/3$. El total de 160 pasos no interviene en ese denominador:

$$
w^{t+1}=w^t+\frac13\delta_A^t+\frac13\delta_B^t+\frac13\delta_C^t.
$$

Las contribuciones pueden diferir porque los desplazamientos pueden ser distintos. Bajo el supuesto adicional artificial del mismo gradiente constante $g\ne0$, sus magnitudes serían proporcionales a $100/3$, $50/3$ y $10/3$. Sin ese supuesto no se deduce ese orden. Tampoco se deducen las épocas sin conocer minibatches y política de recorrido.

**Error que se corrige:** asignar más peso explícito a A por sus 100 pasos. El peso por muestras es igual; lo que puede cambiar es su actualización.

### B. Diferentes muestras y pasos: el peso no ordena la influencia

| Cliente | Muestras $n_k$ | Pasos $\tau_k$ | Peso explícito $q_k$ |
|---|---:|---:|---:|
| A | 500 | 200 | $1/6$ |
| B | 1000 | 50 | $1/3$ |
| C | 1500 | 10 | $1/2$ |

El total vuelve a ser $N=3000$. Los pesos son $500/3000=1/6$, $1000/3000=1/3$ y $1500/3000=1/2$, cuya suma es uno:

$$
w^{t+1}=w^t+\frac16\delta_A^t+\frac13\delta_B^t+\frac12\delta_C^t.
$$

El orden de los pesos es C > B > A. **No garantiza ese orden para las magnitudes de las contribuciones.** Como contraejemplo didáctico condicionado al mismo gradiente constante $g\ne0$ y a una tasa común,

$$
q_A\tau_A=\frac{100}{3},\qquad
q_B\tau_B=\frac{50}{3},\qquad
q_C\tau_C=5.
$$

En ese caso particular, $\|c_A\|>\|c_B\|>\|c_C\|$, justo el orden inverso, porque las magnitudes son $\eta q_k\tau_k\|g\|$. Sin conocer los gradientes reales no se puede afirmar ese orden: importan la trayectoria, la dirección y las posibles cancelaciones. Los pesos y pasos suministrados no determinan por sí solos los modelos finales ni la accuracy.

**Justificación requerida:** para discutir influencia hay que examinar $q_k\delta_k$, no solo $q_k$, $n_k$ o $\tau_k$ por separado.

### C. Rondas más rápidas, pero un 25 % más de tiempo total

Se supone que ambos métodos alcanzan por primera vez el mismo umbral de accuracy sobre una evaluación comparable, con las siguientes duraciones constantes y la misma frontera de costes:

| Método hipotético | Rondas hasta objetivo | Segundos/ronda | Tiempo hasta objetivo |
|---|---:|---:|---:|
| FedAvg | 100 | 20 | $100\cdot20=2000$ s |
| Otro método | 250 | 10 | $250\cdot10=2500$ s |

El segundo método tarda $2500-2000=500$ s más. Tomando FedAvg como referencia,

$$
\frac{2500-2000}{2000}\cdot100=25\,\%.
$$

Reducir a la mitad la duración por ronda no compensa necesitar 2,5 veces más rondas en este ejercicio. No son resultados observados de FedAvg ni de otro algoritmo identificado.

### D. Más rondas, pero una reducción temporal del 10 %

Se mantienen las mismas condiciones de comparabilidad del caso C, con nuevos valores hipotéticos:

| Método hipotético | Rondas hasta objetivo | Segundos/ronda | Tiempo hasta objetivo |
|---|---:|---:|---:|
| FedAvg | 100 | 30 | $100\cdot30=3000$ s |
| Otro método | 180 | 15 | $180\cdot15=2700$ s |

El ahorro es $3000-2700=300$ s. La reducción relativa respecto a FedAvg es

$$
\frac{3000-2700}{3000}\cdot100=10\,\%.
$$

El segundo método necesita más rondas, pero alcanza antes el objetivo bajo estos supuestos. Los casos C y D ilustran por qué las curvas por rondas y por tiempo responden a preguntas distintas; no prueban superioridad experimental ni convergencia matemática.

## 9. Autoevaluación: resultados comunicados y respuestas de referencia

### 9.1. Registro de resultados reales aportados por el usuario

| Aspecto | Resultado o valoración comunicada |
|---|---|
| Evaluación inicial | **6,1/10** |
| Evaluación de refuerzo | **9/10** |
| Fortalezas | Comprensión de data silos, heterogeneidad computacional y aislamiento de variables experimentales. |
| Error inicial | Confusión entre ponderación por muestras y ponderación por pasos locales. |
| Dificultad inicial | Comprensión del tiempo total hasta alcanzar una accuracy objetivo. |
| Resultado del refuerzo | Ambos conceptos reforzados satisfactoriamente; en la pregunta 8 faltó justificar la influencia efectiva. |

Las puntuaciones y valoraciones se registran como información personal comunicada, sin recalificarlas ni inferir el dominio de otras lecturas. Al cerrar la jornada, el usuario ha facilitado los diez temas de los enunciados originales. Se registran como **síntesis de esas preguntas, no transcripciones literales**; no se dispone de respuestas personales literales ni de un desglose de puntuación por pregunta. La observación sobre la **pregunta 8 original** se refiere al cálculo de pesos con cantidades diferentes de muestras y pasos y a la justificación de la influencia efectiva.

### 9.2. Síntesis de las preguntas originales y respuestas de referencia

Se mantienen el orden y los temas comunicados por el usuario. Los enunciados siguientes son **síntesis, no transcripciones literales de las preguntas originales**. Las respuestas son de referencia para el repaso, no reproducciones de las respuestas personales ni nuevas calificaciones.

**1. Paradoja del Big Data y data silos: ¿cómo puede haber muchos datos y pocos utilizables para una tarea?**\
El volumen global no equivale a disponibilidad local, pertinencia o acceso autorizado. Los silos fragmentan la información entre propietarios o custodios; reunir datos útiles puede requerir obtención, etiquetado e integración.

**2. Relación y diferencias entre edge computing y FL: ¿son equivalentes?**\
No. Edge computing describe la ubicación del procesamiento; FL, una forma de entrenamiento colaborativo con datos locales. Ejecutar inferencia en un dispositivo no implica FL, y la colaboración federada también puede organizarse entre servidores de instituciones.

**3. Ausencia de garantías automáticas de privacidad: ¿basta con que los registros no salgan del cliente?**\
No. Las actualizaciones dependen de los datos y pueden permitir inferencias sobre ellos. La privacidad requiere analizar lo que observa el adversario y las protecciones aplicadas; no se deduce solo del almacenamiento local.

**4. Heterogeneidad computacional en escenarios IID: ¿puede existir y qué efectos tiene?**\
Sí. Datos procedentes de una distribución común no implican hardware o velocidades iguales. Con pasos fijos pueden aparecer tiempos distintos; con un presupuesto temporal común, cantidades de pasos distintas. IID tampoco garantiza objetivos empíricos idénticos ni demuestra por sí solo un deterioro de la convergencia.

**5. Pesos explícitos e influencia efectiva en FedAvg: ¿qué diferencia existe?**\
En la variante ponderada por muestras, el peso explícito es $q_k=n_k/\sum_{h\in S_t}n_h$. La contribución vectorial es $q_k\delta_k$ y depende también del desplazamiento local. Más pasos no aumentan automáticamente el peso ni garantizan mayor contribución, mejor dirección o mayor calidad. En el ejemplo A, los tres pesos son $1/3$.

**6. Duración de ronda frente a tiempo hasta una accuracy objetivo: ¿por qué no basta con comparar segundos por ronda?**\
Porque importa cuántas rondas se necesitan para alcanzar la misma calidad. Con duración constante se calcula $T_\star=R_\star T_{\mathrm{ronda}}$; con duración variable se suman los costes. El ejemplo C da 2000 frente a 2500 s: el método de rondas más cortas tarda un 25 % más hasta el objetivo.

**7. Justificación de comenzar con datos IID: ¿qué permitiría controlar?**\
Permitiría reducir la heterogeneidad de distribución introducida deliberadamente y estudiar con mayor separación el efecto de capacidad computacional y trabajo local. Aun así deben controlarse tamaños, inicialización, modelo, optimizador, batch, participación y presupuesto. IID no garantiza igualdad exacta de pérdidas empíricas. Es una justificación de una propuesta metodológica, no una selección definitiva ni una garantía de convergencia.

**8. Cálculo de pesos FedAvg con distintas muestras y pasos: ¿cómo se resuelve el ejemplo B y qué falta para justificar la influencia?**\
Con 500, 1000 y 1500 muestras, los pesos son $1/6$, $1/3$ y $1/2$, aunque se realicen 200, 50 y 10 pasos. Para discutir influencia hay que examinar $q_k\delta_k$, sus magnitudes y direcciones; los datos dados no determinan ese orden. Bajo el supuesto artificial de gradiente común constante, A tendría la mayor magnitud de contribución, pero no es una conclusión general. La observación registrada sobre la pregunta 8 es que faltó explicitar esta justificación.

**9. Comparación temporal entre 100 rondas de 30 s y 180 rondas de 15 s: ¿cuál alcanza antes el mismo objetivo?**\
El primer caso tarda $100\cdot30=3000$ s y el segundo $180\cdot15=2700$ s. El segundo reduce el tiempo en 300 s, un $300/3000=10\,\%$, aunque necesita más rondas. Se supone la misma accuracy objetivo y costes comparables.

**10. Compromiso entre accuracy y duración de ronda: ¿una ronda más corta garantiza un método preferible?**\
No. Puede necesitar más rondas, alcanzar distinta calidad o no llegar al umbral dentro del presupuesto. La comparación debe considerar conjuntamente calidad, trabajo y tiempo, con un objetivo de calidad o presupuesto común bien definido. Los ejemplos C y D muestran que rondas más cortas pueden aumentar o reducir el tiempo total; no prueban superioridad de un algoritmo.

### 9.3. Errores conceptuales y corrección

- **Peso por pasos:** sustituir $n_k/N$ por la proporción de pasos confunde objetivo y trabajo. Se corrige calculando los pesos de A y B y examinando después los desplazamientos.
- **Orden de influencia:** responder solo con el cliente de mayor peso o más pasos omite la dependencia de $q_k\delta_k$ y de su dirección. La justificación sigue siendo un punto que debe explicitarse, conforme a la observación de la pregunta 8 original.
- **Tiempo hasta accuracy:** comparar solo segundos/ronda ignora cuántas rondas requiere el objetivo. Se corrige con $T_{\mathrm{acum}}(R_\star)$ y los ejercicios C–D.

El refuerzo satisfactorio se registra en el alcance comunicado por el usuario; no constituye validación de una hipótesis del TFG ni un resultado experimental.

## 10. Seguimiento del proyecto y pendientes

### 10.1. Saneamiento al inicio de la jornada

Antes de elaborar este apunte se actualizaron README, continuidad y documentos de contexto; se corrigieron rutas de semana 1 y la editorial de Yang, y se cercó el diagrama Mermaid inicial. La comparación previa al saneamiento confirmó que el traslado de los cuatro apuntes conservaba su contenido textual, normalizando saltos de línea. Las referencias añadidas al apunte inicial identifican la trazabilidad local utilizada.

El registro del saneamiento está en [decisions.md](../../decisions.md), entrada del 30/11/2026. En aquella fase los cambios y el traslado se conservaron sin preparar para commit. La instrucción de cierre posterior autoriza su versionado conjunto con el día 11 tras validar y revisar el índice; los archivos de Serena quedan excluidos.

### 10.2. Tutor y continuidad

- Se mantiene el **seguimiento con el tutor previsto para el 07/12/2026**. No se afirma que exista una reunión confirmada, que se haya enviado el correo o que haya respuesta.
- Las cinco preguntas previas siguen en [questions.md](../../questions.md). El envío previsto originalmente para el 30/11 y el seguimiento del 07/12 son hitos distintos.
- Esta jornada documenta la lectura y las evaluaciones comunicadas; no acredita que todas las actividades personales de las semanas 1–2 estén terminadas.
- Continúan pendientes las lecturas detalladas del estado del arte, la matriz de literatura, la revisión del borrador de memoria, la factibilidad CPU y la definición y validación del protocolo.
- El cotejo de los localizadores queda registrado según la confirmación del usuario: verificación de los PDF originales realizada mediante ChatGPT, no directamente mediante Codex. La denominación de agregación es sección V, apartado c), *Aggregation Strategy*, p. 832, p. 9 del PDF. No se añaden referencias nuevas ni se modifica la matriz bibliográfica.

### 10.3. Alcance y límites

Se mantiene la pregunta provisional sobre trabajo local desigual en FL síncrono y el compromiso entre calidad, convergencia y eficiencia temporal. No se seleccionan algoritmos, datasets, modelos ni frameworks. No hay propuesta original aprobada, experimentos realizados ni resultados empíricos derivados de estos ejemplos. Las horas planificadas no se registran como tiempo efectivo medido.

## 11. Referencias bibliográficas y documentos de continuidad

Se reutilizan exclusivamente entradas de [references.bib](../../../references/references.bib):

1. Yang, Q., Liu, Y., Cheng, Y., Kang, Y., Chen, T. y Yu, H. (2019). *Federated Learning*. Morgan & Claypool Publishers. DOI: [10.2200/S00960ED2V01Y201910AIM043](https://doi.org/10.2200/S00960ED2V01Y201910AIM043). ISBN electrónico: 9781681736983. Clave: `2019YangFederated`. Lectura de hoy comunicada: §1.1, *Motivation*, pp. impresas 1–2, PDF 21–22, con verificación mediante ChatGPT comunicada por el usuario. Las páginas 56–60 corresponden al repaso de semana 2, no a una lectura nueva.
2. Luzón, M. V., Rodríguez-Barroso, N., Argente-Garrido, A., Jiménez-López, D., Moyano, J. M., Del Ser, J., Ding, W. y Herrera, F. (2024). *A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends*. IEEE/CAA Journal of Automatica Sinica, 11(4), 824–850. DOI: [10.1109/JAS.2024.124215](https://doi.org/10.1109/JAS.2024.124215). Clave: `luzonTutorialFederatedLearning2024`. Sección II, pp. 825–826; III-D, pp. 828–829; sección V, apartado c), *Aggregation Strategy*, p. 832, PDF 9. Verificación de originales mediante ChatGPT comunicada por el usuario; sin inspección directa de Codex.
3. McMahan, B., Moore, E., Ramage, D., Hampson, S. y Agüera y Arcas, B. (2017). *Communication-Efficient Learning of Deep Networks from Decentralized Data*. AISTATS, PMLR 54, 1273–1282. [Publicación original](https://proceedings.mlr.press/v54/mcmahan17a.html). arXiv: 1602.05629. Clave: `pmlr-v54-mcmahan17a`. Referencia del repaso de FedAvg; sin nueva lectura detallada en esta sesión.

Continuidad: [MEMORIA_PROYECTO_TFG.md](../../../MEMORIA_PROYECTO_TFG.md), [scope.md](../../scope.md), [decisions.md](../../decisions.md) y [questions.md](../../questions.md). La síntesis de semana 2 mantiene la trazabilidad de las formulaciones reutilizadas.

## 12. Validación documental de la sesión

- Recalculados con aritmética exacta los pesos, las contribuciones del supuesto de gradiente constante y los porcentajes temporales de A–D; comprobados la equivalencia entre parámetros y diferencias y casos operativos del modelo temporal.
- Comprobadas las tres claves bibliográficas y los destinos de los enlaces locales; no se añaden entradas BibTeX. La verificación de los localizadores en los PDF originales se atribuye a ChatGPT según la confirmación del usuario, sin atribuirla a Codex.
- Revisados notación, supuestos y separación entre ejemplos, lecturas comunicadas y resultados personales. Los modelos temporales no se han calibrado ni ejecutado como experimento.
- En la preparación inicial se ejecutaron `git status` y `git diff --check` y se conservaron los cambios sin preparar para commit. El cierre autoriza un commit selectivo del saneamiento y el día 11 y `git push origin main`, condicionado a la validación final y revisión del índice. El hash y el resultado se verifican en Git y en el informe de cierre; Serena queda fuera del versionado.
