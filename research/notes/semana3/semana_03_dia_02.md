# Semana 3 — Día 2: Definición, categorías y formulación matemática del aprendizaje federado

**Fase:** Fundamentos teóricos\
**Fecha planificada:** 08/12/2026\
**Fecha real de realización:** 01/12/2026\
**Jornada:** 12 de 121 previstas; semana 3, día de trabajo 2\
**Tema:** Definición formal de FL, categorías, coordinación y relación entre objetivo, agregación y trabajo local.

## 1. Objetivo, fuentes y trazabilidad

El objetivo de la jornada es conectar la caracterización del aprendizaje federado con su formulación operativa. Se distinguen el reparto de los datos, la arquitectura de comunicación y el protocolo de coordinación; después se recuperan las ecuaciones de optimización estudiadas anteriormente. El punto central de refuerzo es por qué realizar más entrenamiento local no justifica automáticamente asignar mayor importancia a los datos del cliente.

### 1.1. Fuentes originales y localizadores comunicados

| Fuente existente | Contenido de referencia | Localización |
|---|---|---|
| Yang et al. (2019), `2019YangFederated` | Capítulo 1, *Introduction*; §1.2, *Federated Learning as a Solution*; §1.2.1, *The Definition of Federated Learning*; §1.2.2, *Categories of Federated Learning* | pp. impresas 3–10; pp. 23–30 del PDF |
| Yang et al. (2019), misma clave | Ecuación (1.1), $\delta$-performance loss | p. impresa 4; p. 24 del PDF |
| Yang et al. (2019), misma clave | Figuras 1.1 y 1.2: arquitecturas cliente-servidor y peer-to-peer | p. impresa 6; p. 26 del PDF |
| Yang et al. (2019), misma clave | Figuras 1.3 y 1.4: HFL y VFL | p. impresa 8; p. 28 del PDF |
| Yang et al. (2019), misma clave | Figura 1.5: FTL | p. impresa 9; p. 29 del PDF |
| Luzón et al. (2024), `luzonTutorialFederatedLearning2024` | Comparación con fundamentos, arquitecturas, categorías, privacidad y diseño de escenarios | Trazabilidad previa: §§II–III, pp. 825–829; §V, pp. 831–833; apartado c), *Aggregation Strategy*, p. 832 |

**Procedencia de la comprobación:** el usuario comunica que los localizadores del libro han sido contrastados mediante ChatGPT con el PDF disponible en su proyecto de ChatGPT. Las correspondencias de páginas de las figuras y de la ecuación usan el desplazamiento de 20 páginas indicado para esa copia. Codex no afirma haber inspeccionado esos PDF en esta sesión. Para Luzón se conserva la trazabilidad ya documentada en las jornadas anteriores, sin declarar una nueva lectura del original.

### 1.2. Formulaciones previas y elaboración de estos apuntes

- **Fuentes originales:** definición y categorías de Yang, y condición de rendimiento de su ecuación (1.1), con la procedencia externa anterior. No se presentan las propiedades didácticas como una lista literal de axiomas del libro.
- **Formulaciones recuperadas:** objetivos local/global, SGD y FedAvg proceden del repaso de [semana 2, día 5, §§3–5](../semana2/semana_02_dia_05.md). Allí se remite a Yang, §§4.3.1–4.3.2, pp. 56–60, y a McMahan et al. (2017), §2 y algoritmo 1. Estas ecuaciones **no se atribuyen a la sección 1.2** estudiada hoy.
- **Modelos temporales:** se recuperan de [semana 2, día 4, §§4 y 6–7](../semana2/semana_02_dia_04.md); son idealizaciones didácticas del proyecto, no una simulación calibrada.
- **Elaboraciones didácticas:** explicaciones, tablas, diagramas Mermaid, demostración de equivalencia y envolvente convexa. Los diagramas no reproducen las figuras originales.
- **Ejemplos matemáticos hipotéticos:** hospitales, escalares, cuadráticas y ejercicios vectoriales. Ninguno representa datos clínicos reales ni un entrenamiento ejecutado.
- **Aplicación al TFG:** se relacionan los conceptos con el alcance provisional, sin elegir un algoritmo ni aprobar un diseño experimental.

**Referencia de continuidad indicada:** `925cb8a550a0c22c8f1ccc77ebfc45278d13fb1a`, cierre del día 11. **HEAD observado al iniciar esta jornada:** `416860f415c751eec1a4dfa5fc75c05ae4d65c68`, posterior al anterior, con mensaje `chore: configure Serena for TFG`. El repositorio parte sin cambios pendientes. La revisión de cierre confirma que el primero es ancestro del segundo y que este es el único commit del intervalo: añade los dos archivos de Serena y conserva los mismos contenidos y modos de todos los archivos anteriores. Se conserva ese historial y no se modifica ni se prepara configuración de Serena durante el día 12.

## 2. Definición del aprendizaje federado y tolerancia de rendimiento

### 2.1. Colaboración, datos locales y modelos

El aprendizaje federado permite que varios propietarios o custodios de datos colaboren en la construcción de modelos sin reunir sus registros originales en una colección central accesible a todos. Los participantes realizan operaciones sobre sus datos y comunican información derivada del modelo, como parámetros o actualizaciones, según el protocolo.

Como **síntesis didáctica** de la caracterización estudiada en Yang, se pueden organizar cuatro propiedades: colaboración entre participantes; permanencia de los datos originales con sus propietarios; intercambio de información de modelos, con mecanismos de protección cuando correspondan; y búsqueda de un rendimiento comparable al entrenamiento centralizado. Esta organización no reproduce cuatro axiomas enumerados literalmente por los autores.

Mantener los datos en origen no hace automáticamente privadas todas las comunicaciones. Las actualizaciones dependen de los datos y pueden revelar información. Deben distinguirse la ubicación de los registros y las garantías frente a lo que un observador puede inferir. La conveniencia de mecanismos adicionales depende del escenario; no se introduce ninguno en el TFG por esta explicación.

También se separan dos fases:

- **Entrenamiento:** estimar o actualizar parámetros a partir de datos y de un objetivo de aprendizaje. En FL incluye trabajo local e intercambios para coordinarlo.
- **Inferencia:** utilizar un modelo ya obtenido para producir una predicción. Ejecutar predicciones localmente no implica estar entrenando de forma federada.

Buscar un resultado cercano al centralizado es un objetivo deseable de comparación. No está garantizado para cualquier partición, modelo, política de comunicación, optimizador o presupuesto.

### 2.2. $\delta$-performance loss: ecuación (1.1)

La condición de tolerancia estudiada se expresa como

$$
\left|V_{\mathrm{SUM}}-V_{\mathrm{FED}}\right|<\delta.
$$

| Símbolo | Significado |
|---|---|
| $M_{\mathrm{SUM}}$ | Modelo de referencia entrenado de forma centralizada sobre la colección reunida conceptualmente. |
| $M_{\mathrm{FED}}$ | Modelo obtenido mediante aprendizaje federado. |
| $V_{\mathrm{SUM}}$ | Rendimiento evaluado de $M_{\mathrm{SUM}}$ con la métrica elegida. |
| $V_{\mathrm{FED}}$ | Rendimiento evaluado de $M_{\mathrm{FED}}$ con la misma métrica y condiciones comparables. |
| $\delta>0$ | Tolerancia admitida para la diferencia de rendimiento, en unidades compatibles con la métrica. |

El valor absoluto mide la separación sin imponer cuál de los modelos obtiene mayor valor. Si el rendimiento federado supera al centralizado, se toma igualmente la magnitud de la diferencia. El nombre *performance loss* no convierte esa expresión en la función de pérdida de entrenamiento $F$ ni demuestra que FL siempre rinda peor.

La desigualdad es **estricta**: si la diferencia es exactamente $\delta$, no satisface la condición. La referencia centralizada y la federada deben compararse con una evaluación definida de igual manera; la expresión no garantiza la calidad de una comparación que mezcle conjuntos o métricas.

**Ejemplo hipotético:** accuracy centralizada de 96 % y federada de 92,5 %. La diferencia es $|96-92{,}5|=3{,}5$ puntos porcentuales. No satisface una tolerancia de 3 puntos, sí una de 4 y tampoco satisface una de exactamente 3,5 puntos.

En escala de fracción, $|0{,}96-0{,}925|=0{,}035$; las tolerancias equivalentes son $0{,}03$ y $0{,}04$. No se debe comparar $0{,}035$ con el número 3 sin convertir unidades. La disminución relativa respecto al 96 % sería $(3{,}5/96)\cdot100\approx3{,}6458\,\%$, distinta de 3,5 puntos porcentuales.

La condición caracteriza una tolerancia de rendimiento evaluado. No da una tasa de convergencia, no indica cuánto tardó el entrenamiento y no es una garantía universal de convergencia o de igualdad de modelos.

## 3. Arquitecturas y protocolos de coordinación

### 3.1. Arquitectura cliente-servidor

Un servidor coordina los intercambios y mantiene el estado global, mientras los clientes conservan sus datos y entrenan localmente. La arquitectura describe **quién se comunica con quién y qué papel desempeña**. No fija por sí sola el instante de agregación.

En una coordinación **síncrona**, el servidor distribuye una versión del modelo y espera las contribuciones requeridas por la política de la ronda antes de completar la agregación. La barrera de sincronización separa esa fase local de la actualización global. Los clientes requeridos pueden ser un subconjunto de los existentes; también deben explicitarse las políticas de plazos, aceptación y fallos.

Un *straggler* es un participante cuyo resultado llega relativamente tarde para la política considerada, por ejemplo por cómputo, comunicación o mayor carga. Si se espera su resultado, puede retrasar la barrera. Síncrono no significa mismo hardware, igual número de pasos ni participación obligatoria de todos los clientes existentes.

