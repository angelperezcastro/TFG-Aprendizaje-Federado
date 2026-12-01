# Semana 3 — Día 3: Privacidad, seguridad y mecanismos de protección en aprendizaje federado

**Fase:** Fundamentos teóricos\
**Fecha planificada:** 09/12/2026\
**Fecha real de realización:** 01/12/2026\
**Jornada:** 13 de 121 previstas; semana 3, día de trabajo 3\
**Referencia Git de partida:** `cc36221a501b63e517d12f42ddd5bb6f4e06baaa`\
**Tema:** Exploración del capítulo 2 de Yang y selección de sus contenidos relevantes para el TFG.

## 1. Objetivo, fuentes y procedencia

La jornada estudia por qué conservar los datos en los clientes no basta para garantizar privacidad y cómo se distinguen amenazas, adversarios y mecanismos de protección. Se relacionan esos conceptos con FL síncrono bajo heterogeneidad computacional, sin convertir la criptografía, los ataques o la privacidad diferencial en nuevos objetivos experimentales obligatorios.

### 1.1. Fuente principal y localizadores

Fuente: Yang et al. (2019), *Federated Learning*, capítulo 2, *Background*, pp. impresas 17–32, pp. 37–52 del PDF; clave existente `2019YangFederated`.

| Apartado | Título o contenido | Páginas impresas | Páginas PDF de la copia indicada |
|---|---|---|---|
| 2.1 | Privacy-Preserving Machine Learning | 17 | 37 |
| 2.2 | PPML and Secure ML | 17–18 | 37–38 |
| Tabla 2.1 | Comparison between PPML and secure ML | 18 | 38 |
| 2.3.1 | Privacy Threat Models | 18–21 | 38–41 |
| 2.3.2 | Adversary and Security Models | 21 | 41 |
| 2.4.1 | Secure Multi-Party Computation | 21–26 | 41–46 |
| 2.4.2 | Homomorphic Encryption | 26–29 | 46–49 |
| 2.4.3 | Differential Privacy | 29–32 | 49–52 |
| Agregación segura | Referencia indirecta a Bonawitz et al. (2017) | 25–26 | 45–46 |
| Definición 2.2 y ecuación (2.3) | Privacidad diferencial | 29 | 49 |
| Definición 2.3 | Sensibilidad | 30 | 50 |
| Clasificación de perturbaciones | Input, objective, algorithm y output perturbation | 31 | 51 |
| DP-SGD, moments accountant y FL | SGD privado y privacidad a nivel de cliente | 32 | 52 |

**Procedencia de la verificación:** el usuario comunica que estos localizadores se contrastaron mediante ChatGPT con el PDF original disponible en su proyecto de ChatGPT. En la instrucción de cierre confirma una nueva comprobación mediante ChatGPT del capítulo 2, pp. impresas 17–32, PDF 37–52, incluidos los localizadores de agregación segura, cifrado homomórfico y privacidad diferencial. Las correspondencias PDF utilizan el desplazamiento de 20 páginas de esa copia. Codex no afirma haber inspeccionado directamente el libro en esta sesión; comprueba la consistencia con los metadatos y documentos locales disponibles.

### 1.2. Qué procede de cada tipo de evidencia

- **Fuentes originales según el estudio comunicado:** clasificación PPML/Secure ML, modelos de amenaza y adversario, MPC, HE, DP y localizadores de Yang indicados arriba. No se reproducen citas textuales del libro.
- **Conceptos recuperados:** arquitectura y coordinación, objetivo global, FedAvg, pasos locales y modelo temporal de los [días 11](semana_03_dia_01.md) y [12](semana_03_dia_02.md), con trazabilidad a la semana 2.
- **Elaboraciones didácticas:** explicaciones, diagramas, ejemplos de salarios y máscaras, desarrollos de sensibilidad y clipping y comparación entre garantías. No representan protocolos implementados ni demostraciones criptográficas.
- **Ejemplos matemáticos hipotéticos:** agregación escalar, cancelación de máscaras y costes temporales. No son resultados medidos de MPC, HE, DP ni de ningún experimento del TFG.
- **Propuestas metodológicas:** comenzar con participantes que siguen el protocolo y sin mecanismos adicionales de protección para aislar variables. No son decisiones definitivas aprobadas por el tutor.

Se reutilizan las referencias de [references.bib](../../../references/references.bib). Bonawitz et al. (2017) aparece únicamente como referencia **citada por Yang**, sin atribuir una consulta directa de ese artículo ni crear una entrada bibliográfica no contrastada.

## 2. PPML, privacidad y seguridad

### 2.1. Privacy-Preserving Machine Learning

PPML estudia cómo realizar tareas de aprendizaje limitando la información privada que se revela durante el tratamiento, el entrenamiento o la utilización de los modelos. La protección se formula respecto a información, observadores y accesos determinados; no basta con etiquetar un sistema como «privado».

La **privacidad** concierne al acceso, tratamiento y divulgación de información personal y a lo que puede inferirse sobre los individuos. La **confidencialidad** restringe la revelación de información a partes no autorizadas, incluyendo datos personales o información de una organización. Son conceptos relacionados, sin constituir una evaluación jurídica de un escenario concreto.

FL reduce la necesidad de centralizar los registros originales. Sin embargo, parámetros, gradientes y desplazamientos son funciones del entrenamiento y dependen de esos registros. Una comunicación que no contiene una copia literal del dataset puede conservar información útil para inferencias sobre él.

```mermaid
flowchart LR
    D["Datos privados en el cliente"]
    L["Entrenamiento local"]
    U["Actualizacion del modelo: informacion derivada"]
    S["Servidor de agregacion"]
    E["Posible exposicion si un observador accede a la actualizacion"]
    D --> L
    L --> U
    U --> S
    U -.-> E
```

El diagrama es una elaboración de estos apuntes. Identifica un posible punto de exposición; no demuestra que siempre sea posible reconstruir todos los datos ni que el servidor sea necesariamente adversario. Un acceso permitido por el protocolo puede seguir siendo relevante para el análisis de privacidad.

**Trazabilidad:** Yang, §2.1, p. 17, y §2.3.1, especialmente p. 19; repaso de las limitaciones de privacidad ya registradas con Luzón, §III-D, en jornadas anteriores.

### 2.2. PPML y Secure ML en la terminología de Yang

En §2.2 y la tabla 2.1, Yang distingue el énfasis en privacidad/confidencialidad del énfasis en integridad/disponibilidad. Se conserva esa terminología al estudiar el capítulo, sin asumir que todos los trabajos utilizan *Secure ML* con el mismo alcance.

| Enfoque en esta clasificación | Objetivo principal | Amenazas características | Mecanismos o criterios de defensa posibles |
|---|---|---|---|
| PPML | Limitar revelación de información privada o confidencial | Inferencias sobre datos, mensajes, modelos o participación | MPC, HE, agregación segura, DP y control de accesos, según el modelo de amenaza |
| Secure ML | Preservar el comportamiento previsto y la operación del aprendizaje | Manipulación del entrenamiento, de las contribuciones o del funcionamiento | Validación de entradas, reglas de integridad, defensas robustas y medidas de disponibilidad, según el escenario |

Los mecanismos de una fila no ofrecen una garantía universal contra todas sus amenazas. Cifrar una actualización puede ocultar su contenido sin demostrar que sea una actualización válida. Añadir privacidad a una salida no certifica que el modelo tenga una accuracy determinada.

Las tres propiedades se distinguen así:

1. **Violación de confidencialidad:** una parte obtiene información que debía permanecer restringida.
2. **Violación de integridad:** se altera de manera no autorizada la información, el proceso o el comportamiento que se pretende preservar.
3. **Violación de disponibilidad:** se impide o limita el uso del sistema o la obtención de sus resultados cuando se requieren.

En el TFG interesa evitar un diagnóstico precipitado: una actualización atípica puede proceder de más pasos locales, de datos estadísticamente diferentes o de una manipulación deliberada. Su magnitud no basta para distinguir esas causas. Una observación inesperada requiere comprobar configuración, datos y supuestos antes de describirla como ataque.

## 3. Modelos de amenaza y de adversario

### 3.1. Qué debe declarar un modelo de amenaza