```mermaid
flowchart TD
    S["Servidor: modelo global de la ronda t"]
    P["Seleccionar participantes requeridos"]
    A["Cliente A: entrenamiento local"]
    B["Cliente B: entrenamiento local"]
    R["Barrera: esperar los resultados requeridos"]
    G["Agregar y obtener el modelo de la ronda siguiente"]
    S --> P
    P --> A
    P --> B
    A --> R
    B --> R
    R --> G
    G --> S
```

### 3.2. Cliente-servidor asíncrono y staleness

En una coordinación **asíncrona**, el servidor puede incorporar contribuciones a medida que llegan, sin una barrera común para todos los resultados de una ronda. Sigue existiendo un servidor; lo que cambia es la coordinación.

Mientras un cliente entrena a partir de una versión recibida, el servidor puede haber incorporado otros resultados. Cuando llega la actualización, puede estar basada en un modelo anterior al vigente: esto es *staleness* o antigüedad de la actualización. Puede medirse mediante versiones de servidor transcurridas o tiempo, según el protocolo. No equivale al número de pasos locales ni determina por sí sola cuánto debe pesar una actualización.

```mermaid
flowchart TD
    S["Servidor: estado global vigente"]
    A["Cliente A: entrena con la version recibida"]
    B["Cliente B: entrena con su version recibida"]
    E["Llega un resultado: identificar su version de origen"]
    U["Incorporar segun la regla asincrona del protocolo"]
    S --> A
    S --> B
    A --> E
    B --> E
    E --> U
    U --> S
```

El nodo de llegada representa eventos individuales; el diagrama no exige esperar ambos resultados. No se propone aquí una regla asíncrona ni se aplica sin más el FedAvg por rondas a este caso. Sirve para separar arquitectura y sincronía.

### 3.3. Peer-to-peer

En una arquitectura *peer-to-peer*, los participantes intercambian información entre pares y no dependen de un único servidor fijo que agregue todas las contribuciones. La topología y las reglas de mezcla o consenso forman parte del diseño.

```mermaid
flowchart LR
    A["Par A: datos y modelo locales"]
    B["Par B: datos y modelo locales"]
    C["Par C: datos y modelo locales"]
    A <--> B
    B <--> C
    C <--> A
```

Este esquema didáctico muestra tres pares, no una topología obligatoria. Peer-to-peer tampoco es sinónimo de asincronía: la arquitectura y el protocolo de coordinación son dimensiones separadas. Los diagramas se elaboran para los apuntes y no son copias de las figuras 1.1–1.2 de Yang.

## 4. Categorías de aprendizaje federado

### 4.1. Identificadores, características y etiquetas

Para describir un participante $i$ se distinguen:

- $I_i$: conjunto de identificadores de individuos o muestras registrados. Sirve para describir qué entidades aparecen en cada colección.
- $X_i$: espacio o esquema de características disponibles; incluye qué variables describen a cada entidad y cómo se representan.
- $Y_i$: espacio de etiquetas o respuestas de la tarea, cuando el aprendizaje es supervisado. No todos los participantes tienen necesariamente etiquetas observadas.

El *sample space* se utiliza aquí en el sentido de entidades o muestras de la colección representadas mediante $I_i$; no se confunde con un espacio muestral probabilístico $\Omega$. La compatibilidad de $X_i$ o $Y_i$ no significa que las distribuciones estadísticas o las frecuencias de clases sean iguales.

Las relaciones de igualdad o diferencia entre estos espacios describen **casos idealizados**. En la clasificación pueden existir solapamientos parciales; no debe interpretarse $I_i\ne I_j$ como prueba de conjuntos disjuntos ni $X_i\ne X_j$ como ausencia total de características compartidas.

### 4.2. Horizontal Federated Learning: HFL

HFL corresponde principalmente a una partición **por muestras**: los participantes tienen observaciones distintas y características compatibles para un modelo común. En un caso ideal, $X_i=X_j$ y las etiquetas tienen significado compatible, mientras los identificadores difieren. La igualdad expresa compatibilidad de representación, no igualdad de los valores observados.

**Tabla hipotética de hospitales regionales:**

| Participante | ID de paciente ficticio | Edad | Presión arterial | Etiqueta compatible |
|---|---|---:|---:|---|
| Hospital A | A01 | 35 | 120 | Sin diagnóstico objetivo |
| Hospital A | A02 | 70 | 145 | Con diagnóstico objetivo |
| Hospital B | B01 | 42 | 128 | Sin diagnóstico objetivo |
| Hospital B | B02 | 78 | 150 | Con diagnóstico objetivo |

Las columnas coinciden y cambian las filas de pacientes. No son registros clínicos reales ni se pretende una regla diagnóstica a partir de esos valores. De manera análoga, bancos regionales podrían compartir un esquema de variables con clientes distintos.

HFL es compatible tanto con particiones IID como non-IID. Dos hospitales pueden utilizar las mismas variables y tener proporciones de edades o diagnósticos muy diferentes. La forma de partición y la distribución de los datos responden a preguntas distintas.

### 4.3. Vertical Federated Learning: VFL

VFL corresponde principalmente a una partición **por características** sobre individuos con solapamiento significativo. Cada parte aporta variables complementarias de entidades que se pueden relacionar mediante un procedimiento de correspondencia. No exige que todas las características se almacenen juntas para plantear la colaboración.

**Tabla hipotética de banco y aseguradora:**

| ID ficticio compartido | Banco: ingresos | Banco: deuda | Banco: etiqueta de impago | Aseguradora: historial de pólizas |
|---|---|---|---|---|
| U01 | Disponible en banco | Disponible en banco | Disponible en banco | Disponible en aseguradora |
| U02 | Disponible en banco | Disponible en banco | Disponible en banco | Disponible en aseguradora |

La tabla es una vista explicativa de qué posee cada parte, no una instrucción de centralizar las columnas. Los individuos se solapan y las características son complementarias. Las etiquetas pueden estar únicamente en el banco; compartir un espacio de tarea no supone que todas las partes observen $y$.

La alineación de entidades y el intercambio requerido introducen cuestiones distintas de la simple media de vectores de modelos HFL. No se debe aplicar automáticamente el FedAvg de estos apuntes a cualquier partición vertical.

### 4.4. Federated Transfer Learning: FTL

FTL utiliza transferencia de conocimiento cuando las diferencias entre dominios y el solapamiento limitado de muestras y características hacen insuficiente una formulación directa como HFL o VFL. No basta con afirmar que dos bases de datos son diferentes: debe existir alguna relación aprovechable entre sus tareas, representaciones o modelos.

**Ejemplo tabular hipotético con solapamiento reducido:**

| Organización | Identificadores de muestras | Características propias | Tarea local ilustrativa |
|---|---|---|---|
| A | A01, A02, U03 | Ingresos, deuda | Predicción de impago |
| B | U03, B01, B02 | Navegación, actividad de compra | Predicción de comportamiento de compra |

Solo U03 aparece en ambas colecciones y las características son distintas. El ejemplo motiva estudiar transferencia entre dominios relacionados; no demuestra que esas tareas puedan transferirse eficazmente ni que un solo individuo compartido permita entrenar con éxito. Las etiquetas también pueden diferir según la formulación.

Para comprender cómo se puede transferir conocimiento, se distinguen tres modalidades conceptuales:

1. **Instance-based FTL:** seleccionar o reponderar la información asociada a ejemplos de un dominio para aprovecharla en otro. En un contexto federado deben respetarse las restricciones de acceso e intercambio; la idea no autoriza exportar registros brutos ni constituye por sí misma un protocolo privado.
2. **Feature-based FTL:** aprender o relacionar representaciones de características que permitan conectar los dominios. La alineación puede requerir correspondencias o estructura compartida; tener vectores de igual dimensión no basta para justificarla.
3. **Model-based FTL:** transferir conocimiento de modelos, parámetros o componentes para orientar el aprendizaje de otro dominio. Reutilización, adaptación o regularización son posibilidades conceptuales; deben comprobarse compatibilidad y utilidad.

Estas descripciones desarrollan didácticamente los mecanismos de transferencia solicitados; no son tres algoritmos universales de FTL ni se atribuye al libro una implementación concreta no inspeccionada. Transferir conocimiento tampoco garantiza mejorar: una relación inadecuada puede producir transferencia negativa.

### 4.5. Comparación

| Categoría | Reparto predominante | Relación entre entidades | Relación entre características | Ejemplo hipotético |
|---|---|---|---|---|
| HFL | Por muestras | Diferentes muestras, con posible solapamiento según el caso | Espacios compatibles | Hospitales regionales |
| VFL | Por características | Solapamiento significativo | Variables complementarias, posiblemente con algunas compartidas | Banco y aseguradora |
| FTL | Entre dominios que requieren transferencia | Solapamiento reducido o correspondencias limitadas | Diferencias importantes; puede existir estructura relacionable | Organizaciones con tareas y representaciones relacionadas |

La tabla no convierte fronteras cualitativas en umbrales matemáticos universales. La clasificación de un caso real requiere conocer las colecciones, la tarea y los mecanismos de colaboración.

## 5. Delimitación del TFG y dimensiones de heterogeneidad

El escenario de trabajo se describe mediante tres ejes:

| Eje | Escenario considerado en el TFG | Qué no implica |
|---|---|---|
| Organización de los datos | HFL: muestras de clientes con características y etiquetas compatibles | No exige IID ni igual tamaño de datos |
| Arquitectura | Cliente-servidor | No obliga por sí misma a sincronía |
| Coordinación | Síncrona, por elección deliberada del problema estudiado | No exige idénticos pasos ni esperar a todos los clientes existentes |

Esta delimitación mantiene el punto de partida ya documentado. No equivale a aprobación del tutor ni cierra algoritmo, dataset, modelo, framework o protocolo.

| Fuente de heterogeneidad | Qué cambia | Precaución para el análisis |
|---|---|---|
| Computacional | Velocidad, recursos o disponibilidad de cómputo | Puede cambiar el tiempo con trabajo fijo |
| Estadística | Distribuciones u objetivos empíricos locales | No se deduce únicamente del hardware o del tamaño local |
| Volumen de datos | Número $n_i$ de muestras locales | Puede cambiar los pasos por época y los pesos por muestras |
| Trabajo local | Pasos, recorridos o ejemplos efectivamente procesados | Puede ser desigual incluso con hardware idéntico |
| Comunicación | Latencias, capacidad o disponibilidad de los enlaces | Puede generar retrasos sin menor capacidad de cálculo |

El objeto principal sigue siendo estudiar FL síncrono bajo heterogeneidad computacional y trabajo local desigual, atendiendo a agregación y al compromiso entre calidad, convergencia y eficiencia temporal. La heterogeneidad estadística se considera inicialmente un factor a controlar y, posteriormente, un posible factor de interacción o robustez. Comenzar con IID es una propuesta para aislar efectos, todavía pendiente de validación metodológica; resolver de forma general los datos non-IID no se convierte en el objetivo principal.

## 6. Formalización matemática recuperada de jornadas anteriores

### 6.1. Correspondencia de notación

Se adopta la notación solicitada para esta jornada y se explicita su equivalencia con la anterior para evitar que un mismo símbolo cambie de significado sin advertencia.

| Concepto | Notación de hoy | Notación de semana 2 y día 11 |
|---|---|---|
| Número de clientes | $N$ | $K$ |
| Índice de cliente | $i$ | $k$ |
| Total de muestras | $n$ | $N$ |
| Índice de paso local | $k$ | $s$ |
| Diferencia de parámetros | $\Delta_i^t$ | $\delta_k^t$, con el índice de cliente anterior |
| Velocidad de cálculo | $s_i$ | $v_k$ |

La tolerancia $\delta$ de la ecuación (1.1) no es una actualización local. El signo se conserva: $\Delta_i^t$ es **modelo final menos modelo inicial**. La tasa de aprendizaje continúa siendo $\eta$ y $t$ identifica la ronda síncrona.

### 6.2. Clientes, datos y participantes

Sea $\mathcal C=\{1,\ldots,N\}$, con $N\in\mathbb Z_{>0}$, el conjunto de clientes. En el escenario HFL supervisado,

$$
D_i=\{(x_{i,j},y_{i,j})\}_{j=1}^{n_i},\qquad
n_i=|D_i|\in\mathbb Z_{>0},\qquad
n=\sum_{i=1}^{N}n_i.
$$

Aquí $j$ identifica una observación, $x_{i,j}$ sus características y $y_{i,j}$ su etiqueta; $w\in\mathbb R^d$, con $d>0$, es el vector de parámetros comunes. Se contabiliza una vez cada observación de la colección distribuida bajo este objetivo. Si las colecciones contienen duplicados compartidos, hay que definir su tratamiento, no asumir que la suma representa ejemplos únicos.

Sea $S_t\subseteq\mathcal C$ el conjunto de clientes participantes en la ronda $t$. Para las agregaciones y máximos siguientes se exige $S_t\ne\varnothing$. Se supone que sus resultados son aceptados; si seleccionados y aceptados difieren, deben representarse mediante conjuntos distintos y definirse qué sucede si no llega ninguna contribución.

### 6.3. Pérdidas local y global, objetivo y accuracy

La pérdida individual $\ell(w;x,y)$ mide el error de una predicción bajo la definición elegida. La pérdida empírica media local es

$$
F_i(w)=\frac{1}{n_i}\sum_{j=1}^{n_i}\ell(w;x_{i,j},y_{i,j}).
$$

Con ponderación uniforme por muestra en la colección distribuida,

$$
p_i=\frac{n_i}{n},\qquad
F(w)=\sum_{i=1}^{N}p_iF_i(w)
=\frac{1}{n}\sum_{i=1}^{N}\sum_{j=1}^{n_i}\ell(w;x_{i,j},y_{i,j}).
$$

Los $p_i$ son positivos y suman uno. El problema es $\min_{w\in\mathbb R^d}F(w)$. Si existe minimizador, se escribe

$$
w^\star\in\operatorname*{arg\,min}_{w\in\mathbb R^d}F(w).
$$

Se usa pertenencia porque $\operatorname{arg\,min}$ puede contener más de un punto; si el minimizador es único, la expresión informal $w^\star=\arg\min_wF(w)$ identifica ese único valor. No se presupone que cualquier procedimiento encuentre un mínimo global, especialmente para pérdidas no convexas.

Para clasificación, con un conjunto de evaluación común $E=\{(x_r,y_r)\}_{r=1}^{m}$, $m>0$, y una regla de predicción de etiquetas $\hat y_w$,

$$
A(w;E)=\frac{1}{m}\sum_{r=1}^{m}
\mathbf 1\{\hat y_w(x_r)=y_r\}.
$$

El indicador vale uno para una predicción correcta y cero para una incorrecta. $A\in[0,1]$; multiplicar por 100 da el porcentaje de accuracy. No se usan inadvertidamente las etiquetas de evaluación para ajustar parámetros.

| Concepto | Pregunta que responde |
|---|---|
| Función objetivo $F$ | ¿Qué pérdida se pretende minimizar? |
| Algoritmo de optimización | ¿Qué procedimiento actualiza los parámetros para intentar minimizarla? |
| Regla de agregación | ¿Cómo se combinan las contribuciones locales dentro de ese procedimiento? |
| Accuracy $A$ | ¿Qué proporción de ejemplos de evaluación se clasifica correctamente? |

Minimizar una pérdida puede favorecer el rendimiento, pero pérdida y accuracy no son equivalentes ni tienen correspondencia estrictamente monótona. Una pérdida puede variar por cambios de confianza sin cambiar las etiquetas predichas; asimismo, importan los datos de evaluación y la generalización.

**Trazabilidad:** los objetivos y su ponderación se recuperan de Yang, §§4.3.1–4.3.2, mediante las notas de semana 2. La definición operativa de accuracy y la comparación anterior son explicaciones de estos apuntes, no la ecuación (1.1).

### 6.4. Entrenamiento local mediante SGD

En la ronda $t$, todos los clientes del conjunto considerado reciben $w^t$ y comienzan en

$$
w_{i,0}^t=w^t.
$$

Con SGD sin momentum, tasa común constante $\eta>0$ y un minibatch no vacío $\mathcal B_{i,k}^t$ de índices locales,

$$
g_{i,k}^t=
\frac{1}{|\mathcal B_{i,k}^t|}
\sum_{j\in\mathcal B_{i,k}^t}
\nabla_w\ell(w_{i,k}^t;x_{i,j},y_{i,j}),
\qquad
w_{i,k+1}^t=w_{i,k}^t-\eta g_{i,k}^t.
$$

El índice $k=0,\ldots,\tau_i^t-1$ cuenta pasos, no rondas. $\tau_i^t\in\mathbb Z_{\geq0}$ es el número de pasos locales. El gradiente se evalúa en el modelo local vigente y el denominador utiliza el tamaño real del minibatch, que puede ser menor en el último lote. Su carácter estocástico procede del muestreo; no se identifica siempre con el gradiente de toda la colección.

El modelo final y el desplazamiento son

$$
w_i^t=w_{i,\tau_i^t}^t,\qquad
\Delta_i^t=w_i^t-w^t
=-\eta\sum_{k=0}^{\tau_i^t-1}g_{i,k}^t.
$$

La última igualdad se obtiene sumando las diferencias entre pasos consecutivos. Con cero pasos la suma es vacía y $\Delta_i^t=0$. No se exige que el cliente alcance el mínimo de $F_i$ en cada ronda ni que cada paso estocástico reduzca la pérdida.

Una época es un recorrido local configurado, no una actualización ni una ronda. Si cada lote produce un paso y se conserva el último lote incompleto, $E_i$ épocas completas con batch nominal $B_i>0$ producen $\tau_i=E_i\lceil n_i/B_i\rceil$. Con descarte del último lote se usa el suelo; pasos y ejemplos procesados deben registrarse por separado.

### 6.5. FedAvg: modelos y diferencias

Con participación completa, $p_i=n_i/n$. Para participación de $S_t$, en la variante que pondera por muestras aceptadas,

$$
q_i^t=\frac{n_i}{\sum_{h\in S_t}n_h},\qquad
w^{t+1}=\sum_{i\in S_t}q_i^tw_i^t.
$$

Los pesos normalizados suman uno; con participación completa $q_i^t=p_i$. Normalizar por el subconjunto no cambia por sí mismo la definición del objetivo global y tampoco garantiza insesgadez de la actualización respecto a ese objetivo. La política de selección puede alterar la representatividad.

Sustituyendo $w_i^t=w^t+\Delta_i^t$ y manteniendo los mismos pesos,

$$
\begin{aligned}
w^{t+1}
&=\sum_{i\in S_t}q_i^t(w^t+\Delta_i^t)\\
&=\left(\sum_{i\in S_t}q_i^t\right)w^t
  +\sum_{i\in S_t}q_i^t\Delta_i^t\\
&=w^t+\sum_{i\in S_t}q_i^t\Delta_i^t.
\end{aligned}
$$

Esta equivalencia requiere el mismo modelo de referencia para las diferencias, los mismos pesos y que estos sumen uno. No se multiplica el modelo global inicial componente a componente por los modelos locales. Tampoco se utiliza una diferencia de signo contrario sin cambiar la fórmula.

Con participación completa se distinguen $p_i$ (peso explícito), $\Delta_i^t$ (desplazamiento) y $p_i\Delta_i^t$ (contribución ponderada). Para el subconjunto se examina $q_i^t\Delta_i^t$. Hablar de **influencia efectiva** exige atender a estos vectores, sus magnitudes, direcciones y cancelaciones; no se presenta una medida causal universal de importancia.