Un modelo de amenaza especifica qué se protege, frente a quién, qué información puede observar o modificar ese actor y bajo qué hipótesis se evalúa una defensa. Importan la salida publicada, los mensajes intermedios, los metadatos, los participantes comprometidos y la posible colusión.

Estas dimensiones permiten separar el comportamiento permitido por el protocolo de la información que se intenta ocultar. No se desarrollan aquí procedimientos para implementar ataques.

### 3.2. Ataques de inferencia y manipulación

- **Reconstruction attacks:** intentan recuperar muestras, características u otra información privada a partir de gradientes, actualizaciones, salidas u otros valores observables. El éxito depende del acceso y de las condiciones del problema; no se presupone recuperación exacta.
- **Model inversion attacks:** usan acceso al modelo para intentar inferir información sobre los datos con los que se entrenó. La denominación puede solaparse con reconstrucción en distintas taxonomías; no se presenta una partición universal entre ambos términos.
- **Membership-inference attacks:** intentan decidir si una muestra concreta perteneció al conjunto de entrenamiento. Saber que perteneció puede ser una revelación relevante aunque no se reconstruya su contenido.
- **Attribute-inference attacks:** intentan deducir atributos privados o información identificativa de los registros o sus propietarios a partir de lo observable.
- **Model poisoning attacks:** manipulan deliberadamente el aprendizaje o las contribuciones para alterar el comportamiento del modelo global. La amenaza se dirige principalmente a su integridad y puede afectar a su disponibilidad o utilidad.
- **Backdoor attacks:** persiguen un comportamiento no deseado bajo ciertas condiciones o patrones de activación. Son una modalidad de manipulación, no un sinónimo de todo poisoning; un modelo manipulado puede presentar otros tipos de deterioro.

**White-box access** permite observar elementos internos según el escenario, como parámetros o gradientes. **Black-box access** permite consultas y observación de respuestas sin acceso directo a esos elementos internos. Ninguna etiqueta determina por sí sola la fuerza de un ataque: hay que especificar exactamente qué está disponible.

Yang también comenta la reconstrucción o extracción del propio modelo mediante consultas. La **extracción de modelos** busca aproximar o reproducir el comportamiento de un modelo; la **inferencia sobre datos** busca información sobre registros, atributos o participación. Son objetivos conceptualmente distintos, aunque puedan coexistir.

### 3.3. Comparación de amenazas

| Amenaza | Objetivo | Información o componente afectado | Propiedad comprometida | Defensa posible, condicionada | Relevancia para el TFG |
|---|---|---|---|---|---|
| Reconstrucción | Recuperar información de registros | Gradientes, actualizaciones o salidas | Privacidad/confidencialidad | Limitar observaciones, mecanismos criptográficos o DP adecuados | Motiva no equiparar FL con privacidad |
| Inversión del modelo | Inferir información de entrenamiento usando el modelo | Parámetros o respuestas | Privacidad/confidencialidad | Diseño del acceso y de la divulgación; garantías apropiadas | Contexto de interpretación |
| Membership inference | Inferir pertenencia al entrenamiento | Comportamiento o información del modelo | Privacidad/confidencialidad | DP con unidad de protección adecuada, entre otras medidas | Contexto teórico |
| Attribute inference | Inferir atributos privados | Información derivada y contexto auxiliar | Privacidad/confidencialidad | Minimización de divulgación y mecanismos acordes a la amenaza | Contexto teórico |
| Extracción de modelos | Reproducir su comportamiento | Interfaz o información del modelo | Confidencialidad del modelo o control de su uso, según el caso | Control del acceso y de la divulgación | Distinguir de revelar datos |
| Model poisoning | Alterar el aprendizaje global | Datos de entrenamiento, parámetros o contribuciones | Integridad; posible disponibilidad | Controles de validez y defensas de robustez justificadas | No se introduce en los primeros experimentos propuestos |
| Backdoor | Inducir un comportamiento bajo una condición | Modelo y proceso de aprendizaje | Integridad | Medidas específicas de prevención o detección, sin garantía general | No se introduce como objetivo experimental |

La tabla reúne posibilidades de defensa, no garantías demostradas para este proyecto. Por ejemplo, ocultar contribuciones individuales puede reducir una observación disponible para inferencia, pero no protege automáticamente frente a toda información deducible del agregado. Tampoco una defensa de privacidad elimina por sí sola actualizaciones maliciosas.

**Trazabilidad:** Yang, §2.3.1, pp. 18–21. Las relaciones concretas con las variables del TFG y la presentación tabular son elaboraciones didácticas.

### 3.4. Participantes honestos, semi-honestos y maliciosos

Yang, §2.3.2, p. 21, distingue expresamente **semi-honesto** y **malicioso**. Se añade el participante honesto como referencia didáctica:

| Figura | Comportamiento considerado |
|---|---|
| Participante honesto | Sigue el protocolo y no persigue un objetivo adversario en el escenario didáctico. |
| Semi-honesto u honest-but-curious | Sigue el protocolo, pero analiza los mensajes y su información disponible para aprender algo adicional a lo permitido por la finalidad de privacidad. |
| Adversario malicioso | Puede desviarse deliberadamente del protocolo, enviar valores alterados o actuar fuera de las instrucciones previstas. |

El término **pasivo** enfatiza observar sin alterar el proceso; **activo**, la capacidad de intervenir o modificarlo. Su relación exacta con las categorías anteriores depende del modelo: un observador pasivo externo no tiene por qué ser un participante semi-honesto. La **colusión** permite que varias partes combinen lo que conocen; una garantía para cierto número de participantes comprometidos no se extiende automáticamente a cualquier coalición.

Un cliente que realiza 10 pasos mientras otros realizan 100 no es necesariamente malicioso. Si esa cantidad es compatible con el protocolo y sus recursos, está cumpliéndolo. Hay que separar el trabajo permitido, el trabajo comunicado y lo efectivamente realizado; una diferencia de capacidad no prueba intención adversaria.

**Propuesta inicial de metodología:** usar participantes que ejecutan correctamente el protocolo, sin introducir ataques adversarios en los primeros experimentos. La finalidad es aislar heterogeneidad computacional y trabajo desigual. Se registra como propuesta, pendiente de validación, no como una decisión definitiva del tutor.

## 4. Computación segura multipartita y agregación segura

### 4.1. Qué calcula y qué protege MPC

Secure Multi-Party Computation permite que varias partes calculen conjuntamente una función de sus entradas privadas limitando lo que revelan más allá del resultado permitido y de la información autorizada por el protocolo. La seguridad exige especificar adversarios, colusión y otros supuestos; no equivale a que nada pueda deducirse nunca del resultado.

**Ejemplo intuitivo hipotético:** tres personas con salarios de 2000, 3000 y 4000 unidades monetarias quieren conocer la media. La suma es 9000 y la media $9000/3=3000$. Un protocolo apropiado podría producir la media sin mostrar cada entrada a las demás partes. El ejemplo no proporciona tal protocolo: solo identifica entradas privadas y resultado deseado.

La media sigue siendo información publicada. Si se combina con información auxiliar suficiente, puede permitir deducciones sobre una entrada. La garantía criptográfica se refiere a lo que añade el protocolo respecto a la información permitida; no elimina toda inferencia lógica a partir de la función calculada.

Conceptos introductorios de §2.4.1:

- **Secret sharing:** representar un secreto mediante fragmentos distribuidos de forma que el conjunto autorizado pueda reconstruirlo y conjuntos no autorizados no obtengan la información que el esquema pretende ocultar. El umbral y la garantía dependen del esquema.
- **Oblivious transfer:** primitiva en la que una parte recibe una opción entre entradas de otra, ocultando su elección al emisor y sin obtener las restantes entradas bajo los supuestos correspondientes.
- **Garbled circuits:** representación criptográficamente protegida de un circuito para evaluar una función sin revelar indebidamente sus entradas. No se estudia aquí su construcción ni una prueba de seguridad.

Estas descripciones no implementan primitivas ni fijan parámetros criptográficos. **Fuente:** Yang, §2.4.1, pp. 21–26.

### 4.2. Agregación convencional y segura

En una agregación convencional, el servidor puede recibir cada modelo o actualización individual y calcular después su combinación. En una agregación segura apropiada, obtiene un resultado agregado sin acceder directamente a las contribuciones individuales, bajo el modelo de seguridad establecido.