### 6.6. Envolvente convexa como comprobación

Si los modelos son vectores compatibles y $q_i^t\geq0$, con suma uno, entonces

$$
w^{t+1}\in
\operatorname{conv}\{w_i^t:i\in S_t\}.
$$

La envolvente convexa es el conjunto de todas las combinaciones con pesos no negativos y suma uno; la pertenencia se deduce directamente de la fórmula de agregación. En dimensión uno, el resultado queda entre el mínimo y el máximo local. En varias dimensiones, cada coordenada queda dentro de su rango local:

$$
\min_{i\in S_t}(w_i^t)_r
\leq(w^{t+1})_r
\leq\max_{i\in S_t}(w_i^t)_r,\qquad r=1,\ldots,d.
$$

Salir de algún rango demuestra un error bajo esos supuestos. Estar dentro de todos los rangos es solo una comprobación necesaria: no prueba por sí sola que un punto esté dentro del segmento o polígono correcto. La expresión con los pesos originales verifica la combinación concreta. Pertenecer a la envolvente tampoco garantiza una pérdida baja para un modelo no lineal.

La propiedad geométrica es una elaboración matemática de estos apuntes; no una nueva garantía de convergencia de FedAvg.

### 6.7. Modelo temporal idealizado

Se omite el superíndice $t$ al considerar una ronda. Sea $s_i>0$ la velocidad constante de un cliente, en pasos/s; $\tau_i\geq0$, entero, su trabajo; y $T_i=\tau_i/s_i$ el tiempo local en segundos. Si los clientes empiezan simultáneamente, ejecutan en paralelo, se espera al conjunto no vacío $S_t$ y no hay comunicación, agregación ni otros overheads,

$$
T_{\mathrm{ronda}}^t=\max_{i\in S_t}T_i
=\max_{i\in S_t}\frac{\tau_i}{s_i}.
$$

El conjunto del máximo es el de resultados que exige la política, no necesariamente todos los clientes existentes. La suma $\sum_iT_i$ representa tiempo-cliente o una ejecución secuencial bajo otros supuestos, no la duración paralela.

- **Trabajo uniforme:** $\tau_i=\tau$; distintas velocidades producen tiempos distintos y posibles esperas.
- **Presupuesto temporal local uniforme:** con $D>0$ segundos y pasos indivisibles, $\tau_i=\lfloor s_iD\rfloor$. Los clientes rápidos pueden ejecutar más pasos. Deben tratarse el tiempo residual y los casos sin ningún paso.

El modelo no está calibrado ni implementado como experimento. Los pasos no equivalen universalmente a FLOPs, energía o ejemplos nuevos. Se distingue tiempo virtual calculado, tiempo de pared observado y tiempo de CPU. Para una calidad común, el tiempo hasta su primer alcance observado es la suma de las duraciones de las rondas necesarias, no solo el tiempo de una ronda.

## 7. Trabajo local desigual e influencia efectiva

### 7.1. Más operaciones no equivalen a más importancia de los datos

Ejecutar más pasos efectivamente realizados implica más actualizaciones del optimizador, pero no necesariamente más observaciones distintas: se puede repetir la misma colección varias veces. El número de operaciones y la información disponible son magnitudes diferentes. Bajo el objetivo por muestras, $p_i$ depende de $n_i$, no del procesador ni del número de veces que se repiten sus datos.

La suma $\Delta_i^t=-\eta\sum_kg_{i,k}^t$ explica por qué más pasos tampoco garantizan mayor desplazamiento: los gradientes cambian y pueden cancelarse. **Contraejemplo hipotético:** para $F_i(w)=\tfrac12w^2$, $w_0=1$ y tasa $\eta=2$, un paso da $w_1=-1$, con desplazamiento $-2$; el segundo da $w_2=1$, con desplazamiento acumulado cero. Se usa una tasa en el límite de estabilidad para mostrar que no existe una garantía sin condiciones adicionales, no como recomendación de entrenamiento.

Más pasos no aseguran un mejor modelo local, por ruido, elección de tasa o comportamiento de la pérdida. Incluso cuando reducen la pérdida local, esa mejora no determina la pérdida global: el cliente minimiza $F_i$, mientras que el objetivo conjunto combina todos los $F_i$.

La idea central expresada por el estudiante se conserva como razonamiento de la sesión, no como cita bibliográfica:

> Que un cliente tenga mayor capacidad para aprender de sus datos no significa que sus datos deban tener mayor importancia en el aprendizaje global.

### 7.2. Ejemplo A: hospitales con distribuciones non-IID

**Escenario enteramente hipotético, sin datos ni experimentos clínicos reales.**

| Hospital | Pacientes | Jóvenes | Mayores | Pasos locales | Peso FedAvg por muestras |
|---|---:|---:|---:|---:|---:|
| A | 1000 | 900 (90 %) | 100 (10 %) | 100 | $1/2$ |
| B | 1000 | 100 (10 %) | 900 (90 %) | 10 | $1/2$ |

Los pesos son $1000/(1000+1000)=0{,}5$. Hay distinta composición estadística y distinto trabajo local, pero no diferente volumen. La mayor adaptación del modelo A a sus pacientes no justifica automáticamente aumentar su peso: puede favorecer patrones de su colección y desplazar la solución respecto al objetivo conjunto.

El porcentaje de jóvenes o mayores no determina por sí solo qué modelo es mejor ni la dificultad de la tarea. Para hablar de representatividad se necesita definir la población y el objetivo de evaluación. En el objetivo por muestras planteado, ambos hospitales aportan la mitad de los registros; la velocidad del entrenamiento no cambia ese hecho.

### 7.3. Ejemplo B: doble amplificación

Se fijan un modelo escalar inicial $w^t=10$ y desplazamientos hipotéticos $\Delta_A=4$ y $\Delta_B=-2$. Los modelos finales son 14 y 8. Con pesos iguales,

$$
w^{t+1}=10+0{,}5\cdot4+0{,}5\cdot(-2)
=10+2-1=11.
$$

La contribución de A es $+2$ y la de B es $-1$: igual peso no significa igual magnitud ni dirección. Si, manteniendo fijas las actualizaciones, se cambia a pesos 90/10,

$$
w^{t+1}=10+0{,}9\cdot4+0{,}1\cdot(-2)
=10+3{,}6-0{,}2=13{,}4.
$$

La actualización de A ya es mayor en magnitud; aumentar además su peso refuerza ese efecto y reduce la compensación de B. El ejemplo ilustra una **posible doble amplificación**, sin afirmar que el desplazamiento mayor se haya medido ni que proceda necesariamente de más pasos.

Ambos resultados están en el intervalo $[8,14]$, como exige la combinación convexa. Sin conocer la función objetivo no se puede concluir si 11 o 13,4 es mejor. Aumentar un peso no es siempre perjudicial; el número de pasos por sí solo no proporciona la justificación científica para hacerlo.

### 7.4. Ejemplo C: óptimos locales y globales diferentes

Considérense las funciones cuadráticas hipotéticas

$$
F_A(w)=\tfrac12(w-8)^2,\qquad
F_B(w)=\tfrac12(w-2)^2,\qquad
F(w)=\tfrac12F_A(w)+\tfrac12F_B(w).
$$

Los gradientes locales son $F'_A(w)=w-8$ y $F'_B(w)=w-2$, con segundas derivadas iguales a uno. Por tanto, sus mínimos únicos son 8 y 2, respectivamente. El objetivo global se simplifica a

$$
\begin{aligned}
F(w)&=\tfrac14(w-8)^2+\tfrac14(w-2)^2\\
&=\tfrac12w^2-5w+17\\
&=\tfrac12(w-5)^2+4{,}5.
\end{aligned}
$$

Como $F'(w)=w-5$ y $F''(w)=1>0$, el mínimo global único es $w^\star=5$ y $F(5)=4{,}5$. La pérdida mínima no es cero porque las dos funciones locales no se anulan en el mismo punto.

Si los modelos locales ya han alcanzado exactamente sus óptimos, manteniéndolos fijos:

| Agregación hipotética | Modelo agregado | Pérdida global con pesos originales 50/50 |
|---|---:|---:|
| Pesos iguales | $0{,}5\cdot8+0{,}5\cdot2=5$ | $4{,}5$ |
| Pesos 90/10 | $0{,}9\cdot8+0{,}1\cdot2=7{,}4$ | $7{,}38$ |

El segundo valor se comprueba por dos vías:

$$
F(7{,}4)=\tfrac12(7{,}4-5)^2+4{,}5
=\tfrac12\cdot5{,}76+4{,}5=7{,}38,
$$

$$
F_A(7{,}4)=0{,}18,\qquad F_B(7{,}4)=14{,}58,\qquad
\tfrac12\cdot0{,}18+\tfrac12\cdot14{,}58=7{,}38.
$$

Favorecer A acerca la solución a su mínimo, pero eleva la pérdida global original en $7{,}38-4{,}5=2{,}88$. La comparación mantiene el objetivo 50/50: cambiar también la función evaluada impediría interpretar ese aumento de la misma manera.

El ejemplo **aísla el cambio de pesos con los modelos locales fijos**. No reproduce toda la dinámica de pasos desiguales ni prueba que promediar óptimos siempre dé el óptimo global; aquí intervienen el carácter cuadrático y las curvaturas iguales.

### 7.5. IID, dinámica e inconsistencia del objetivo

Tampoco bajo IID existe una garantía automática para favorecer al cliente rápido. Las colecciones finitas pueden producir pérdidas empíricas y gradientes distintos; el muestreo estocástico, la tasa de aprendizaje y las trayectorias también intervienen. Si todos tuvieran exactamente la misma función determinista, reponderar esas funciones no cambiaría su mínimo, pero eso no demuestra que cualquier dinámica de entrenamiento o tasa converja mejor.

Como repaso de semana 2, bajo una aproximación que mantiene cada gradiente cerca del inicial,

$$
\Delta_i^t\approx-\eta\tau_i^t\nabla F_i(w^t).
$$

Con participación completa, $\bar\tau^t=\sum_ip_i\tau_i^t>0$ y $\alpha_i^t=p_i\tau_i^t/\bar\tau^t$, la dirección aproximada combina gradientes con coeficientes $\alpha_i^t$, aunque los pesos explícitos de FedAvg sigan siendo $p_i$. Para coeficientes fijos e independientes de $w$, se relaciona con un objetivo reponderado $\widetilde F=\sum_i\alpha_iF_i$. No es una identidad general: los gradientes reales cambian durante las trayectorias y los presupuestos pueden variar.

La deriva local describe discrepancias entre trayectorias o actualizaciones respecto a una referencia global bajo condiciones definidas; no es sinónimo de velocidad baja. La inconsistencia del objetivo se refiere a favorecer una solución distinta de la del objetivo deseado. Pueden coexistir, pero no son equivalentes.

FedNova se mantiene únicamente como candidato de estudio relacionado con la normalización del trabajo local y la inconsistencia del objetivo, conforme a su introducción bibliográfica previa. Su lectura detallada, supuestos, algoritmo y garantías siguen pendientes. No se presenta como solución definitiva ni se atribuyen mejoras experimentales al TFG.

## 8. Autoevaluación completa: 16 preguntas y respuestas de referencia

Se conservan los enunciados y datos facilitados para esta jornada. Las respuestas siguientes explican el razonamiento correcto y son autosuficientes: no se sustituyen por remisiones a otros apartados. Las preguntas 1–10 corresponden a la evaluación inicial comunicada; las 11–16 son material de refuerzo resuelto, **no respuestas atribuidas al estudiante**. Todos los ejercicios numéricos son hipotéticos.

### Pregunta 1. Definición formal

**Enunciado:** ¿Cuáles son las cuatro propiedades fundamentales que utiliza Yang para caracterizar el aprendizaje federado?

**Respuesta correcta y justificación:**

1. Múltiples participantes colaboran para construir un modelo de aprendizaje automático.
2. Los datos originales permanecen en sus respectivos propietarios.
3. Los participantes intercambian información de los modelos y pueden utilizar mecanismos de protección.
4. Se pretende alcanzar un rendimiento comparable al del entrenamiento centralizado.

Estas cuatro propiedades son una **síntesis didáctica** de la caracterización de Yang, no cuatro axiomas enumerados literalmente por sus autores. La colaboración implica entrenamiento coordinado; no basta con ejecutar inferencia en varios dispositivos. La localización de los registros no garantiza por sí sola privacidad, y la comparabilidad de rendimiento es un objetivo, no una garantía universal.

### Pregunta 2. $\delta$-performance loss

**Enunciado:** Un modelo centralizado obtiene un 96 % de accuracy y uno federado un 92,5 %. Si $\delta$ es igual a 3 puntos porcentuales, ¿se cumple la condición de Yang? ¿Y si $\delta$ es igual a 4?

**Respuesta correcta y operaciones:**

$$
|V_{\mathrm{SUM}}-V_{\mathrm{FED}}|
=|96-92{,}5|=3{,}5\text{ puntos porcentuales}.
$$

- Con $\delta=3$ puntos, no se cumple: $3{,}5<3$ es falso.
- Con $\delta=4$ puntos, sí se cumple: $3{,}5<4$ es verdadero.

La desigualdad es estricta, de modo que tampoco se cumpliría con $\delta=3{,}5$. Si las accuracies se expresan como fracciones, la diferencia es $0{,}035$ y las tolerancias deben ser $0{,}03$ y $0{,}04$. No se trata de una pérdida relativa del 3,5 % ni de una garantía de convergencia.

### Pregunta 3. Categorías de FL

**Enunciado:** Explica las diferencias entre HFL, VFL y FTL.

**Respuesta correcta y justificación:** HFL organiza la colaboración entre participantes con características compatibles y muestras diferentes: se reparte principalmente por filas. VFL combina características complementarias de individuos con solapamiento significativo: se reparte principalmente por columnas y las etiquetas pueden estar únicamente en una parte. FTL utiliza transferencia cuando las diferencias entre dominios, muestras y características dificultan aplicar directamente esas formas de colaboración.

En FTL, una modalidad **instance-based** aprovecha información de ejemplos de otro dominio mediante selección o reponderación, respetando las restricciones federadas. Una modalidad **feature-based** busca representaciones o correspondencias que relacionen espacios de características. Una modalidad **model-based** transfiere conocimiento de parámetros, componentes o modelos para orientar el aprendizaje de otro dominio. Estas descripciones no garantizan transferencia positiva ni constituyen por sí mismas protocolos de privacidad.

Las relaciones entre espacios admiten solapamientos parciales; no basta con comparar literalmente nombres de columnas. HFL no equivale a IID y VFL no exige que todos posean las etiquetas.

### Pregunta 4. Clasificación de escenarios

**Enunciado:** Clasifica los siguientes casos:

A. Diez hospitales disponen del mismo tipo de imágenes médicas, pero de pacientes distintos.

B. Un banco y una aseguradora poseen información diferente sobre los mismos clientes.

C. Dos organizaciones disponen de pocos individuos en común y características muy diferentes, y necesitan utilizar transferencia de conocimiento.

**Respuesta correcta y justificación:**

- **A: HFL**, porque el tipo de características es compatible y las muestras pertenecen a pacientes distintos. Las frecuencias de diagnósticos pueden diferir sin dejar de ser HFL.
- **B: VFL**, porque se comparten entidades y se aportan características complementarias. Hay que resolver la correspondencia de entidades y el protocolo apropiado; no se deduce una media simple de modelos.
- **C: FTL**, porque la colaboración planteada requiere transferencia entre espacios y dominios con escaso solapamiento. La clasificación no demuestra que esa transferencia vaya a mejorar los resultados.

Los casos son descripciones hipotéticas y no selecciones de datos para el TFG.

### Pregunta 5. Alcance del TFG

**Enunciado:** ¿Por qué nuestro TFG se encuadra dentro del aprendizaje federado horizontal? ¿Es necesario que los datos sean IID para que el escenario sea HFL?

**Respuesta correcta y justificación:** El escenario considerado es HFL porque los clientes poseen muestras diferentes, con espacios de características y etiquetas compatibles, y colaboran en un modelo común. Esa organización por muestras permite estudiar agregación de modelos parametrizados de estructura compatible.

No es necesario que los datos sean IID: HFL caracteriza la partición de datos, mientras IID/non-IID describe las distribuciones estadísticas. Igual tamaño local tampoco implica IID.

El problema principal del TFG es la heterogeneidad computacional y el trabajo local desigual en coordinación síncrona. Los escenarios non-IID podrán plantearse para evaluar robustez e interacciones; no se convierte su resolución general en el objetivo principal. Esta descripción mantiene el alcance provisional, no acredita aprobación definitiva del tutor.

### Pregunta 6. Arquitectura y sincronía

**Enunciado:** ¿Todo sistema de aprendizaje federado con arquitectura cliente-servidor es necesariamente síncrono? Justifica tu respuesta.

**Respuesta correcta y justificación:** No. La arquitectura cliente-servidor define la organización de roles y comunicaciones; la sincronía define cuándo se incorporan o agregan actualizaciones.

En FL síncrono existe una barrera para las actualizaciones requeridas por la política de participación. No obliga a esperar a todos los clientes existentes. En FL asíncrono el servidor puede incorporar resultados a medida que llegan, sin esa barrera común. El cliente puede haber entrenado sobre una versión antigua respecto al servidor, lo que introduce *staleness*.

El TFG se centra deliberadamente en cliente-servidor síncrono. Es una elección de escenario, no una obligación inherente a FL.

### Pregunta 7. Optimización

**Enunciado:** ¿Cuál es la diferencia entre la función objetivo global y la regla de agregación de FedAvg? ¿Son exactamente lo mismo?

**Respuesta correcta, ecuaciones y justificación:** La función objetivo global define la pérdida que se pretende minimizar sobre los datos distribuidos. Con $N$ clientes, $n_i>0$ muestras locales y $n=\sum_i n_i$,

$$
F(w)=\sum_{i=1}^{N}\frac{n_i}{n}F_i(w),\qquad
F_i(w)=\frac{1}{n_i}\sum_{j=1}^{n_i}\ell(w;x_{i,j},y_{i,j}),
\qquad \min_w F(w).
$$

FedAvg aporta una regla para combinar modelos locales finales compatibles y constituye parte del procedimiento de optimización. Para el conjunto participante no vacío $S_t$,

$$
w^{t+1}=\sum_{i\in S_t}
\frac{n_i}{\sum_{h\in S_t}n_h}w_i^t.
$$

No son lo mismo: $F$ define **qué** se busca minimizar y la agregación define **cómo** se combinan contribuciones para intentar hacerlo. La accuracy mide predicciones correctas; sobre una evaluación $E$ de $m>0$ ejemplos se expresa como

$$
A(w;E)=\frac{1}{m}\sum_{r=1}^{m}\mathbf1\{\hat y_w(x_r)=y_r\},
$$

donde $\hat y_w$ produce la etiqueta predicha y el indicador vale uno para los aciertos. No es la función diferenciable habitual que SGD minimiza. Ni una buena pérdida local ni la existencia de una media prueban que se haya minimizado correctamente $F$.

### Pregunta 8. Ejercicio práctico de FedAvg

**Enunciado:** Modelo global inicial $w=(2;4)$. Clientes:

| Cliente | Muestras | Pasos locales | Modelo local final |
|---|---:|---:|---|
| A | 200 | 100 | $(3;5)$ |
| B | 300 | 50 | $(2{,}5;3)$ |
| C | 500 | 10 | $(2{,}2;4{,}4)$ |

Calcula:

a) Número total de muestras.\
b) Pesos explícitos.\
c) Actualizaciones locales.\
d) Nuevo modelo global mediante agregación directa.\
e) Nuevo modelo global mediante agregación de actualizaciones.

**Respuesta correcta y operaciones:**

**a) Total:** $n=200+300+500=1000$ muestras.

**b) Pesos:** $p_A=200/1000=0{,}2$, $p_B=300/1000=0{,}3$ y $p_C=500/1000=0{,}5$. Suman uno. Los 100, 50 y 10 pasos no intervienen en el cálculo de estos pesos.

**c) Diferencias final menos inicial:**

$$
\Delta_A=(3;5)-(2;4)=(1;1),
$$

$$
\Delta_B=(2{,}5;3)-(2;4)=(0{,}5;-1),
$$

$$
\Delta_C=(2{,}2;4{,}4)-(2;4)=(0{,}2;0{,}4).
$$

**d) Agregación directa, componente a componente mediante sumas:**

$$
\begin{aligned}
w_{\mathrm{nuevo}}
&=0{,}2(3;5)+0{,}3(2{,}5;3)+0{,}5(2{,}2;4{,}4)\\
&=(0{,}6;1)+(0{,}75;0{,}9)+(1{,}1;2{,}2)\\
&=(2{,}45;4{,}1).
\end{aligned}
$$

**e) Agregación de diferencias:**

$$
\begin{aligned}
w_{\mathrm{nuevo}}
&=(2;4)+0{,}2(1;1)+0{,}3(0{,}5;-1)+0{,}5(0{,}2;0{,}4)\\
&=(2;4)+(0{,}2;0{,}2)+(0{,}15;-0{,}3)+(0{,}1;0{,}2)\\
&=(2;4)+(0{,}45;0{,}1)\\
&=(2{,}45;4{,}1).
\end{aligned}
$$

Los dos procedimientos coinciden y usan los mismos pesos y modelo de referencia. El resultado tiene primera coordenada entre 2,2 y 3 y segunda entre 3 y 5. La combinación explícita con pesos no negativos certifica que pertenece a la envolvente convexa.

Multiplicar componente a componente el modelo inicial por los modelos locales **no forma parte de FedAvg**. Por ejemplo, multiplicar $(2;4)$ por la media ya calculada produciría $(4{,}9;16{,}4)$, que incluso sale de los rangos locales. La forma con diferencias incorpora el modelo inicial mediante una suma, no mediante ese producto.

### Pregunta 9. Heterogeneidad computacional

**Enunciado:** Tenemos tres clientes con velocidades de 20, 10 y 5 pasos por segundo.

A. ¿Cuánto dura una ronda síncrona si todos realizan 200 pasos?

B. ¿Cuántos pasos realiza cada cliente si todos disponen de 10 segundos de entrenamiento?

C. ¿Qué problema de agregación puede aparecer en el segundo escenario?

**Respuesta correcta y operaciones:** Se supone inicio simultáneo, ejecución paralela, espera de todos los resultados y ausencia de comunicación, agregación y otros costes. Son valores hipotéticos, no mediciones.

**A) Trabajo fijo:**

$$
T_A=200/20=10\ \mathrm{s},\qquad
T_B=200/10=20\ \mathrm{s},\qquad
T_C=200/5=40\ \mathrm{s}.
$$

La duración idealizada es $\max(10,20,40)=40$ s. La suma de 70 s es tiempo-cliente acumulado, no duración de la fase paralela.

**B) Tiempo local fijo:**

$$
\tau_A=\lfloor20\cdot10\rfloor=200,\qquad
\tau_B=\lfloor10\cdot10\rfloor=100,\qquad
\tau_C=\lfloor5\cdot10\rfloor=50.
$$

Los tres consumen 10 s bajo estas idealizaciones. Se realizan 350 pasos en total y el cliente A efectúa $200/350=4/7\approx57{,}14\,\%$ del trabajo contado en pasos.

**C) Interpretación:** El trabajo desigual puede producir desplazamientos de diferentes magnitudes y direcciones y cambiar la influencia efectiva, aunque se mantengan los pesos explícitos por muestras. Realizar más de la mitad de los pasos **no implica** aportar más de la mitad de una actualización global: se suman vectores que pueden tener distintas direcciones o cancelarse. Ni siquiera existe una fracción escalar universal de influencia deducible únicamente del número de pasos.

### Pregunta 10. Razonamiento científico

**Enunciado:** Si dos clientes tienen la misma cantidad de muestras, pero uno realiza 100 pasos locales y otro 10, ¿deberíamos modificar automáticamente sus pesos de agregación para favorecer al que realiza más pasos? Justifica tu respuesta.

**Respuesta correcta y justificación:** No hay una justificación automática. Con igual cantidad de muestras y participación de ambos, sus pesos por muestras son $1/2$ y $1/2$. Los pasos pueden modificar $\Delta_A$ y $\Delta_B$, pero no el volumen de observaciones que define esos pesos.

Un mayor número de pasos no garantiza una actualización mejor para el objetivo global. Puede mejorar la adaptación local, pero bajo non-IID el objetivo local puede diferir del global. Incluso con IID intervienen los datos finitos, el optimizador, los gradientes y la tasa; no se deduce una ventaja universal.

Si la actualización del cliente rápido ya tiene mayor magnitud, incrementar además su peso puede amplificar su influencia y reducir el contrapeso de otros datos. La capacidad para realizar trabajo local no determina la relevancia estadística de la colección. Cualquier modificación de los pesos exige justificación teórica y evaluación experimental. No se afirma que favorecer al rápido sea siempre perjudicial; se afirma que **más pasos no bastan como argumento**.

### Pregunta 11. Arquitectura y coordinación

**Enunciado:** Tenemos un servidor y cinco clientes. Cada vez que un cliente termina de entrenar, el servidor incorpora su actualización sin esperar a los demás. ¿Qué arquitectura y qué protocolo de coordinación estamos utilizando?

**Respuesta correcta y justificación:** Arquitectura **cliente-servidor con coordinación asíncrona**. Existe un servidor que recibe e incorpora resultados, pero no una barrera común que espere al conjunto de contribuciones antes de actualizar.

El número de cinco clientes no determina la sincronía. Una contribución puede llegar basada en una versión antigua del modelo si el servidor ya incorporó otras; esa antigüedad es *staleness*. El enunciado no especifica la regla de actualización asíncrona, por lo que no se inventa una fórmula para ella.

### Pregunta 12. Optimización

**Enunciado:** Explica la diferencia entre la función objetivo global, FedAvg y la accuracy. Indica qué papel desempeña cada uno durante el aprendizaje.

**Respuesta correcta, ecuaciones y justificación:**

- **Función objetivo global:** define la pérdida a minimizar. Con $n=\sum_i n_i$,

$$
F(w)=\sum_{i=1}^{N}\frac{n_i}{n}F_i(w),\qquad
F_i(w)=\frac{1}{n_i}\sum_{j=1}^{n_i}\ell(w;x_{i,j},y_{i,j}).
$$

- **FedAvg:** combina modelos finales o diferencias respecto a un modelo común. Si $q_i^t=n_i/\sum_{h\in S_t}n_h$,

$$
w^{t+1}=\sum_{i\in S_t}q_i^tw_i^t
=w^t+\sum_{i\in S_t}q_i^t\Delta_i^t.
$$

- **Accuracy:** evalúa la proporción de predicciones correctas sobre un conjunto $E$ de $m>0$ ejemplos,

$$
A(w;E)=\frac{1}{m}\sum_{r=1}^{m}\mathbf1\{\hat y_w(x_r)=y_r\}.
$$

La primera expresión establece qué se busca; la segunda pertenece al procedimiento; la tercera evalúa el rendimiento predictivo. Minimizar la pérdida puede favorecer mayor accuracy, pero no existe correspondencia estrictamente monótona. Cambiar la confianza de las predicciones puede modificar una pérdida sin cambiar la clase predicha ni la accuracy. Tampoco una pérdida de entrenamiento baja garantiza generalización.

### Pregunta 13. Ejercicio práctico de refuerzo

**Enunciado:** Modelo global inicial $w=(1;2)$.

| Cliente | Muestras | Pasos locales | Modelo local final |
|---|---:|---:|---|
| A | 100 | 100 | $(3;4)$ |
| B | 300 | 50 | $(2;1)$ |
| C | 100 | 10 | $(0;3)$ |

Calcula:

a) Número total de muestras.\
b) Pesos explícitos.\
c) Las tres actualizaciones locales.\
d) Modelo global mediante agregación directa.\
e) Modelo global mediante agregación de actualizaciones.

**Respuesta correcta y operaciones:**

**a) Total:** $n=100+300+100=500$ muestras.

**b) Pesos:** $p_A=100/500=0{,}2$, $p_B=300/500=0{,}6$ y $p_C=100/500=0{,}2$. Su suma es uno y no depende de los pasos locales.

**c) Actualizaciones locales:**

$$
\Delta_A=(3;4)-(1;2)=(2;2),\qquad
\Delta_B=(2;1)-(1;2)=(1;-1),\qquad
\Delta_C=(0;3)-(1;2)=(-1;1).
$$

**d) Agregación directa:**

$$
\begin{aligned}
w_{\mathrm{nuevo}}
&=0{,}2(3;4)+0{,}6(2;1)+0{,}2(0;3)\\
&=(0{,}6;0{,}8)+(1{,}2;0{,}6)+(0;0{,}6)\\
&=(1{,}8;2).
\end{aligned}
$$

**e) Agregación de actualizaciones:**