Yang describe en pp. 25–26 una aplicación de agregación segura con referencia a **Bonawitz et al. (2017)**. Esa es una referencia indirecta a través de Yang; estos apuntes no acreditan lectura del artículo original ni reproducen su protocolo.

Conviene distinguir **qué se agrega** y **qué se puede observar**. La agregación por muestras de FedAvg define una operación sobre contribuciones; un protocolo criptográfico compatible puede intentar calcular esa misma operación con otras restricciones de observación. No se deduce de ello que cualquier protocolo tenga el mismo coste o soporte cualquier función.

### 4.3. Ejemplo algebraico de máscaras

Sean las actualizaciones escalares hipotéticas

$$
\Delta_A=4,\qquad \Delta_B=2,\qquad \Delta_C=-3.
$$

La suma sin máscaras es $4+2-3=3$. Se consideran las máscaras $r$, $-r+5$ y $-5$, cuya suma es cero:

$$
r+(-r+5)+(-5)=0.
$$

Los mensajes son

$$
m_A=4+r,\qquad m_B=2-r+5,\qquad m_C=-3-5.
$$

Al sumarlos,

$$
\begin{aligned}
m_A+m_B+m_C
&=(4+r)+(2-r+5)+(-3-5)\\
&=(4+2-3)+(r-r)+(5-5)=3.
\end{aligned}
$$

Con $r=10$ se obtiene:

| Cliente | Actualización | Máscara | Mensaje ilustrativo |
|---|---:|---:|---:|
| A | 4 | 10 | 14 |
| B | 2 | $-10+5=-5$ | $-3$ |
| C | $-3$ | $-5$ | $-8$ |
| Suma | 3 | 0 | 3 |

La comprobación numérica es $14-3-8=3$. El ejemplo demuestra **cancelación algebraica y conservación de la suma**, no un protocolo criptográfico seguro completo. Una máscara fija conocida no proporciona por sí sola una garantía de ocultación. La seguridad real depende de su generación y secreto, del modelo de adversario, de la colusión y de la gestión de abandonos e intercambios.

Tampoco debe extrapolarse la cancelación a cualquier subconjunto: si falta un mensaje, pueden quedar máscaras sin compensar. Resolver abandonos requiere mecanismos adicionales de un protocolo real.

### 4.4. Relación con FedAvg y acceso a contribuciones individuales

Se conserva la notación del día 12: $N$ clientes, $n_i>0$ muestras locales, $n=\sum_i n_i$, modelo global inicial $w^t$ y desplazamiento $\Delta_i^t=w_i^t-w^t$. Con participación completa, $p_i=n_i/n$ y

$$
w^{t+1}=w^t+\sum_{i=1}^{N}p_i\Delta_i^t.
$$

Un protocolo compatible puede calcular una suma de contribuciones ponderadas $\sum_i p_i\Delta_i^t$, aplicando los pesos de forma prevista por su funcionalidad. Si solo participa el conjunto no vacío $S_t$, los pesos de la variante estudiada son $q_i^t=n_i/\sum_{h\in S_t}n_h$ y se suman $q_i^t\Delta_i^t$. Los pesos, denominadores y la codificación numérica deben definirse; no se obtienen automáticamente del ejemplo escalar de máscaras.

Si un método necesita que el servidor inspeccione $\|\Delta_i^t\|$ o su dirección para cada cliente y el protocolo solo revela la suma, ese acceso directo no está disponible. Conocer una suma no determina en general cada sumando ni su norma.

**Contraejemplo didáctico:** las ternas $(4,2,-3)$ y $(1,1,1)$ suman 3 y tienen magnitudes individuales diferentes. Esto prueba falta de identificabilidad a partir de la suma sola, no una garantía de privacidad frente a información adicional.

La limitación depende de la función permitida. Pueden estudiarse rediseños, cantidades calculadas localmente o protocolos que evalúen otras funciones protegidas. No se declara imposible combinar toda agregación avanzada con criptografía ni se propone hacerlo en los primeros experimentos.

## 5. Cifrado homomórfico

### 5.1. Texto plano, cifrado y cómputo

El cifrado convencional protege la representación de un mensaje durante almacenamiento o comunicación. En un flujo habitual de procesamiento, se descifra para operar sobre el texto plano y se protege de nuevo el resultado si procede. Esta descripción de un flujo no niega otras formas de computación segura.

El cifrado homomórfico permite realizar determinadas operaciones sobre valores cifrados de manera que, al descifrar el resultado, se obtiene la operación correspondiente sobre los valores originales. No implica que quien calcula pueda descifrar ni que estén permitidas todas las operaciones en cualquier esquema.

Para un esquema aditivo, la formulación didáctica es

$$
\operatorname{Dec}\bigl(\operatorname{Enc}(a)\oplus
\operatorname{Enc}(b)\bigr)=a+b.
$$

$a$ y $b$ son mensajes del dominio soportado; $\operatorname{Enc}$ es cifrado y $\operatorname{Dec}$ descifrado bajo claves compatibles. $\oplus$ representa una operación del esquema sobre cifrados, no necesariamente la suma ordinaria de su representación binaria. La igualdad se interpreta dentro del dominio y la codificación del criptosistema, que pueden ser modulares; no es una garantía de aritmética real exacta sin límites.

### 5.2. PHE, SHE y FHE

| Familia | Capacidad conceptual | Límite que debe comprobarse |
|---|---|---|
| Partially Homomorphic Encryption, PHE | Soporta una clase restringida de operaciones homomórficas, como una operación aditiva o multiplicativa | No autoriza cualquier función por disponer de una operación repetible |
| Somewhat Homomorphic Encryption, SHE | Soporta un conjunto de operaciones con complejidad o profundidad de cómputo limitada | La corrección depende de los límites del esquema y parámetros |
| Fully Homomorphic Encryption, FHE | Permite evaluar circuitos de profundidad arbitraria mediante los mecanismos apropiados del esquema | No equivale a coste nulo, mensajes pequeños o capacidad ilimitada con una configuración fija |

Estas son categorías conceptuales de capacidad de evaluación. No se implementa ni selecciona un criptosistema.

```mermaid
flowchart TD
    I["Valores originales"]
    C["Cifrar para transporte o almacenamiento"]
    D["Descifrar en el entorno de procesamiento"]
    P["Calcular sobre texto plano"]
    R["Resultado convencional"]
    H["Cifrar con esquema homomorfico"]
    O["Operaciones compatibles sobre cifrados"]
    U["Descifrar el resultado autorizado"]
    V["Resultado de la operacion"]
    I --> C
    C --> D
    D --> P
    P --> R
    I --> H
    H --> O
    O --> U
    U --> V
```

El diagrama compara dos flujos didácticos, no dos implementaciones medidas. La protección depende también de claves, accesos y finalidad del resultado; no se infiere seguridad integral del diagrama.

### 5.3. Costes relevantes para clientes heterogéneos

HE puede añadir trabajo de cifrado, evaluación de operaciones compatibles y descifrado. También puede modificar tamaño de mensajes, memoria necesaria y latencia. El reparto de esos costes entre clientes y servidor depende del protocolo y de quién posea las claves.

En dispositivos limitados, un coste adicional puede modificar la duración local o la capacidad disponible para entrenar. No se asigna un número de segundos, un factor de ralentización ni un consumo a HE sin evidencia. La elección del esquema y sus parámetros sería otra variable experimental.

**Trazabilidad:** Yang, §2.4.2, pp. 26–29. La formulación operativa y las consecuencias para los experimentos del TFG son desarrollos didácticos, no resultados del libro reproducidos.

## 6. Privacidad diferencial

### 6.1. Intuición y unidad de protección

La privacidad diferencial limita cuánto puede cambiar la **distribución de las salidas** de un mecanismo cuando se modifica una contribución protegida. No exige salidas idénticas ni se define por ocultar literalmente un campo del dataset. La aleatoriedad y la comparación entre datasets vecinos forman parte de la garantía.

Dos datasets son **vecinos**, $D\sim D'$, según una relación que debe fijarse. Por ejemplo, pueden diferir en la presencia de un registro o en la sustitución de uno; esas convenciones no son intercambiables sin comprobar la sensibilidad.