$$
\begin{aligned}
w_{\mathrm{nuevo}}
&=(1;2)+0{,}2(2;2)+0{,}6(1;-1)+0{,}2(-1;1)\\
&=(1;2)+(0{,}4;0{,}4)+(0{,}6;-0{,}6)+(-0{,}2;0{,}2)\\
&=(1;2)+(0{,}8;0)\\
&=(1{,}8;2).
\end{aligned}
$$

Ambos procedimientos coinciden. El resultado tiene primera coordenada entre 0 y 3 y segunda entre 1 y 4; además, los pesos positivos de la combinación dada certifican la pertenencia a la envolvente convexa. Los modelos locales suministrados son datos del ejercicio, no salidas de entrenamientos ejecutados.

### Pregunta 14. Influencia efectiva

**Enunciado:** Dos clientes tienen 1.000 muestras cada uno. Sus actualizaciones locales son $\Delta_A=4$ y $\Delta_B=-2$. El modelo global inicial es 10.

¿Cuáles son sus pesos explícitos? ¿Cuánto aporta cada cliente a la actualización global? ¿Cuál es el nuevo modelo global?

**Respuesta correcta y operaciones:** El total es $n=1000+1000=2000$ y los pesos son $p_A=p_B=1000/2000=0{,}5$. Las contribuciones ponderadas son

$$
p_A\Delta_A=0{,}5\cdot4=+2,\qquad
p_B\Delta_B=0{,}5\cdot(-2)=-1.
$$

La actualización global es $\Delta=2-1=1$ y el modelo nuevo es $10+1=11$. Los modelos locales finales serían 14 y 8, y su media coincide: $0{,}5\cdot14+0{,}5\cdot8=11$.

Los pesos explícitos son iguales, pero las contribuciones tienen magnitudes y direcciones diferentes. Su efecto neto no se obtiene contando pasos ni confundiendo $\Delta_A=4$ con una predicción de calidad.

### Pregunta 15. Razonamiento científico

**Enunciado:** Un cliente realiza 100 pasos locales y otro realiza 10. Ambos tienen la misma cantidad de datos.

¿Por qué no podemos afirmar que el modelo del primer cliente sea necesariamente mejor para el objetivo global? ¿Qué problema podría aparecer si, además, incrementamos su peso de agregación?

**Respuesta correcta y justificación:** El primer cliente realiza más actualizaciones, pero puede reutilizar la misma información y seguir una trayectoria que reduzca su pérdida local sin beneficiar al conjunto. En non-IID, sus objetivos locales pueden favorecer soluciones diferentes. En IID tampoco se garantiza que más pasos den una mejor actualización, por variación muestral, gradientes estocásticos, tasa de aprendizaje y rendimientos decrecientes.

La contribución al agregado es $p_i\Delta_i$, no $p_i$ ni $\tau_i$ por separado. Aumentar el peso del cliente con más entrenamiento puede amplificar excesivamente un desplazamiento ya grande, favorecer su colección particular o alterar la dinámica de optimización. Sin conocer los objetivos y el protocolo no se puede afirmar que ese cambio mejore o empeore siempre el aprendizaje.

La conclusión es que capacidad de trabajo y relevancia de los datos son conceptos diferentes. Una modificación de pesos debe formularse y justificarse antes de comprobarla experimentalmente.

### Pregunta 16. Alcance científico

**Enunciado:** ¿Cuál es nuestro problema principal de investigación y qué papel desempeñará la heterogeneidad estadística en nuestros experimentos?

**Respuesta correcta y justificación:** El problema principal consiste en estudiar FL **síncrono bajo heterogeneidad computacional**, especialmente cuando los clientes realizan cantidades distintas de trabajo local y sus contribuciones se agregan en un modelo global. Interesa el compromiso entre eficiencia temporal, convergencia y calidad.

Como orientación inicial, escenarios IID permitirían controlar la heterogeneidad de distribución para estudiar con mayor separación el trabajo desigual. Después se podrían introducir escenarios non-IID para analizar interacciones y robustez. IID no elimina todas las diferencias entre pérdidas empíricas ni todos los factores de confusión.

La heterogeneidad estadística no pasa a ser el objetivo principal. Este razonamiento orienta un diseño todavía pendiente de validación; no aprueba un protocolo, una contribución, un dataset ni un conjunto definitivo de baselines.

## 9. Registro real de la evaluación personal

### 9.1. Evaluación inicial comunicada

Se registran las puntuaciones facilitadas por el usuario para la sesión de estudio del 01/12/2026. No son calificaciones inferidas de las respuestas de referencia redactadas por Codex.

| Pregunta | Puntuación sobre 1 |
|---|---:|
| 1 | 1 |
| 2 | 1 |
| 3 | 1 |
| 4 | 1 |
| 5 | 0,75 |
| 6 | 0 |
| 7 | 0,25 |
| 8 | 0,4 |
| 9 | 0,9 |
| 10 | 0 |
| **Total** | **6,3/10** |

La suma se comprueba como $1+1+1+1+0{,}75+0+0{,}25+0{,}4+0{,}9+0=6{,}3$. Es el resultado de diez preguntas iniciales, no de las dieciséis soluciones disponibles en los apuntes.

### 9.2. Fortalezas y errores iniciales

**Fortalezas comunicadas:** definición de FL, comprensión de $\delta$-performance loss, clasificación HFL/VFL/FTL, cálculo de pesos explícitos de FedAvg y cálculo de tiempos y pasos locales.

**Errores conceptuales iniciales registrados:**

- Identificar cliente-servidor con coordinación necesariamente síncrona.
- Confundir función objetivo global y accuracy.
- Confundir operaciones entre vectores en FedAvg.
- No saber calcular inicialmente las diferencias entre modelo final e inicial.
- Atribuir una calidad global necesariamente mayor a más trabajo local.
- Considerar conveniente favorecer automáticamente a quien realiza más pasos.
- Confundir parcialmente el objetivo principal del TFG con resolver heterogeneidad estadística.

La existencia de fortalezas en el cálculo de pesos no elimina las dificultades para interpretar después las contribuciones vectoriales. Ambos aspectos se mantienen en el registro sin atribuir respuestas personales literales no facilitadas.

### 9.3. Correcciones, comprensión declarada y refuerzo

Según la información aportada por el usuario, esos errores se explicaron durante la sesión de estudio mediante razonamientos intuitivos, desarrollos matemáticos, ejemplos resueltos y visualizaciones interactivas. El estudiante manifestó haber comprendido las correcciones. Este registro no afirma que Codex haya generado esas visualizaciones ni observado una nueva evaluación respondida.

Se realizó una explicación específica y ampliada de la pregunta 10. Tras ella, el estudiante identificó la idea:

> Porque que un cliente tenga mayor capacidad para aprender de sus datos no significa que sus datos deban tener mayor importancia en el aprendizaje global.

Se conserva como formulación comunicada del razonamiento del estudiante, no como cita del libro ni de un artículo. El punto científico es que el peso de los datos exige una justificación distinta de la cantidad de entrenamiento que puede ejecutar el dispositivo.

Las preguntas **11–16 quedan resueltas como material de refuerzo**, pero no se atribuyen sus respuestas al estudiante. **No se registra una calificación numérica de refuerzo**, porque no respondió individualmente a esas seis preguntas. La comprensión declarada es evidencia de seguimiento de la explicación, distinta del dominio verificado mediante una evaluación respondida.

## 10. Glosario técnico

Las definiciones operativas siguientes corresponden al contexto de los apuntes. Cuando un término admite distintas formalizaciones en la literatura, se indica su alcance en lugar de presentarlo como una definición matemática única.

| Término | Definición y alcance |
|---|---|
| Horizontal Federated Learning | Colaboración federada con partición predominante por muestras y características compatibles; admite distribuciones IID o non-IID. |
| Vertical Federated Learning | Colaboración con características complementarias sobre entidades con solapamiento significativo; puede haber etiquetas únicamente en una parte. |
| Federated Transfer Learning | Uso de transferencia para colaborar entre dominios cuyas diferencias y solapamientos limitados dificultan un planteamiento directo como HFL o VFL. |
| Sample space | En la clasificación de datos utilizada aquí, conjunto de muestras o entidades representadas mediante sus identificadores $I_i$; no se confunde con un espacio probabilístico $\Omega$. |
| Feature space | Espacio o representación de las variables de entrada $X_i$; la compatibilidad semántica importa además de la dimensión. |
| Label space | Espacio de las respuestas o clases $Y_i$ de la tarea; no implica que todos los participantes observen etiquetas. |
| $\delta$-performance loss | Condición de tolerancia $\lvert V_{\mathrm{SUM}}-V_{\mathrm{FED}}\rvert<\delta$ bajo una métrica y escala comunes; no es una tasa de convergencia. |
| Arquitectura cliente-servidor | Organización con un coordinador y clientes que poseen datos y realizan trabajo local. |
| Peer-to-peer | Organización de intercambios entre pares sin un único agregador fijo obligatorio. |
| FL síncrono | Coordinación con puntos de agregación sujetos a recibir las contribuciones requeridas por la política del protocolo. |
| FL asíncrono | Coordinación que permite incorporar contribuciones sin una barrera común para todos los resultados de una ronda. |
| Barrera de sincronización | Condición de espera que debe completarse antes de pasar a una fase posterior; su conjunto requerido debe definirse. |
| Staleness | Antigüedad de la versión de modelo utilizada para producir una contribución respecto al estado vigente al incorporarla, medida según el protocolo. |
| Straggler | Participante cuyo resultado llega relativamente tarde para la política considerada; puede deberse a cómputo, trabajo, comunicación o disponibilidad. |
| Función objetivo local | En estos apuntes, pérdida empírica media $F_i$ sobre los datos de entrenamiento del cliente $i$. |
| Función objetivo global | Pérdida conjunta $F$ que define el problema; aquí se pondera por muestras, aunque otros objetivos exigirían otra definición. |
| Gradiente estocástico | Estimación de gradiente obtenida a partir del muestreo local, como el promedio de un minibatch, evaluada en el modelo vigente. |
| Learning rate | Tasa $\eta$ que escala el paso en la actualización del optimizador; su valor afecta a estabilidad y evolución. |
| Paso local | Una actualización del optimizador ejecutada por un cliente; no equivale por definición a una época o una ronda. |
| Modelo local | Estado de parámetros mantenido y entrenado por un participante; se distingue el estado inicial, intermedio y final. |
| Actualización local | En la convención adoptada, diferencia $\Delta_i^t=w_i^t-w^t$ entre modelo final e inicial común. |
| FedAvg | Procedimiento de aprendizaje por entrenamiento local y agregación de modelos; aquí se analiza la variante de agregación ponderada por muestras. |
| Peso explícito de agregación | Coeficiente escalar asignado al modelo o diferencia; $p_i$ con participación completa y $q_i^t$ normalizado para el subconjunto analizado. |
| Contribución ponderada | Vector $q_i^t\Delta_i^t$ que participa en la suma de actualización de una ronda. |
| Influencia efectiva | Expresión interpretativa que aquí examina magnitud, dirección e interacción de contribuciones; no es una medida causal universal de relevancia. |
| Heterogeneidad computacional | Diferencias de capacidad, velocidad, recursos o disponibilidad de cómputo entre clientes. |
| Heterogeneidad estadística | Diferencias entre distribuciones de datos u objetivos empíricos; se distingue de volumen, hardware y cantidad de trabajo. |
| Client drift | Discrepancia de trayectorias o actualizaciones locales respecto a una referencia global definida, especialmente al entrenar sobre objetivos heterogéneos; no tiene aquí una única métrica universal. |
| Inconsistencia del objetivo | Situación en la que la dinámica favorece una solución distinta de la del objetivo global deseado, bajo los supuestos que se estén analizando. |
| Envolvente convexa | Conjunto de combinaciones de unos vectores con pesos no negativos y suma uno; contiene su media ponderada bajo esas condiciones. |