- **A nivel de registro:** la contribución protegida es una observación.
- **A nivel de cliente:** la contribución protegida es el conjunto de datos o la participación de un cliente, según la vecindad elegida.

Una garantía por registro no se convierte automáticamente en una garantía por cliente. Este puede aportar muchas observaciones y participar en varias rondas. La mención de privacidad a nivel de cliente en FL se localiza en Yang, p. 32.

### 6.2. Definición 2.2 y ecuación (2.3)

La condición estudiada se escribe

$$
\Pr[M(D)\in S]\leq
\exp(\varepsilon)\Pr[M(D')\in S]+\delta.
$$

| Símbolo | Significado |
|---|---|
| $D,D'$ | Datasets vecinos bajo la relación de contribución protegida declarada. |
| $M$ | Mecanismo aleatorio cuya salida se observa; puede ser un resultado o una divulgación definida del proceso. |
| $S$ | Conjunto medible de resultados posibles, no el conjunto $S_t$ de participantes de una ronda. |
| $\Pr$ | Probabilidad sobre la aleatoriedad del mecanismo para el dataset fijado. |
| $\varepsilon\geq0$ | Parámetro que controla la relajación multiplicativa entre distribuciones. |
| $\delta\in[0,1)$ | Término aditivo de relajación de la garantía. |

La desigualdad debe cumplirse para **todos** los pares vecinos y **todos** los conjuntos medibles de salidas. No basta con comprobar una muestra de ruido, un ejemplo favorable o una comparación concreta. Con vecindad simétrica también se exige al intercambiar $D$ y $D'$.

Un $\varepsilon$ menor impone una garantía más estricta, manteniendo iguales las demás condiciones y $\delta$. El término $\delta$ permite una relajación aditiva; no se interpreta sin más como una probabilidad de que todos los datos queden expuestos. Con $\delta=0$ se habla de privacidad diferencial pura; con término aditivo se estudia una garantía aproximada.

**No confundir dos usos de $\delta$:** aquí es un parámetro de privacidad, que puede denotarse $\delta_{\mathrm{DP}}$ para aclararlo. En el día 12, la $\delta$ de *performance loss* era una tolerancia de rendimiento. No tienen la misma definición ni representan la misma unidad.

**Trazabilidad:** Yang, definición 2.2 y ecuación (2.3), p. 29. Las aclaraciones sobre símbolos, cuantificadores y notación explicitan el uso de la fórmula en estos apuntes, sin atribuir una nueva inspección directa del PDF a Codex.

### 6.3. Sensibilidad y ruido calibrado

La sensibilidad describe cuánto puede cambiar una función al modificar la contribución protegida. Como formalización didáctica de sensibilidad global para una función vectorial $f$, usando norma $L_1$,

$$
\mathcal S_1(f)=
\sup_{D\sim D'}\|f(D)-f(D')\|_1.
$$

La función $f$, la vecindad, el dominio y la norma deben especificarse. Se utiliza supremo para cubrir casos donde el máximo no se alcanza. Si no hay cota finita bajo esos supuestos, no se puede asumir una calibración finita del ruido a partir de una sensibilidad sin cota finita. Otras formulaciones utilizan normas adecuadas a otros mecanismos.

Esta expresión desarrolla el concepto de la **definición 2.3, p. 30**; no se presenta como una transcripción literal de su notación. Acotar datos o limitar contribuciones son formas de controlar sensibilidad cuando se diseñan de manera coherente con la función y la vecindad.

Para una actualización local, la expresión ilustrativa

$$
\widetilde\Delta_i^t=\Delta_i^t+z_i^t
$$

distingue el desplazamiento original $\Delta_i^t$, la perturbación aleatoria $z_i^t$ y la actualización perturbada $\widetilde\Delta_i^t$. **La ecuación por sí sola no acredita DP.** Se necesitan mecanismo, sensibilidad, distribución y escala de ruido, acceso del observador y parámetros de privacidad compatibles.

Tampoco añadir ruido en cada cliente determina por sí solo si se obtiene una garantía local, central o a nivel de cliente. Importan la unidad protegida y lo que se divulga. La criptografía puede proteger mensajes y DP limitar inferencias sobre una salida; son garantías diferentes, aunque puedan combinarse en diseños concretos.

### 6.4. Categorías de perturbación

Yang distingue en p. 31 cuatro lugares de intervención en el aprendizaje:

| Categoría | Dónde se introduce la perturbación | Qué debe comprobarse |
|---|---|---|
| Input perturbation | En datos o información de entrada antes del aprendizaje | Unidad protegida, mecanismo de acceso y efecto sobre la información usada para entrenar |
| Objective perturbation | En la función que se optimiza, por ejemplo mediante un término aleatorio | Sensibilidad, supuestos de optimización y garantía del mecanismo completo |
| Algorithm perturbation | Durante el procedimiento de aprendizaje, como perturbaciones en pasos o gradientes | Efectos iterativos, acotación de contribuciones y composición |
| Output perturbation | Sobre el resultado calculado antes de divulgarlo | Sensibilidad del resultado y calibración de la publicación |

La clasificación indica dónde se actúa, no demuestra privacidad por el mero hecho de actuar allí. Perturbar la entrada y perturbar una actualización final pueden producir dinámicas y observaciones diferentes.

### 6.5. DP-SGD, clipping y contabilización

Como introducción conceptual, DP-SGD combina cálculo de gradientes individuales, limitación de su norma, introducción de ruido calibrado y contabilización de la garantía a lo largo del proceso.

Para un gradiente no nulo $g_j$ y un umbral $C_{\mathrm{clip}}>0$, una expresión didáctica de clipping por norma es

$$
\bar g_j=g_j\min\left\{1,\frac{C_{\mathrm{clip}}}{\|g_j\|_2}\right\},
\qquad \|\bar g_j\|_2\leq C_{\mathrm{clip}}.
$$

Para $g_j=0$ se define $\bar g_j=0$, evitando división por cero. No se afirma que el capítulo utilice literalmente esta notación. La fórmula explica la acotación de contribuciones; no implementa DP-SGD ni determina por sí sola su garantía.

Después se forma una cantidad agregada y se introduce ruido según un mecanismo diseñado para las condiciones de muestreo y vecindad. Clipping aislado no garantiza DP y añadir cualquier ruido tampoco. Un tratamiento de gradientes por registro no debe presentarse automáticamente como protección de todo un cliente.

Yang menciona SGD privado y el **moments accountant en p. 32**. Conceptualmente, un contador de privacidad permite controlar la garantía del proceso compuesto, usando los parámetros y supuestos del mecanismo. Estas explicaciones complementarias no se atribuyen como una derivación literal completa del capítulo ni incorporan una nueva lectura de los artículos originales citados por el libro.

### 6.6. Composición y dinámica de optimización

Varias divulgaciones sobre datos relacionados requieren considerar la **composición** de garantías. Etiquetar cada operación con unos parámetros no demuestra que esos mismos parámetros describan la salida observable de todo el entrenamiento. Se debe definir qué mensajes o resultados se revelan y contabilizar su efecto con el método apropiado.

La relación con los pasos locales no es una suma automática de un mismo presupuesto por paso en cualquier protocolo. Depende de qué mecanismo usa esos datos, qué se observa, cómo se muestrea y cómo se analiza su salida final o su transcripción.

El ruido puede cambiar magnitud y dirección del gradiente o del desplazamiento. El clipping radial de un vector no nulo preserva la dirección de **ese vector**, pero cambia su magnitud relativa a otros; por ello puede cambiar la dirección del promedio. También puede introducir diferencias respecto al gradiente agregado sin recortar.

La variabilidad del aprendizaje, la loss, la accuracy, las rondas necesarias y el tiempo hasta una calidad común pueden verse afectados. No se atribuye una degradación universal o un porcentaje concreto: la interacción depende del problema, del mecanismo y de sus parámetros. Estos son factores adicionales que el TFG tendría que controlar si los incorporase.

## 7. Relación con heterogeneidad computacional y alcance

### 7.1. Tiempo de entrenamiento y costes de protección

Se conserva la notación del día 12: $\tau_i^t$ es el número entero no negativo de pasos locales y $s_i>0$ la velocidad idealizada en pasos/s. El tiempo que antes se denotaba $T_i^t$ al considerar solo cálculo local se distingue ahora como

$$
T_{\mathrm{entrenamiento},i}^t=\frac{\tau_i^t}{s_i}.
$$

Para añadir fases sin confundir entrenamiento y duración total de la ruta del cliente, se define la **extensión didáctica**

$$
T_i^t=
T_{\mathrm{descarga},i}^t+
T_{\mathrm{entrenamiento},i}^t+
T_{\mathrm{protección},i}^t+
T_{\mathrm{subida},i}^t.
$$

Si las rutas de clientes se ejecutan en paralelo desde un origen común, sus fases se consideran secuenciales, no hay solapamiento adicional ni contención no modelada, y la agregación comienza después de todos los resultados requeridos,

$$
T_{\mathrm{ronda}}^t\approx
\max_{i\in S_t}T_i^t+T_{\mathrm{agregación}}^t.
$$

$S_t$ es el conjunto no vacío cuyos resultados exige el protocolo. $T_{\mathrm{agregación}}^t$ es un coste posterior, no contado ya en las rutas. No se duplica un mismo coste al asignarlo a protección y a servidor. La aproximación no se atribuye directamente a Yang.

MPC, HE o agregación segura pueden requerir fases colectivas, varios intercambios, sincronizaciones o costes de servidor que esta suma no representa por completo. En esos casos hay que ampliar el modelo o medir lo pertinente. Ninguna velocidad ni coste de esta jornada se ha calibrado experimentalmente.

### 7.2. Ejemplo temporal hipotético

Se omiten descarga, subida y agregación para aislar las dos columnas siguientes:

| Cliente | Entrenamiento | Protección adicional | Tiempo total |
|---|---:|---:|---:|
| A | 5 s | 8 s | $5+8=13$ s |
| B | 10 s | 8 s | $10+8=18$ s |
| C | 20 s | 16 s | $20+16=36$ s |

Sin protección, la fase paralela dura $\max(5,10,20)=20$ s. Con esos costes hipotéticos dura $\max(13,18,36)=36$ s. El incremento es

$$
\frac{36-20}{20}\cdot100=\frac{16}{20}\cdot100=80\,\%.
$$

En este ejemplo el cuello de botella **sigue siendo C**; cambia su duración, no su identidad. En otro reparto de costes, la protección podría cambiar también qué cliente marca la barrera. No se deben sumar los tres tiempos totales para describir la ejecución paralela.

Los valores no son mediciones de MPC, HE, DP ni de ningún dispositivo. La tabla demuestra el efecto aritmético de añadir costes distintos, no predice el rendimiento de una técnica.

### 7.3. Calidad, rondas y tiempo hasta objetivo

La protección puede actuar tanto sobre el coste de una ronda como sobre las actualizaciones. Cifrar o agregar de forma protegida puede añadir fases; clipping o ruido pueden modificar la trayectoria. Por ello, comparar únicamente segundos por ronda, o únicamente loss después de cierto número de rondas, no describe todo el compromiso.

El tiempo hasta una accuracy prefijada depende de las rondas necesarias y de sus duraciones acumuladas bajo una evaluación común. Si un método no alcanza el umbral dentro del presupuesto, debe indicarse; no se inventa un tiempo de éxito. Tampoco una alteración de accuracy se atribuye a privacidad sin controlar otros cambios.

### 7.4. Propuesta de aislamiento de variables

Incorporar simultáneamente trabajo desigual, una nueva agregación, criptografía y DP dificultaría separar sus efectos. Los costes de procesamiento y comunicación podrían cambiar la duración; clipping y ruido podrían alterar la optimización. De ahí la propuesta de comenzar con un escenario controlado que no añada esos mecanismos.

| Elemento | Alcance inicial propuesto |
|---|---|
| Heterogeneidad computacional | Objeto principal |
| Trabajo local desigual | Objeto principal |
| Agregación de actualizaciones | Objeto principal |
| Calidad y eficiencia temporal | Objeto principal |
| Heterogeneidad estadística | Factor experimental secundario |
| Secure Aggregation | Contexto teórico |
| Privacidad diferencial | Contexto teórico |
| MPC y HE | Fuera del alcance experimental inicial |
| Ataques maliciosos | Fuera del alcance experimental inicial |

La tabla reúne **propuestas metodológicas**, no decisiones definitivas aprobadas por el tutor. Se propone que los participantes sigan el protocolo sin ataques introducidos durante los primeros experimentos. Esto no identifica a todos los participantes como poseedores de información inocua ni proporciona una garantía criptográfica o DP.

Excluir mecanismos adicionales permite simplificar el aislamiento de variables, pero impide presentar el sistema como formalmente privado por ese solo hecho. Las posibles extensiones de compatibilidad con protección se valorarían únicamente si su justificación y coste lo permiten; no pasan a ser tareas obligatorias del TFG.

## 8. Autoevaluación: diez preguntas y respuestas de referencia

Se conservan los enunciados y los datos facilitados para la jornada. Se documentan diez soluciones completas para estudiar y consultar; **ninguna se atribuye como respuesta del estudiante**. Las preguntas 8, 9 y 10 son las tres preguntas técnicas con localizadores bibliográficos previstas en la actividad diaria. Su resolución documental no acredita una evaluación personal respondida.

### Pregunta 1. Privacidad

**Enunciado:** ¿Por qué mantener los datos originales en los clientes no garantiza automáticamente la privacidad en el aprendizaje federado?

**Respuesta correcta y razonamiento:** Los parámetros, gradientes y actualizaciones compartidos contienen información derivada del entrenamiento sobre los datos originales. Evitar el envío directo de un registro no demuestra que esas cantidades sean independientes de él.

Un observador con acceso a contribuciones o resultados podría intentar inferir características, pertenencia al conjunto de entrenamiento u otra información privada, dependiendo de su acceso y del escenario. La afirmación no exige que cualquier observador pueda reconstruir siempre todos los registros.

FL reduce la necesidad de centralización; una garantía formal necesita declarar modelo de amenaza y mecanismos adecuados. La ubicación de los datos y la protección frente a inferencias son conceptos diferentes.

**Fuente:** Yang, §2.3.1, especialmente p. 19; clave `2019YangFederated`, con verificación de localizadores comunicada mediante ChatGPT.

### Pregunta 2. PPML y Secure ML

**Enunciado:** Explica las diferencias entre PPML y Secure ML según la clasificación de Yang. ¿Qué propiedades protege principalmente cada uno?

**Respuesta correcta y razonamiento:** PPML se centra principalmente en privacidad y confidencialidad, intentando limitar la información privada sobre los datos o el modelo que puede obtener un adversario.

Secure ML, en la clasificación concreta del libro, enfatiza integridad y disponibilidad: impedir manipulaciones del comportamiento previsto o interferencias que inutilicen el aprendizaje. Una revelación no autorizada y una alteración maliciosa son amenazas diferentes, aunque un mismo sistema pueda enfrentarse a ambas.

La terminología no es universal: otros trabajos pueden utilizar *Secure ML* como categoría más amplia. La elección de una defensa depende del objetivo; proteger el contenido de un mensaje no prueba por sí mismo que la contribución enviada sea válida.

**Fuente:** Yang, §2.2 y tabla 2.1, pp. 17–18; clave `2019YangFederated`.

### Pregunta 3. Ataques

**Enunciado:** Explica las diferencias entre:

- Reconstruction attack.
- Model inversion attack.
- Membership-inference attack.
- Model poisoning attack.

**Respuesta correcta y razonamiento:**

- **Reconstruction attack:** intenta recuperar muestras, características o información privada a partir de valores observables del aprendizaje o del modelo.
- **Model inversion attack:** utiliza acceso al modelo para inferir información sobre los datos con los que se entrenó. Puede haber solapamiento terminológico con reconstrucción; no se presenta una frontera universal entre ambos.
- **Membership-inference attack:** intenta determinar si una muestra concreta perteneció al conjunto de entrenamiento, sin necesitar reconstruir todo su contenido.
- **Model poisoning attack:** altera deliberadamente el aprendizaje o las contribuciones para modificar el comportamiento del modelo global.

Los tres primeros se relacionan principalmente con privacidad y confidencialidad; el último, con integridad y potencialmente disponibilidad. Una puerta trasera es una modalidad de manipulación con comportamiento condicionado, no todo poisoning. Extraer o aproximar el propio modelo mediante consultas es otro objetivo, distinto de averiguar datos de entrenamiento.

La comparación describe finalidades y propiedades comprometidas; no proporciona un procedimiento operativo para realizar ataques.

**Fuente:** Yang, §2.3.1, pp. 18–21; clave `2019YangFederated`.

### Pregunta 4. Modelo de amenaza

**Enunciado:** ¿Qué diferencia existe entre un participante semi-honesto y uno malicioso?

Si un cliente realiza únicamente 10 pasos locales mientras los demás realizan 100 debido a su menor capacidad computacional, ¿podemos considerarlo malicioso?

**Respuesta correcta y razonamiento:** Un participante semi-honesto sigue el protocolo, pero analiza los mensajes que recibe para obtener información adicional. Un adversario malicioso puede desviarse deliberadamente de las instrucciones y enviar valores o comportamientos no previstos.

Realizar menos trabajo por disponer de menos recursos no demuestra comportamiento malicioso. Si el protocolo permite 10 pasos a ese cliente, está actuando correctamente aunque otros completen 100. Para juzgar el cumplimiento habría que conocer las reglas, no solo comparar cantidades; tampoco una discrepancia observada demuestra por sí sola intención.

La heterogeneidad computacional es una propiedad del sistema. Como propuesta inicial se consideran participantes que siguen el protocolo, sin ataques introducidos; no se presenta esa propuesta como aprobación del tutor ni como garantía de privacidad.

**Fuente:** Yang, §2.3.2, p. 21; clave `2019YangFederated`. La aplicación al trabajo local desigual es una elaboración propia.

### Pregunta 5. MPC

**Enunciado:** Explica con tus propias palabras qué es la computación segura multipartita y cómo puede aplicarse a la agregación de modelos federados.

**Respuesta correcta y razonamiento:** MPC permite calcular conjuntamente una función sobre entradas privadas limitando su divulgación más allá del resultado permitido bajo el modelo de seguridad. Las partes no necesitan entregar sus entradas directamente a todas las demás para definir esa colaboración.

En FL puede utilizarse para obtener una suma o media de contribuciones sin que el servidor acceda directamente a cada actualización individual. Si la operación deseada es una suma ponderada, el protocolo debe soportar esa funcionalidad y la codificación de los pesos.

El servidor recibe el agregado requerido para actualizar el modelo. La garantía depende de supuestos de adversario, colusión y otros aspectos del protocolo; no impide toda inferencia que se deduzca del resultado publicado y de información auxiliar. Tampoco una suma algebraica con máscaras constituye por sí sola un protocolo seguro.

**Fuente:** Yang, §2.4.1, pp. 21–26; clave `2019YangFederated`.

### Pregunta 6. Cifrado homomórfico

**Enunciado:** ¿Qué diferencia fundamental existe entre el cifrado convencional y el cifrado homomórfico?

¿Por qué incorporar este último podría complicar nuestro estudio de la heterogeneidad computacional?

**Respuesta correcta y razonamiento:** En un flujo convencional de procesamiento suele descifrarse la información para realizar operaciones ordinarias en texto plano dentro del entorno autorizado. Un esquema homomórfico permite ciertas operaciones sobre cifrados cuyo descifrado corresponde al resultado sobre los valores originales.

En el caso aditivo didáctico,

$$
\operatorname{Dec}\bigl(\operatorname{Enc}(a)\oplus
\operatorname{Enc}(b)\bigr)=a+b,
$$

donde $\oplus$ es la operación del esquema, con su dominio y codificación. No es una afirmación de que cualquier cifrado soporte cualquier cálculo.

HE puede añadir trabajo de cifrado, evaluación y descifrado, consumo de memoria, tamaño de mensajes y latencia. Esos costes pueden afectar de forma diferente a los clientes según sus capacidades. Introducirlos junto al trabajo desigual dificultaría aislar qué cambios proceden de entrenamiento, agregación o protección. No se asigna un coste numérico sin medirlo.

**Fuente:** Yang, §2.4.2, pp. 26–29; clave `2019YangFederated`. Las consecuencias para el diseño experimental son elaboración propia.

### Pregunta 7. Repaso de FedAvg

**Enunciado:** Tenemos un modelo global inicial igual a 10.

| Cliente | Muestras | Pasos locales | Modelo local final |
|---|---:|---:|---:|
| A | 500 | 100 | 14 |
| B | 500 | 10 | 8 |

Calcula los pesos explícitos, las actualizaciones locales y el nuevo modelo global.

¿Deberíamos aumentar automáticamente el peso de A porque realiza diez veces más pasos?

**Respuesta correcta y operaciones:** Los datos son hipotéticos. El total es $n=500+500=1000$. Los pesos por muestras son

$$
p_A=p_B=\frac{500}{1000}=0{,}5.
$$

Las diferencias respecto al modelo inicial son

$$
\Delta_A=14-10=4,\qquad \Delta_B=8-10=-2.
$$

La agregación directa da

$$
w^{t+1}=0{,}5\cdot14+0{,}5\cdot8=7+4=11.
$$

La forma con diferencias da

$$
w^{t+1}=10+0{,}5\cdot4+0{,}5\cdot(-2)
=10+2-1=11.
$$

Ambos procedimientos coinciden porque usan el mismo modelo de referencia y pesos con suma uno. Las contribuciones ponderadas son $+2$ para A y $-1$ para B; el cambio neto es $+1$. El resultado 11 está entre los modelos finales 8 y 14, como corresponde a la combinación convexa.

No se aumenta automáticamente el peso de A por realizar 100 frente a 10 pasos. Los pasos no añaden necesariamente muestras distintas ni garantizan una contribución más beneficiosa para el objetivo global. Elevar además el peso puede amplificar un desplazamiento ya mayor. No se afirma que cualquier reponderación sea perjudicial: requiere justificación y validación.

**Procedencia:** repaso de los días 11–12 y de la formulación de FedAvg documentada en semana 2; no se atribuye este ejercicio a la nueva lectura del capítulo 2.

### Pregunta 8. Pregunta técnica sobre agregación segura

**Enunciado:** Supongamos que desarrollamos un algoritmo que necesita conocer la magnitud de la actualización individual de cada cliente para decidir cómo agregarla.

¿Qué limitación encontraríamos si utilizáramos un protocolo de agregación segura que solo permite al servidor conocer el resultado agregado?

**Respuesta correcta y razonamiento:** El servidor no tendría acceso directo a $\Delta_i$ y no podría calcular cada $\|\Delta_i\|$ mediante la inspección convencional. La suma no identifica en general las contribuciones individuales.

Por ejemplo, tanto $4+2-3=3$ como $1+1+1=3$. El agregado es el mismo y las magnitudes individuales son distintas. Con información auxiliar pueden existir deducciones adicionales, por lo que este ejemplo no es una prueba de seguridad; demuestra únicamente que el valor de la suma por sí solo no resuelve el problema general.

La estrategia descrita no sería directamente compatible con una funcionalidad que revela solo ese agregado. Habría que estudiar un rediseño, cálculo local de ciertas cantidades o un protocolo que evaluase las funciones adicionales apropiadas sin divulgación innecesaria.

No se concluye que toda agregación avanzada sea incompatible con criptografía. La limitación depende de la funcionalidad y de los supuestos concretos; tampoco se propone implementar esa extensión en los primeros experimentos.

**Localizador bibliográfico de la pregunta técnica:** Yang, §2.4.1, pp. 25–26, donde se describe agregación segura relacionada con Bonawitz et al. (2017); clave `2019YangFederated`. Bonawitz se cita indirectamente, sin atribuir una lectura directa. La aplicación a algoritmos que inspeccionan normas es razonamiento propio.

### Pregunta 9. Pregunta técnica sobre privacidad diferencial

**Enunciado:** ¿Qué pretende garantizar la privacidad diferencial?

¿Por qué introducir ruido en los gradientes puede afectar a la convergencia y a la calidad del modelo?

¿Añadir ruido arbitrario garantiza automáticamente privacidad diferencial?

**Respuesta correcta y formulación:** DP limita el cambio en la distribución de resultados al modificar una contribución protegida. Para un mecanismo aleatorio $M$, datasets vecinos $D,D'$ y todo conjunto medible de resultados $S$,

$$
\Pr[M(D)\in S]\leq
e^\varepsilon\Pr[M(D')\in S]+\delta.
$$

La probabilidad se toma sobre la aleatoriedad del mecanismo. La vecindad determina si se protege un registro o un cliente; $\varepsilon\geq0$ controla la relajación multiplicativa y $\delta\in[0,1)$ la aditiva. La condición debe cumplirse para todos los pares vecinos y eventos, no solo en un ejemplo. Esa $\delta$ no es la tolerancia de accuracy estudiada el día anterior.

El ruido puede alterar la dirección y magnitud de los pasos, variar la trayectoria y modificar su variabilidad, pérdida, accuracy o tiempo hasta una calidad común. Clipping también puede cambiar las contribuciones relativas. No se deduce una degradación concreta ni universal.

**No basta ruido arbitrario.** Se deben definir mecanismo, vecindad, sensibilidad y perturbación calibrada para los parámetros pretendidos, y contabilizar la composición de las garantías en un proceso iterativo. La forma ilustrativa $\widetilde\Delta_i=\Delta_i+z_i$ no demuestra por sí sola DP.

**Localizadores bibliográficos de la pregunta técnica:** Yang, §2.4.3, pp. 29–32; definición 2.2 y ecuación (2.3), p. 29; definición 2.3, p. 30; categorías de perturbación, p. 31; SGD privado y moments accountant, p. 32. Clave `2019YangFederated`.

### Pregunta 10. Pregunta técnica sobre diseño experimental

**Enunciado:** ¿Por qué sería metodológicamente conveniente no introducir inicialmente MPC, cifrado homomórfico ni privacidad diferencial en nuestros experimentos?

Relaciona tu respuesta con el aislamiento de variables, la heterogeneidad computacional, los costes temporales y la calidad del modelo.

**Respuesta correcta y razonamiento:** El objetivo principal es estudiar FL síncrono bajo heterogeneidad computacional y trabajo local desigual, atendiendo a cómo la agregación afecta a convergencia, calidad y eficiencia temporal.

MPC y HE pueden añadir cálculo, comunicación y coordinación. DP puede modificar actualizaciones mediante clipping y ruido. Si todo se introduce a la vez, un cambio de tiempo o calidad no puede atribuirse directamente al método de agregación: también pueden intervenir esos mecanismos y su interacción con los recursos de cada cliente.

Resulta por ello razonable **proponer** un escenario inicial controlado sin mecanismos adicionales de protección y declarar la simplificación. Excluirlos no permite afirmar una garantía formal de privacidad. La posible compatibilidad posterior sería una extensión que requeriría justificación, no una nueva obligación ni una selección definitiva.

La privacidad sigue siendo relevante para interpretar el sistema, pero no es necesario resolver simultáneamente todos sus problemas para delimitar el objeto inicial. La propuesta requiere validación metodológica y no se atribuye al tutor.

**Localizadores bibliográficos de la pregunta técnica:** Yang, §§2.4.1–2.4.3, pp. 21–32; clave `2019YangFederated`. Los costes y efectos potenciales sirven como fundamento conceptual; la decisión de aislar variables es una propuesta propia del TFG, no una conclusión literal de Yang.

## 9. Registro real de la evaluación personal

El usuario comunica que el estudiante decidió pasar directamente a documentación sin responder individualmente a la autoevaluación.

| Aspecto | Estado real comunicado |
|---|---|
| Preguntas propuestas | 10 |
| Respuestas de referencia documentadas | 10 |
| Preguntas respondidas individualmente por el estudiante | 0 |
| Calificación | No realizada |
| Dominio personal verificado mediante evaluación | No evaluado |

Las respuestas del apartado 8 son material de estudio, no respuestas observadas del estudiante. No se inventan calificaciones, errores conceptuales, comprensión declarada ni un resultado de aprendizaje individual. Tampoco se certifica que todas las lecturas personales estén completadas.

Las preguntas 8–10 satisfacen documentalmente la actividad de formular y resolver tres preguntas técnicas con localizadores. Ese **cumplimiento documental** se distingue de una verificación del aprendizaje personal, que no se ha realizado en esta jornada.

La omisión voluntaria de la autoevaluación no impide cerrar documentalmente la jornada, pero queda registrada como una limitación de la verificación del aprendizaje: no hay respuestas individuales que permitan valorar el dominio personal ni asignar una calificación.

## 10. Glosario técnico

Las definiciones se limitan al contexto de estudio. No sustituyen una especificación formal completa de un sistema de seguridad.

| Término | Definición y alcance |
|---|---|
| Privacy-Preserving Machine Learning | Estudio de aprendizaje que limita divulgación de información privada bajo garantías y supuestos definidos. |
| Secure ML | En la terminología de Yang estudiada aquí, énfasis en integridad y disponibilidad del aprendizaje; otros trabajos pueden usar un significado más amplio. |
| Privacidad | Protección relativa al acceso, tratamiento, divulgación e inferencia de información personal. |
| Confidencialidad | Restricción de revelación de información frente a partes no autorizadas. |
| Integridad | Preservación de datos, proceso y comportamiento previsto frente a alteraciones no autorizadas. |
| Disponibilidad | Posibilidad de utilizar el sistema y obtener sus servicios o resultados cuando se requieren bajo las condiciones previstas. |
| Modelo de amenaza | Descripción de lo protegido, capacidades y observaciones del adversario, y supuestos de la evaluación. |
| Reconstruction attack | Intento de recuperar muestras, características o información privada a partir de valores observables. |
| Model inversion attack | Inferencia de información sobre datos de entrenamiento mediante acceso al modelo; su frontera con reconstrucción depende de la taxonomía. |
| Membership-inference attack | Intento de decidir si una muestra perteneció al conjunto de entrenamiento. |
| Attribute-inference attack | Intento de deducir atributos privados o identificativos de registros o propietarios. |
| Model poisoning | Manipulación deliberada del proceso o las contribuciones para alterar el comportamiento del modelo. |
| Backdoor attack | Manipulación orientada a inducir un comportamiento bajo determinadas condiciones de activación; no equivale a todo poisoning. |
| White-box access | Acceso a elementos internos especificados del modelo o aprendizaje, como parámetros o gradientes. |
| Black-box access | Acceso mediante consultas y respuestas sin observar directamente los elementos internos correspondientes. |
| Honest-but-curious | Participante semi-honesto que sigue el protocolo e intenta obtener información adicional de lo que observa. |
| Adversario malicioso | Actor capaz de desviarse deliberadamente del protocolo. |
| Colusión | Cooperación de partes para combinar observaciones o capacidades, cuya tolerancia debe declararse. |
| Secure Multi-Party Computation | Cálculo conjunto de una función de entradas privadas limitando revelación más allá del resultado permitido bajo el modelo de seguridad. |
| Secret sharing | Representación distribuida de un secreto mediante fragmentos con reglas de reconstrucción y ocultación para conjuntos autorizados o no autorizados. |
| Secure Aggregation | Funcionalidad de agregación que evita acceso directo a contribuciones individuales bajo los supuestos del protocolo; no impide toda inferencia desde el resultado. |
| Homomorphic Encryption | Cifrado con operaciones sobre cifrados que corresponden a operaciones sobre mensajes al descifrar correctamente. |
| PHE | Familia homomórfica parcial, con una clase restringida de operaciones admitidas. |
| SHE | Familia homomórfica con evaluación limitada en complejidad o profundidad bajo su configuración. |
| FHE | Familia que permite evaluación de circuitos de profundidad arbitraria mediante mecanismos adecuados, sin implicar coste despreciable. |
| Differential Privacy | Garantía sobre distribuciones de salidas para datasets vecinos que satisface la desigualdad definida por $\varepsilon$ y $\delta$. |
| Datasets vecinos | Colecciones que difieren según la unidad y relación de contribución protegida fijadas. |
| Sensibilidad | Cota del cambio de una función entre datasets vecinos, para el dominio y norma considerados. |
| Presupuesto de privacidad | Parámetros y contabilización que describen la garantía del mecanismo o proceso compuesto; no es un presupuesto temporal. |
| Clipping | Limitación de una contribución, aquí por norma, a un umbral definido; no constituye por sí solo DP. |
| DP-SGD | Familia de procedimientos de SGD diseñados con control de contribuciones, ruido calibrado y contabilización de privacidad bajo supuestos especificados. |
| Moments accountant | Herramienta de análisis y contabilización de privacidad acumulada en mecanismos iterativos bajo sus supuestos. |
| Overhead computacional | Trabajo o coste adicional respecto a la operación base, cuya frontera de medición debe definirse. |
| Aislamiento de variables | Control de factores para atribuir con mayor claridad los efectos a la variable estudiada. |
| Factor de confusión | Factor cuya variación asociada a la comparación dificulta atribuir el resultado al efecto de interés. |

## 11. Implicaciones científicas y cuestiones abiertas

Los conocimientos documentados permiten separar cuatro planos: dónde permanecen los datos, qué información revela el protocolo, si los participantes lo cumplen y qué objetivo optimiza la agregación. Ninguno se deduce automáticamente de los otros.

Mantener datos distribuidos no garantiza privacidad. Tener menos recursos o realizar menos pasos permitidos no prueba conducta maliciosa. La agregación segura puede restringir las observaciones individuales disponibles para un agregador, mientras MPC y HE pueden añadir costes de sistema. DP, si se diseña correctamente, limita inferencias mediante una garantía distinta y puede modificar la dinámica del aprendizaje.

Para el TFG, estos planos justifican declarar explícitamente el escenario experimental y aislar variables. No demuestran mejoras, no sustituyen el estado del arte y no convierten las técnicas de protección en una implementación necesaria. Se mantienen abiertas:

1. ¿Qué información individual necesitan los posibles métodos de agregación candidatos?
2. ¿Podrían ser compatibles con agregación segura, y con qué funcionalidad?
3. ¿Cómo distinguir los costes propios del entrenamiento de otros costes del sistema?
4. ¿Cómo afecta la heterogeneidad computacional al tiempo total hasta una calidad común?
5. ¿Qué supuestos de seguridad y privacidad deben declararse en la memoria?
6. ¿Qué aspectos podrían considerarse extensiones futuras si estuvieran justificados?

Son cuestiones de interpretación y posibles extensiones, no nuevas líneas obligatorias. El problema central sigue siendo el entrenamiento federado síncrono bajo heterogeneidad computacional y trabajo local desigual, con atención a agregación, calidad, convergencia y eficiencia temporal.

## 12. Seguimiento documental del proyecto

- El repositorio parte limpio en `cc36221a501b63e517d12f42ddd5bb6f4e06baaa`, cierre del día 12, coincidente con la referencia facilitada.
- Se crea este apunte y se actualiza únicamente la [memoria de continuidad](../../../MEMORIA_PROYECTO_TFG.md) para localizarlo, registrar el estado real de evaluación y mantener visibles sus límites.
- Se revisan [scope.md](../../scope.md), [decisions.md](../../decisions.md) y [questions.md](../../questions.md). Se mantienen sin cambios: el alcance y las cuestiones vigentes no requieren duplicar aquí el contenido completo del capítulo ni aprobar las propuestas nuevas.
- Se mantiene el seguimiento con el tutor previsto para el **07/12/2026**. No se registra una comunicación, respuesta o aprobación no documentada.
- La configuración de Serena ya fue incorporada mediante `416860f`. No se modifica ni se revierte, y no se prepara ningún archivo suyo en esta jornada.
- No se implementan ataques, algoritmos de aprendizaje ni mecanismos criptográficos; no se ejecutan experimentos ni se instalan herramientas. Los cálculos de ejemplos son verificaciones aritméticas de material didáctico.
- No se seleccionan algoritmos, modelos, datasets ni frameworks. La exclusión inicial propuesta de ataques y mecanismos adicionales sigue pendiente de validación metodológica, sin cambiar el alcance científico.
- No se adelanta el día 14. En la preparación inicial se conservaron los dos archivos sin preparar para commit. La instrucción posterior de cierre autoriza versionar selectivamente este apunte y la memoria de continuidad tras validar y revisar el índice, y ejecutar `git push origin main` sin forzar ni reescribir el historial. El hash y el resultado se verifican en Git y en el informe de cierre.

## 13. Referencias y límites bibliográficos

Se conservan los metadatos de [references.bib](../../../references/references.bib), sin añadir entradas ni modificar la matriz de literatura.

1. Yang, Q., Liu, Y., Cheng, Y., Kang, Y., Chen, T. y Yu, H. (2019). *Federated Learning*. Morgan & Claypool Publishers. DOI: [10.2200/S00960ED2V01Y201910AIM043](https://doi.org/10.2200/S00960ED2V01Y201910AIM043). ISBN electrónico: 9781681736983. Clave: `2019YangFederated`. Fuente principal: capítulo 2, pp. impresas 17–32, PDF 37–52, con localizadores de la tabla de §1.1. Comprobación de originales mediante ChatGPT según la información del usuario, no inspección directa de Codex.
2. Luzón, M. V., Rodríguez-Barroso, N., Argente-Garrido, A., Jiménez-López, D., Moyano, J. M., Del Ser, J., Ding, W. y Herrera, F. (2024). *A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends*. IEEE/CAA Journal of Automatica Sinica, 11(4), 824–850. DOI: [10.1109/JAS.2024.124215](https://doi.org/10.1109/JAS.2024.124215). Clave: `luzonTutorialFederatedLearning2024`. Continuidad conceptual sobre privacidad, §III-D, pp. 828–829, recuperada de jornadas anteriores; no se registra una nueva lectura.
3. McMahan, B., Moore, E., Ramage, D., Hampson, S. y Agüera y Arcas, B. (2017). *Communication-Efficient Learning of Deep Networks from Decentralized Data*. AISTATS, PMLR 54, 1273–1282. [Publicación original](https://proceedings.mlr.press/v54/mcmahan17a.html). arXiv: 1602.05629. Clave: `pmlr-v54-mcmahan17a`. Referencia de continuidad de FedAvg, con formulación recuperada de la semana 2 y los días 11–12, no nueva lectura detallada.

**Referencia indirecta:** Bonawitz et al. (2017), mencionado por Yang en pp. 25–26 al describir agregación segura. No se atribuye lectura directa, no se inventan DOI ni datos bibliográficos adicionales y no se crea una entrada BibTeX.

Las formulaciones de sensibilidad, clipping, agregación y tiempos que se explicitan con notación propia se identifican como desarrollos didácticos. El registro no certifica por sí solo la finalización de todas las lecturas personales.

## 14. Validación documental de la sesión

- Comprobadas diez preguntas con diez respuestas completas y los 35 términos del glosario. Las preguntas técnicas 8–10 contienen sus localizadores de Yang y distinguen la aplicación propia al TFG.
- Recalculados con aritmética exacta los pesos y las dos formas de FedAvg, las contribuciones ponderadas, la media salarial, la cancelación simbólica y numérica de máscaras y la tabla temporal. El paso de 20 a 36 s es un incremento del 80 %; en ese ejemplo C sigue siendo el cuello de botella.
- Revisados la desigualdad de DP, sus símbolos, cuantificadores, vecindad y distinción entre parámetros de privacidad y tolerancia de rendimiento. No se afirma haber demostrado una garantía para un mecanismo implementado ni que el ejemplo de máscaras sea un protocolo seguro.
- Revisados estructuralmente los dos diagramas Mermaid y los delimitadores, grupos y entornos LaTeX; sin renderización ni compilación efectiva.
- Comprobados enlaces internos y tres claves bibliográficas existentes. Bonawitz et al. (2017) permanece como referencia indirecta a través de Yang. No se modifican BibTeX ni matriz de literatura.
- Registro personal comprobado: diez soluciones de referencia, cero respuestas individuales, calificación no realizada y dominio no evaluado. No se deriva una nota del cumplimiento documental.
- En la preparación inicial se ejecutaron `git status` y `git diff --check`, con comprobación separada del archivo nuevo, y se conservaron índice y HEAD. El cierre exige volver a validar, incluir únicamente los dos archivos de la jornada y revisar el índice antes del commit. Se comprueban el remoto y la sincronización final sin forzar; Serena permanece intacto.