## 11. Implicaciones científicas y cuestiones abiertas

La jornada permite distinguir tres errores que afectarían al diseño posterior: considerar la sincronía como consecuencia automática de la arquitectura; utilizar accuracy como si fuera el objetivo diferenciable de entrenamiento; y asignar mayor importancia a los datos en función de la capacidad de repetirlos durante más pasos.

El repaso algebraico proporciona comprobaciones concretas: calcular las diferencias con un signo definido, normalizar los pesos de los participantes, verificar la equivalencia entre formas de FedAvg y examinar su envolvente convexa. Los ejemplos de pérdida local/global muestran por qué una ventaja local no demuestra una ventaja conjunta.

Estas herramientas preparan el estudio de FedAvg, FedNova y otros candidatos, sin seleccionar métodos ni afirmar originalidad. El ejemplo de cambiar pesos no resuelve el problema general del trabajo desigual; y el modelo temporal no acredita mejoras de eficiencia. Se conservan abiertas:

1. ¿Cómo afecta el trabajo local desigual a la dinámica de optimización?
2. ¿Cuándo aparece inconsistencia respecto al objetivo global?
3. ¿Cómo distinguir el efecto de la heterogeneidad computacional del de la heterogeneidad estadística?
4. ¿Cómo comparar estrategias mediante presupuestos temporales y computacionales equivalentes?
5. ¿Cómo modelar y calibrar las diferentes capacidades computacionales?
6. ¿Qué mecanismos de agregación pueden compensar los efectos del trabajo local desigual?
7. ¿En qué condiciones una modificación de los pesos o de la normalización de las actualizaciones mejora el aprendizaje?

Las respuestas exigirán estado del arte, supuestos, protocolo y evidencia adecuados; no se deducen de la puntuación personal ni de los ejercicios hipotéticos. Se mantienen los controles iniciales y la posible incorporación posterior de non-IID como orientación pendiente, sin afirmar aprobación del tutor.

## 12. Seguimiento documental de la jornada

- Se crea este apunte en la carpeta y con la nomenclatura establecidas. Se consulta el [día 11](semana_03_dia_01.md) y la síntesis de semana 2 para conservar estilo y trazabilidad.
- Se revisan [scope.md](../../scope.md), [decisions.md](../../decisions.md) y [questions.md](../../questions.md). Los criterios y preguntas científicas siguen vigentes; no requieren duplicar aquí sus registros mediante cambios en esos tres archivos.
- Se actualiza únicamente la [memoria de continuidad](../../../MEMORIA_PROYECTO_TFG.md) para localizar el apunte y distinguir evaluación inicial, refuerzo resuelto y comprensión declarada.
- Se mantiene el seguimiento con el tutor previsto para el **07/12/2026**. No se registra correo enviado, respuesta, reunión confirmada ni aprobación metodológica.
- La referencia del día 11 es `925cb8a550a0c22c8f1ccc77ebfc45278d13fb1a`; el HEAD real de partida es `416860f415c751eec1a4dfa5fc75c05ae4d65c68`. Los archivos `.serena/.gitignore` y `.serena/project.yml` ya pertenecen a ese commit posterior: no se incorporan ni se modifican en esta jornada.
- No se implementan algoritmos ni se ejecutan experimentos. No se instalan herramientas ni se elige dataset, modelo, framework o baseline definitivo. No se avanza al día 13.
- En la preparación inicial, el apunte y la actualización de continuidad se conservaron sin commit ni push. La instrucción posterior de cierre autoriza versionar selectivamente esos dos archivos, tras la validación final y revisión del índice, y ejecutar `git push origin main` sin forzar. El hash y el resultado se comprueban en Git y en el informe de cierre.

## 13. Referencias bibliográficas

Se reutilizan las entradas de [references.bib](../../../references/references.bib), sin crear ni modificar registros bibliográficos.

1. Yang, Q., Liu, Y., Cheng, Y., Kang, Y., Chen, T. y Yu, H. (2019). *Federated Learning*. Morgan & Claypool Publishers. DOI: [10.2200/S00960ED2V01Y201910AIM043](https://doi.org/10.2200/S00960ED2V01Y201910AIM043). ISBN electrónico: 9781681736983. Clave: `2019YangFederated`. Estudio principal: §§1.2, 1.2.1 y 1.2.2, pp. impresas 3–10, PDF 23–30; ecuación (1.1), p. 4, y figuras 1.1–1.5 según la tabla de §1.1 de estos apuntes. Localizadores contrastados mediante ChatGPT según la información del usuario.
2. Luzón, M. V., Rodríguez-Barroso, N., Argente-Garrido, A., Jiménez-López, D., Moyano, J. M., Del Ser, J., Ding, W. y Herrera, F. (2024). *A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends*. IEEE/CAA Journal of Automatica Sinica, 11(4), 824–850. DOI: [10.1109/JAS.2024.124215](https://doi.org/10.1109/JAS.2024.124215). Clave: `luzonTutorialFederatedLearning2024`. Fuente complementaria; localizadores de fundamentos, categorías, privacidad y diseño recuperados de los apuntes anteriores.
3. McMahan, B., Moore, E., Ramage, D., Hampson, S. y Agüera y Arcas, B. (2017). *Communication-Efficient Learning of Deep Networks from Decentralized Data*. AISTATS, PMLR 54, 1273–1282. [Publicación original](https://proceedings.mlr.press/v54/mcmahan17a.html). arXiv: 1602.05629. Clave: `pmlr-v54-mcmahan17a`. Referencia de continuidad de FedAvg; su estudio detallado no se acredita por esta jornada.
4. Wang, J., Liu, Q., Liang, H., Joshi, G. y Poor, H. V. (2020). *Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization*. NeurIPS 33, 7611–7623. [Publicación original](https://papers.neurips.cc/paper_files/paper/2020/hash/564127c03caab942e503ee6f810f54fd-Abstract.html). arXiv: 2007.07481. Clave: `NEURIPS2020_564127c0`. FedNova se cita como candidato introducido previamente, sin atribuir una nueva lectura detallada, garantías comprobadas o resultados al TFG.

## 14. Validación documental de la sesión

- Comprobadas las **16 preguntas y sus 16 respuestas completas**, las operaciones de los dos ejercicios vectoriales y los 30 términos del glosario. Las preguntas 11–16 permanecen identificadas como soluciones de referencia de refuerzo.
- Recalculados con aritmética exacta los pesos, diferencias, agregaciones, tolerancias de rendimiento, tiempos y pasos, ejemplo de doble amplificación, cuadráticas y suma de calificaciones. Las dos formulaciones de FedAvg coinciden en los ejercicios y los agregados satisfacen sus comprobaciones convexas.
- Revisados los tres bloques Mermaid mediante su estructura de flowchart, declaraciones de nodos y conexiones. Revisados delimitadores, grupos y entornos LaTeX. No se ha realizado renderizado de diagramas ni compilación LaTeX; la validación es estructural y matemática.
- Comprobados los destinos de los enlaces internos y las cuatro claves bibliográficas existentes. La comprobación de los PDF originales se atribuye a ChatGPT según el usuario, no a una inspección de Codex.
- Ejecutados `git status` y `git diff --check`, con comprobación adicional del archivo nuevo sin incorporarlo al índice. El único documento versionado modificado es la memoria de continuidad; no se modifican instrucciones, fuentes bibliográficas ni Serena.
- Durante la preparación inicial se conservaron índice y HEAD. El versionado del día 12 se autoriza expresamente en su propia instrucción de cierre, condicionado a las comprobaciones documentales y del historial, a incluir únicamente los dos archivos de la jornada y a revisar el índice antes del commit. Se verifica el remoto y la sincronización final sin forzar ni reescribir el historial.
