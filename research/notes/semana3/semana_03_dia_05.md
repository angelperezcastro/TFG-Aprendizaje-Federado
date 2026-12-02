# Semana 3 — Día 5: Escenario científico preliminar y auditoría de fundamentos

**Fase:** Cierre de fundamentos teóricos\
**Fecha planificada:** 11/12/2026\
**Fecha real de realización:** 02/12/2026\
**Jornada:** 15 de 121 previstas; semana 3, día de trabajo 5\
**Dedicación planificada:** 3 horas; no es un registro de horas reales\
**Referencia Git de partida:** `eae7dfda7b2a9e591f9cdd8bb8dc4be5587c3c7f`\
**Estado:** escenario y diseño preliminares, sin validación científica del tutor. Día 15, semana 3 y fase inicial de fundamentos cerrados documentalmente tras auditoría satisfactoria y la instrucción expresa de cierre del usuario. Versionado autorizado tras validar y revisar el índice; publicación y sincronización se verifican en Git y en el informe de cierre. Sin implementación ni experimentos.

## 1. Objetivo, fuentes y procedencia

La jornada reúne los fundamentos para definir servidor, clientes, recursos, trabajo local y agregación; formaliza el compromiso entre calidad y tiempo y revisa la continuidad de las tres semanas. Su resultado es documental: no demuestra dominio personal, una mejora experimental ni una contribución original.

### 1.1. Fuentes recuperadas

| Fuente existente | Localizadores previamente documentados | Uso |
|---|---|---|
| Yang et al. (2019), `2019YangFederated` | Cap. 1, §1.1, pp. 1–2 y §1.2, pp. 3–10 | Motivación, definición y categorías, recuperadas de días 11–12 |
| Yang, misma clave | Cap. 2, pp. 17–32 | Privacidad y seguridad, recuperadas del día 13 |
| Yang, misma clave | Ec. (4.1), p. 49; §4.2.3, pp. 54–55 | HFL y evaluación distribuida |
| Yang, misma clave | Ecs. (4.2)–(4.3), pp. 56–57 | Objetivos de suma finita, local y global |
| Yang, misma clave | Ec. (4.4), p. 58; alg. 4.1, p. 59; ecs. (4.5)–(4.6) y pasos locales, p. 60 | Gradientes, entrenamiento local y FedAvg |
| Yang, misma clave | §4.4.2, p. 64; §4.5, pp. 64–65 | Recursos, selección y compromiso error-tiempo; AdaComm como referencia indirecta |
| Luzón et al. (2024), `luzonTutorialFederatedLearning2024` | §II, pp. 825–826; §III-A, pp. 826–827; §III-D, pp. 828–829 | Fundamentos, coordinación y límites de privacidad |
| Luzón, misma clave | §V, pp. 831–833; apartado c), *Aggregation Strategy*, p. 832 | Diseño y evaluación de escenarios, recuperados de las notas previas |

Los localizadores proceden de los apuntes y de las comprobaciones del PDF original **realizadas mediante ChatGPT según el usuario**. Codex no dispone de esos PDF en el repositorio ni afirma una nueva inspección directa. En la copia indicada de Yang, las páginas PDF son las impresas más 20: capítulo 4, pp. impresas 49–67, PDF 69–87. Se reutilizan [references.bib](../../../references/references.bib) y la trazabilidad de los [días 11](semana_03_dia_01.md), [12](semana_03_dia_02.md), [13](semana_03_dia_03.md) y [14](semana_03_dia_04.md), sin nuevas búsquedas ni citas textuales.

### 1.2. Cómo interpretar la evidencia

| Tipo | Qué contiene | Qué no acredita |
|---|---|---|
| Literatura recuperada | Definición HFL, objetivos y fundamentos de FedAvg | Nueva revisión directa de originales |
| Repaso | SGD, diferencias de parámetros, deriva y tiempo de semanas anteriores | Finalización de todas las lecturas personales |
| Elaboración matemática propia | Coeficientes efectivos, supuestos y modelo temporal operativo | Teoría original de FedNova ni originalidad del TFG |
| Ejemplo sintético | Operaciones con velocidades, pasos, tiempos y puntos de Pareto | Experimentos, mediciones o resultados predictivos reales |
| Hipótesis preliminar | Afirmaciones de trabajo y mecanismos a contrastar | Efectos demostrados o contribución seleccionada |
| Propuesta experimental | Controles, presupuestos y métricas candidatas | Protocolo congelado o aprobación del tutor |
| Decisión pendiente | Algoritmos, datos, modelos, framework y contribución | Elección definitiva por figurar en un documento |
| Cuestión abierta | Incertidumbres conservadas para literatura y tutor | Respuestas científicas obtenidas artificialmente |

No se registran FedAvg, FedProx ni FedNova como publicaciones originales revisadas en profundidad. Se conserva la **consulta parcial previa de FedAvg y la lectura introductoria de FedNova y SCAFFOLD** que sí constan en semana 2; no se borran esos antecedentes ni se equiparan a revisión completa.

## 2. Sistema federado y delimitación preliminar

Sea $\mathcal C=\{1,\ldots,N\}$, $N\ge1$, el conjunto de clientes. El servidor conserva $w^t\in\mathbb R^d$, distribuye una versión común, recibe contribuciones y coordina una agregación centralizada. Cada cliente $i$ conserva $D_i$, tamaño $n_i>0$, velocidad efectiva $s_i>0$, modelo $w_i^{t,k}$ y trabajo completado $\tau_i^t\in\mathbb Z_{\ge0}$; envía $\Delta_i^t$ u otra información requerida por el método.

Se distinguen $V_t$ (disponibles), $L_t\subseteq V_t$ (seleccionados), $H_t\subseteq L_t$ (completados) y $S_t\subseteq H_t$ (efectivamente agregados). Estas inclusiones describen el protocolo simplificado sin contribuciones no solicitadas. Sea $W_t$ el conjunto cuyas respuestas o plazos determinan la espera. $W_t$ puede diferir de $S_t$ si un timeout de un cliente finalmente excluido retrasa la ronda. La propuesta inicial simplifica a $V_t=L_t=H_t=S_t=W_t=\mathcal C$, sin abandonos; no es una política aprobada.

```mermaid
flowchart TD
    S["Servidor: modelo global w en ronda t"] --> D["Seleccion y distribucion del modelo comun"]
    DA["Dataset local A"] --> A["Cliente A: velocidad s_A, entrenamiento local"]
    DB["Dataset local B"] --> B["Cliente B: velocidad s_B, entrenamiento local"]
    DC["Dataset local C"] --> C["Cliente C: velocidad s_C, entrenamiento local"]
    D --> A
    D --> B
    D --> C
    A --> UA["Subida de actualizacion A y metadatos declarados"]
    B --> UB["Subida de actualizacion B y metadatos declarados"]
    C --> UC["Subida de actualizacion C y metadatos declarados"]
    UA --> W["Barrera sincrona: esperar respuestas o plazos requeridos"]
    UB --> W
    UC --> W
    W --> G["Servidor: aceptar S_t y agregar"]
    G --> N["Nuevo modelo global w en ronda t mas uno"]
    N --> E["Evaluacion y registro; comprobar parada"]
    E -.-> S
```

Las capacidades pueden ser diferentes; los tres clientes dibujados son ilustrativos, no el número definitivo. El diagrama no representa software implementado.

| Característica | Escenario preliminar |
|---|---|
| Tipo de FL | Horizontal: espacios de características y etiquetas compatibles, muestras diferentes |
| Arquitectura / coordinación | Cliente-servidor / síncrona |
| Modelo / datos | Modelo global compartido / datasets conservados localmente |
| Clientes / agregación | Recursos potencialmente diferentes / agregación centralizada |
| Participantes maliciosos | No considerados inicialmente, como propuesta de aislamiento |
| Privacidad criptográfica adicional | No considerada inicialmente |
| Privacidad diferencial | Fuera del alcance experimental inicial |
| Heterogeneidad estadística | Factor secundario para interacción y robustez |
| Desbalance del volumen | Factor adicional controlable |

Excluir protección adicional **no otorga garantías formales de privacidad**. HFL no implica IID, igualdad de tamaños ni identificadores disjuntos: $X_i=X_j$, $Y_i=Y_j$, $I_i\ne I_j$ no obliga a $I_i\cap I_j=\varnothing$. Se mantiene el tema científico existente, sin convertir sus detalles metodológicos en aprobaciones del tutor.

## 3. Datos y objetivos local y global

Se considera aprendizaje supervisado con

$$
D_i=\{(x_{ij},y_{ij})\}_{j=1}^{n_i},\qquad
n=\sum_{i=1}^{N}n_i.
$$

$x_{ij}$ contiene características, $y_{ij}$ la etiqueta y $\ell(w;x_{ij},y_{ij})$ la pérdida individual del modelo parametrizado por $w$. El total cuenta contribuciones de entrenamiento; si hay duplicados o solapamientos, debe declararse si se conservan multiplicidades o se corrigen. El número $m_i$ de observaciones de evaluación es distinto de $n_i$.

$$
F_i(w)=\frac1{n_i}\sum_{j=1}^{n_i}\ell(w;x_{ij},y_{ij}),\quad
p_i=\frac{n_i}{n},\quad
F(w)=\sum_{i=1}^{N}p_iF_i(w).
$$

La cancelación de $n_i$ muestra que $F(w)=\frac1n\sum_i\sum_j\ell(w;x_{ij},y_{ij})$. Si cada índice identifica una observación única, es el promedio sobre todas las muestras; con repeticiones es el objetivo con esas multiplicidades. Se relaciona con Yang, ecs. (4.2)–(4.3), pp. 56–57: el libro usa $f(w)$ para el global y aquí se conserva $F(w)$.

El problema de aprendizaje es $\min_w F(w)$. Cuando exista un minimizador, $w^*\in\operatorname{argmin}_wF(w)$. No se presupone existencia o unicidad general, ni que una accuracy alta equivalga exactamente a minimizar la pérdida de entrenamiento. Con diferenciabilidad y pesos constantes, $\nabla F(w)=\sum_i p_i\nabla F_i(w)$ es una identidad algebraica independiente de IID; no garantiza insesgadez de cualquier estimador con participación parcial.

| Factor | Escenario de control candidato | Escenario heterogéneo |
|---|---|---|
| Distribución estadística | IID | Non-IID |
| Volumen de datos | Igual $n_i$ | Diferentes $n_i$ |
| Capacidad computacional | Velocidades iguales | Velocidades diferentes |
| Trabajo local | Iguales pasos | Diferentes pasos |
| Comunicación | Costes homogéneos | Costes diferentes |

Son dimensiones separables, aunque en un sistema real puedan correlacionarse. Se propone comenzar con volumen igual y partición IID para reducir factores de confusión. IID no hace idénticos los objetivos empíricos finitos: pueden diferir por las muestras disponibles y por ruido estocástico. No se escogen dataset, arquitectura neuronal, número de clientes, partición ni parámetros non-IID definitivos.

## 4. Capacidad computacional y formas de representarla

### 4.1. Velocidad efectiva e indicadores descriptivos

$s_i>0$ se mide en **pasos de optimización por segundo** bajo condiciones declaradas: modelo, tamaño de lote, optimizador, memoria, dispositivo y carga de ejecución. No equivale a frecuencia del procesador, núcleos, potencia eléctrica o FLOPS teóricos. Dos pasos de distinto coste no son unidades físicas de trabajo idénticas. El modelo inicial mantiene $s_i$ constante dentro de cada escenario; su variación temporal sería una extensión pendiente.

Como descriptor propuesto del proyecto,

$$
H_s=\frac{\max_i s_i}{\min_i s_i}\ge1.
$$

La positividad garantiza el cociente. $H_s=1$ si y solo si todas las velocidades coinciden. Para $(20,10,5)$ pasos/s, $H_s=20/5=4$. En el modelo continuo, el más rápido realiza cuatro veces los pasos del más lento en igual intervalo; con pasos enteros se aplica el redondeo de la política y esa razón puede no ser exactamente cuatro en intervalos arbitrarios.

El descriptor solo usa extremos: no dice cuántos clientes son lentos, cómo se distribuyen los intermedios, cuál es la escala absoluta, ni cómo cambia el sistema con el tiempo; es sensible a atípicos. No se adopta como métrica definitiva de una publicación.

Una alternativa candidata es

$$
\bar s=\frac1N\sum_i s_i,\qquad
\sigma_s=\sqrt{\frac1N\sum_i(s_i-\bar s)^2},\qquad
CV_s=\frac{\sigma_s}{\bar s}.
$$

Se usa desviación **poblacional**, divisor $N$, pues se describe el conjunto de clientes del escenario, no una estimación con corrección muestral. Para $(20,10,5)$, $\bar s=35/3$, $\sigma_s=\sqrt{350}/3$ y $CV_s=\sqrt{350}/35\approx0{,}534522$. Ni ese coeficiente ni $H_s$ caracterizan por sí solos comunicación o costes de modelos distintos. Su selección definitiva sigue pendiente.

### 4.2. Simulación, emulación y hardware físico

| Enfoque | Complejidad y coste | Reproducibilidad y control | Realismo y escalabilidad | Límites |
|---|---|---|---|---|
| Simulación analítica con velocidades virtuales | Bajo coste relativo; requiere definir modelo temporal | Alta capacidad de repetir parámetros y separar factores | Facilita muchos clientes lógicos; realismo condicionado al modelo | Supuestos no calibrados pueden distorsionar conclusiones |
| Emulación con recursos limitados o retardos | Mayor configuración y coste real de ejecución | Control posible, afectado por carga y planificador | Reproduce algunos retardos o restricciones; limitada por el equipo | Dormir un proceso no reproduce todos los efectos del hardware |
| Hardware físicamente heterogéneo | Mayor coste operativo y complejidad | Más difícil controlar entorno y repetir exactamente | Evidencia física del despliegue concreto; escalar requiere recursos | Dispositivos, red y carga pueden introducir factores de confusión |

Se recomienda **provisionalmente** comenzar por simulación controlada por coste y reproducibilidad, con calibración o sensibilidad explícitas; no se ha escogido framework ni implementado simulador. El tiempo de pared real es el transcurrido; el tiempo de CPU contabiliza uso del procesador; el tiempo de ejecución del simulador es una medición de ese programa; el tiempo virtual es un cálculo del modelo y solo puede interpretarse como estimación de un sistema federado bajo sus supuestos. Ejecutar clientes secuencialmente en un PC no mide el máximo de tiempos de clientes paralelos. Ningún tiempo simulado se presenta como medición de hardware distribuido.

## 5. Políticas de asignación de trabajo local

### 5.1. Pasos fijos y presupuesto temporal

**Política A, pasos fijos:** $\tau_i^t=\tau$ para todos los requeridos que completan, de modo que $T_{\mathrm{train},i}^t=\tau/s_i$. Se igualan pasos, no tiempos; el cliente lento puede determinar la barrera y los rápidos esperan.

**Política B, presupuesto de entrenamiento $B_t\ge0$:**

$$
\tau_i^t=\lfloor s_iB_t\rfloor,\qquad
T_{\mathrm{train},i}^t=\frac{\tau_i^t}{s_i}\le B_t.
$$

El suelo impide iniciar un paso que no cabe en el presupuesto idealizado. Si los productos no son enteros, $0\le B_t-T_{\mathrm{train},i}^t<1/s_i$. La regla supone coste constante y un paso indivisible; no reproduce automáticamente mediciones de ejecución. El plazo corresponde al entrenamiento, no a toda la ronda. Agregar al acabar todos los requeridos utiliza el máximo de sus tiempos efectivos; esperar deliberadamente hasta $B_t$ puede añadir tiempo residual. Con $s_iB_t<1$ se completan cero pasos y $\Delta_i^t=0$ para SGD; cualquier método que divida por $\tau_i^t$ necesitará una política explícita para ese caso.

### 5.2. Ejemplo sintético con velocidades 20, 10 y 5 pasos/s

Sin comunicación ni servidor, en paralelo y con participación completa:

| Cliente | Velocidad | Pasos fijos | Tiempo fijo | Espera hasta 20 s | Pasos con $B_t=10$ s | Tiempo con presupuesto |
|---|---:|---:|---:|---:|---:|---:|
| A | 20 | 100 | 5 s | 15 s | 200 | 10 s |
| B | 10 | 100 | 10 s | 10 s | 100 | 10 s |
| C | 5 | 100 | 20 s | 0 s | 50 | 10 s |

El trabajo fijo suma 300 pasos, la duración idealizada es 20 s y la espera total 25 segundos-cliente. Con presupuesto suma 350 pasos, dura 10 s y la espera idealizada es cero. La reducción de ronda es $(20-10)/20=50\,\%$ y el aumento de pasos $(350-300)/300=1/6\approx16{,}67\,\%$. La segunda política cambia **también** el trabajo, por lo que esta comparación no aísla un único factor ni demuestra mejor aprendizaje o menor tiempo hasta calidad.

```mermaid
flowchart LR
    P["Velocidades: 20, 10 y 5 pasos por segundo"] --> F["Politica A: 100 pasos cada uno"]
    P --> B["Politica B: 10 segundos de entrenamiento"]
    F --> TF["Tiempos: 5, 10 y 20 segundos"]
    TF --> RF["Barrera: 20 segundos; total 300 pasos"]
    B --> TB["Pasos: 200, 100 y 50; tiempos 10 segundos"]
    TB --> RB["Barrera: 10 segundos; total 350 pasos"]
```

Las letras A/B de políticas son locales a este apunte; las notas anteriores a veces emplean el orden inverso. Se identifican por nombre y ecuación, no por una letra aislada.

## 6. Entrenamiento local: identidad telescópica

En la ronda $t$, el cliente $i$ inicia en $w_i^{t,0}=w^t$ y para $k=0,\ldots,\tau_i^t-1$ ejecuta, en el supuesto didáctico de SGD sin momentum,

$$
w_i^{t,k+1}=w_i^{t,k}-\eta g_i^{t,k}.
$$

$\eta>0$ es la tasa constante y común en esta derivación; $g_i^{t,k}$ es el gradiente exacto local o su estimador en el modelo local actual. Un estimador no es automáticamente insesgado: depende del muestreo. El modelo final es $w_i^{t,\tau_i^t}$ y

$$
\begin{aligned}
\Delta_i^t&=w_i^{t,\tau_i^t}-w^t\\
&=(w_i^{t,1}-w_i^{t,0})+\cdots+(w_i^{t,\tau_i^t}-w_i^{t,\tau_i^t-1})\\
&=\sum_{k=0}^{\tau_i^t-1}(w_i^{t,k+1}-w_i^{t,k})
=-\eta\sum_{k=0}^{\tau_i^t-1}g_i^{t,k}.
\end{aligned}
$$

Se cancelan todos los estados intermedios. Para cero pasos la suma es vacía y el modelo no cambia. Con tasas variables cada tasa permanece dentro de la suma; con momentum, Adam u otros métodos hay que introducir sus estados y reglas. Esto **no selecciona** el optimizador del experimento futuro.

## 7. Agregación genérica y caso particular de FedAvg

### 7.1. Regla genérica

$$
w^{t+1}=w^t+\mathcal A_t,\qquad
\mathcal A_t=\mathcal A\!\left(\{(\Delta_i^t,n_i,\tau_i^t):i\in S_t\};\ \text{estado e información adicionales}\right).
$$

La expresión distingue la salida global de las entradas disponibles; no afirma que todos los métodos se describan completamente con esas tres variables. Un método puede mantener memoria, usar tasas, estimadores u otros metadatos. FedProx, como candidato, no es simplemente un agregador: modifica el objetivo local mediante un término proximal; FedNova también requiere revisar su formulación completa. No se implementa ni selecciona ninguno.

### 7.2. Pesos explícitos y equivalencia de formulaciones

Con $S_t\ne\varnothing$ y tamaños positivos,

$$
p_i^t=\frac{n_i}{\sum_{j\in S_t}n_j},\qquad
\sum_{i\in S_t}p_i^t=1,\qquad
\mathcal A_{\mathrm{FedAvg},t}=\sum_{i\in S_t}p_i^t\Delta_i^t.
$$

La suma de pesos es el total de muestras agregadas dividido por sí mismo. La normalización construye una media de participantes, pero no garantiza representar sin sesgo al objetivo de todos. Con participación completa $p_i^t=p_i=n_i/n$.

$$
\begin{aligned}
\sum_{i\in S_t}p_i^tw_i^{t,\tau_i^t}
&=\sum_{i\in S_t}p_i^t(w^t+\Delta_i^t)\\
&=w^t\sum_{i\in S_t}p_i^t+\sum_{i\in S_t}p_i^t\Delta_i^t
=w^t+\sum_{i\in S_t}p_i^t\Delta_i^t.
\end{aligned}
$$

La identidad exige inicio común y suma uno. Sustituyendo SGD,

$$
w^{t+1}=w^t-\eta\sum_{i\in S_t}p_i^t\sum_{k=0}^{\tau_i^t-1}g_i^{t,k}.
$$

El efecto depende de pesos, número de pasos, módulos y direcciones de gradientes, objetivos y trayectorias. La contribución es un vector $p_i^t\Delta_i^t$, no una cantidad de pasos. Para **un único paso común**, $\sum_i p_i(w^t-\eta g_i)=w^t-\eta\sum_i p_i g_i$: FedAvg y FedSGD coinciden si emplean la misma tasa, pesos y realizaciones de gradientes, sin exigir IID. Con varios pasos locales generalmente no reproducen una secuencia global sincronizada.

## 8. Coeficientes efectivos y objetivo aproximado de una ronda

### 8.1. Cambio explícito de notación, sin reescribir el historial

En los días 12–14, $q_i^t$ denota el peso explícito de participantes. **Hoy ese peso se llama $p_i^t$ y $q_i^t$ se reserva al coeficiente efectivo solicitado.** Así, $q_{i,\mathrm{anterior}}^t\equiv p_i^t$ y $\alpha_{i,\mathrm{semana\ 2}}^t\equiv q_i^t$ en la aproximación correspondiente. Los pesos globales siguen siendo $p_i$. La distinción evita leer erróneamente una ecuación histórica con el significado de hoy.

### 8.2. Supuestos y derivación propia

Si los parámetros locales se desplazan poco, los gradientes varían poco y el ruido estocástico es suficientemente pequeño o se trata de forma apropiada,

$$
g_i^{t,k}\approx\nabla F_i(w^t),\quad
\Delta_i^t\approx-\eta\tau_i^t\nabla F_i(w^t),\quad
w^{t+1}\approx w^t-\eta\sum_{i\in S_t}p_i^t\tau_i^t\nabla F_i(w^t).
$$

Para precisar el error, $r_i^{t,k}=g_i^{t,k}-\nabla F_i(w^t)$ da exactamente

$$
\Delta_i^t=-\eta\tau_i^t\nabla F_i(w^t)-\eta\sum_k r_i^{t,k}.
$$

Se omite el segundo término al aproximar. Con gradientes exactos y gradiente local $L_i$-Lipschitz, $\|r_i^{t,k}\|\le L_i\|w_i^{t,k}-w^t\|$. Con SGD añade también error estocástico. Muchos pasos pueden acumular error aunque la tasa sea pequeña. Los gradientes pueden cambiar de dirección o cancelarse: más pasos no implica necesariamente una norma mayor, mejor dirección ni mayor accuracy.

Defínase el trabajo medio ponderado

$$
\bar\tau^t=\sum_{i\in S_t}p_i^t\tau_i^t.
$$

Si $\bar\tau^t>0$,

$$
q_i^t=\frac{p_i^t\tau_i^t}{\bar\tau^t},\qquad
\sum_{i\in S_t}q_i^t
=\frac{\sum_{i\in S_t}p_i^t\tau_i^t}{\bar\tau^t}=1,
$$

$$
w^{t+1}\approx w^t-\eta\bar\tau^t\sum_{i\in S_t}q_i^t\nabla F_i(w^t).
$$

$\eta\bar\tau^t$ escala el paso aproximado; $p_i^t$ es el peso explícito de FedAvg; $q_i^t$ repondera las funciones locales **bajo la aproximación**. Si todos realizan cero pasos, $\bar\tau^t=0$ y no se define $q_i^t$ mediante división. Si solo algunos hacen cero, su coeficiente efectivo es cero siempre que el promedio sea positivo.

### 8.3. Objetivo de ronda y límites de la interpretación

Tratando los coeficientes obtenidos en la ronda como constantes respecto a $w$,

$$
\widetilde F_t(w)=\sum_{i\in S_t}q_i^tF_i(w),\quad
\nabla\widetilde F_t(w)=\sum_{i\in S_t}q_i^t\nabla F_i(w),\quad
w^{t+1}\approx w^t-\eta\bar\tau^t\nabla\widetilde F_t(w^t).
$$

No se infiere un único objetivo fijo para todo el entrenamiento: participación, recursos y presupuestos pueden cambiar. Si se pretendiera definir $q_i(w)$ como función diferenciable del modelo, la derivada de $\sum_iq_i(w)F_i(w)$ incluiría también $\sum_iF_i(w)\nabla q_i(w)$; congelar los coeficientes de una ronda es otra construcción. Con suelo o selección la dependencia puede incluso no ser diferenciable.

El objetivo deseado sigue siendo $F=\sum_i p_iF_i$. Diferentes coeficientes no implican necesariamente diferentes minimizadores: si todos los $F_i$ coinciden, sus combinaciones normalizadas coinciden. Incluso con coeficientes iguales, la aproximación no elimina deriva de trayectorias finitas. Esta elaboración ayuda a comprender la motivación de inconsistencia del objetivo; **no reproduce los teoremas originales de FedNova ni propone una normalización novedosa**.

### 8.4. Ejemplos resueltos y trabajo uniforme

| Cliente | Peso explícito | Pasos | Producto $p_i\tau_i$ | Coeficiente efectivo aproximado |
|---|---:|---:|---:|---:|
| A | 0,5 | 100 | 50 | $50/55=10/11\approx90{,}91\,\%$ |
| B | 0,5 | 10 | 5 | $5/55=1/11\approx9{,}09\,\%$ |

$\bar\tau=55$ y $10/11+1/11=1$. Los pesos explícitos siguen siendo 50 % cada uno. Los otros porcentajes no son mediciones exactas de influencia real ni responsabilidad sobre accuracy: no incorporan por sí solos módulo o dirección del gradiente. Para 80 y 20 pasos, $\bar\tau=50$ y los coeficientes son 0,8 y 0,2, también con pesos explícitos 0,5.

Si todos los agregados hacen $\tau>0$ pasos, $\bar\tau=\sum_i p_i^t\tau=\tau$ y $q_i^t=p_i^t\tau/\tau=p_i^t$. Desaparece la reponderación asociada exclusivamente al trabajo desigual **en esta aproximación**; no se demuestra ausencia de toda deriva ni convergencia global.

Queda para la revisión directa de FedNova comprobar supuestos, normalización, separación de dirección y escala, estados de optimizadores y garantías concretas. El [día 14, §9](semana_03_dia_04.md) ya demuestra sintéticamente que diez pasos frente a uno, con pesos iguales, pueden desplazar de 5 a 5,82698233985 y elevar la pérdida de 4,5 a aproximadamente 4,8419498952. No es una prueba universal ni un experimento.

## 9. Modelo temporal y tiempo acumulado

### 9.1. Ruta local y barrera

$$
T_{\mathrm{train},i}^t=\frac{\tau_i^t}{s_i},\qquad
T_i^t=T_{\mathrm{download},i}^t+T_{\mathrm{train},i}^t+T_{\mathrm{upload},i}^t.
$$

Los cocientes tienen unidades segundos. Preparación de datos, inicialización, serialización, protección, coordinación o espera interna podrían requerir componentes adicionales, sin contarlos dos veces. El modelo inicial no los incorpora necesariamente.

Con ejecución paralela entre clientes, rutas locales secuenciales, inicios comparables, servidor posterior no solapado, ausencia de congestión o serialización no modelada y barrera determinada por recibidos requeridos,

$$
T_{\mathrm{round}}^t\approx\max_{i\in S_t}T_i^t+T_{\mathrm{server}}^t.
$$

Si $W_t\ne S_t$, deben modelarse las respuestas o timeouts que realmente hacen esperar: no basta con el máximo de los finalmente agregados. Si se fuerza una barrera al final de $B_t$, también se incluye el residual del plazo. La fórmula no es universal para cualquier red, protección criptográfica o despliegue.

### 9.2. Indexación y componentes incluidos

$$
T_{\mathrm{total}}(R)=\sum_{t=0}^{R-1}T_{\mathrm{round}}^t,\qquad T_{\mathrm{total}}(0)=0.
$$

$w^R$ se obtiene tras **R rondas completadas**: la ronda $t$ produce $w^{t+1}$. Queda disponible al acabar el coste acumulado de esas rondas, bajo la definición anterior. Inicialización, evaluación y registro se incluyen en las rondas o se añaden separadamente de forma declarada; no deben desaparecer al comparar métodos ni duplicarse. Tiempo local, duración de ronda y tiempo acumulado son magnitudes diferentes; tiempo virtual y tiempo medido también.

### 9.3. Ejemplos sintéticos

| Método | Rondas hasta el mismo objetivo | Segundos por ronda | Total | Minutos |
|---|---:|---:|---:|---:|
| A | 100 | 30 | 3000 s | 50 |
| B | 150 | 15 | 2250 s | 37,5 |
| C | 250 | 15 | 3750 s | 62,5 |

Respecto a A, B reduce $750/3000=25\,\%$ y C aumenta $750/3000=25\,\%$. Separadamente, ni menos rondas ni rondas más cortas ordenan el tiempo total.

Otro ejemplo con descargas, entrenamiento y subidas $(1,5,2)$, $(1,10,3)$ y $(1,20,4)$ segundos da rutas 8, 14 y 25 s. Con servidor posterior de 2 s, la ronda dura 27 s y 100 rondas idénticas suman 2700 s, 45 min. Son cálculos idealizados, no mediciones.

## 10. Calidad frente a tiempo y perspectiva multiobjetivo

### 10.1. Objetivo de aprendizaje y objetivo de investigación

Entrenar persigue $\min_wF(w)$; investigar persigue caracterizar el compromiso entre calidad, convergencia, eficiencia temporal, aprovechamiento de recursos y trabajo desigual. La pérdida de entrenamiento no es una accuracy ni una función que automáticamente mida ese compromiso.

En evaluación distribuida del mismo modelo sobre tests locales, $A_i(w)$ es la fracción de aciertos entre las $m_i>0$ muestras del cliente. La accuracy global por muestra es $A(w)=\sum_i m_iA_i(w)/\sum_i m_i$, mientras que la media por cliente es $N_{\mathrm{eval}}^{-1}\sum_i A_i(w)$ sobre los $N_{\mathrm{eval}}$ clientes evaluados. La dispersión local aporta información adicional. Se declara cobertura y tratamiento de solapamientos; no se usan automáticamente los tamaños de entrenamiento como pesos del test. Es un repaso de Yang, §4.2.3, pp. 54–55, y del día 14, no un protocolo seleccionado.

Sea $Q(w)$ una calidad genérica y $A(w)$ una accuracy evaluada con protocolo fijo. Si $\mathcal E$ es el conjunto de índices evaluados, para un umbral candidato $a$,

$$
T_{\mathrm{target}}(a)=\inf\{T_{\mathrm{total}}(r):r\in\mathcal E,\ A(w^r)\ge a\}.
$$

Es el primer alcance **observado**, no una prueba de convergencia ni permanencia sobre el umbral. *Time-to-quality* generaliza el criterio, *time-to-accuracy* usa $A\ge a$ y *time-to-loss* usa una pérdida de evaluación $L(w^r)\le\ell^*$, que debe diferenciarse de $F$ si no se calcula sobre entrenamiento. Los costes de evaluación deben incorporarse según el convenio temporal.

Para el conjunto vacío, el ínfimo se interpreta como $+\infty$ en la definición ideal; en un experimento finito se registra **objetivo no alcanzado dentro del presupuesto**, tiempo observado, calidad y condición de censura. No se asigna falsamente el presupuesto máximo como tiempo de éxito. Si solo se evalúa cada varias rondas, el primer alcance real puede haber ocurrido entre observaciones; el dato es el primer alcance observado.

**Ejemplo sintético:** umbral 90 %, A lo alcanza en 40 min, B en 25 y C no lo alcanza en 50 min. B reduce $(40-25)/40=37{,}5\,\%$. Para C, «no alcanzado a 50 min» no equivale a «alcanzado a los 50 min». No se inventan sus accuracies intermedias.

```text
Esquema conceptual de accuracy frente a tiempo (no curvas medidas)
Accuracy
  90 %  ----------- B (25 min) -------- A (40 min) -------- umbral
 <90 %                                             C: no alcanzado a 50 min
        +----------------------------------------------------> tiempo
No se especifican trayectorias, valores intermedios ni interpolaciones.
```

### 10.2. Presupuesto fijo y checkpoints

Una perspectiva candidata es $\max A(w^R)$ sujeto a $T_{\mathrm{total}}(R)\le T_{\max}$, comparando configuraciones mediante un criterio uniforme. Si se evalúa el **último** modelo disponible, $R$ se determina como el mayor número de rondas completadas que cabe en presupuesto, no escogiendo retrospectivamente el test más favorable. «Mejor calidad observada» responde a otra pregunta y exige un criterio declarado. La selección de checkpoint o configuración debe usar validación; el test se reserva a la evaluación final según el protocolo. Umbrales, presupuesto, parada y tratamiento de fallos deben fijarse antes de ejecutar; no se eligen hoy.

### 10.3. Dominancia y conjunto no dominado

Minimizando tiempo y maximizando accuracy, A domina a B si $T_A\le T_B$, $A_A\ge A_B$ y al menos una desigualdad es estricta. Una solución no dominada no tiene otra que la mejore bajo esa relación dentro del conjunto considerado. La frontera describe los valores no dominados; loss y otros costes podrían añadir dimensiones, sin comprometer un algoritmo multiobjetivo.

| Método sintético | Tiempo (min) | Accuracy |
|---|---:|---:|
| A | 10 | 85 % |
| B | 20 | 92 % |
| C | 30 | 95 % |
| D | 45 | 99 % |
| E | 30 | 90 % |
| F | 40 | 93 % |
| G | 25 | 84 % |

El conjunto no dominado es $\{A,B,C,D\}$. La enumeración **exhaustiva** de pares de dominancia entre esos siete puntos es: A domina G; B domina E y G; C domina E y F. D no domina a los anteriores porque tarda más. B y C no se dominan: B tarda menos, C logra mayor accuracy.

```mermaid
flowchart LR
    A["A: 10 min, 85 por ciento"] -.-> B["B: 20 min, 92 por ciento"]
    B -.-> C["C: 30 min, 95 por ciento"]
    C -.-> D["D: 45 min, 99 por ciento"]
```

El esquema ordena puntos sintéticos no dominados por tiempo; las uniones no prueban que puntos intermedios sean alcanzables. Tampoco una frontera de observaciones sin incertidumbre demuestra superioridad estadística. Pareto es una perspectiva candidata de interpretación, no una selección definitiva.

## 11. Pregunta de investigación, título y objetivos provisionales

**Pregunta preliminar:** ¿Cómo afectan las diferencias de capacidad computacional y de trabajo local al proceso de agregación en sistemas de aprendizaje federado síncrono, y qué estrategias permiten mejorar el compromiso entre convergencia, rendimiento predictivo y eficiencia temporal?

**Título propuesto, no oficial ni aprobado:** *Estudio de estrategias de agregación en aprendizaje federado síncrono bajo heterogeneidad computacional y trabajo local desigual*. No sustituye un título registrado; no consta aprobación documental del tutor.

**Objetivo general provisional:** caracterizar los efectos de la heterogeneidad computacional y del trabajo local desigual sobre la agregación federada síncrona, evaluando estrategias que permitan mejorar el compromiso entre calidad del modelo y eficiencia temporal. Se conserva el alcance de [scope.md](../../scope.md).

Los objetivos específicos son formalizar el escenario, revisar literatura, identificar referencias adecuadas, caracterizar pasos desiguales, diseñar experimentos reproducibles, comparar bajo presupuestos declarados, investigar posibles modificaciones justificadas y analizar limitaciones. Se preguntará cómo afecta la capacidad a FedAvg, qué soluciones existen, si queda margen para una modificación sencilla, cómo interactúa non-IID y qué métodos resultan adecuados con presupuestos comparables. No se compromete una aportación algorítmica concreta.

## 12. Hipótesis y proposiciones de trabajo

| Identificación | Afirmación preliminar | Naturaleza y contraste pendiente |
|---|---|---|
| H1 | Con trabajo fijo y espera completa, aumentar el tiempo del cuello de botella requerido, manteniendo el resto, aumenta la duración idealizada | Consecuencia del máximo bajo sus supuestos, no novedad; futuro caso de comprobación del simulador |
| H2 | Pasos desiguales pueden alterar la dinámica de FedAvg, especialmente con objetivos diferentes | Mecanismo ilustrado sintéticamente; caracterización empírica de magnitud, condiciones, loss, accuracy, estabilidad y convergencia pendiente; no siempre perjudicial |
| H3 | Un presupuesto común puede reducir espera, sin garantizar menor tiempo hasta una calidad | Proposición metodológica; evaluar conjuntamente trabajo, rondas, duración, calidad y tiempo acumulado |
| H4 | Considerar el trabajo realizado podría mejorar el compromiso calidad-tiempo en ciertos escenarios | Hipótesis exploratoria, sin novedad ni mejora demostradas; requiere contrastar FedNova y antecedentes |

H1 se refiere al tiempo efectivo del cuello de botella: cambiar otro cliente sin superar el máximo puede no cambiar la ronda. H4 no justifica reponderar automáticamente por pasos ni reclamar una normalización como nueva. La operacionalización futura requiere variables cuantificables, baselines, escenarios, criterios de éxito, repeticiones e incertidumbre. No se inventan hipótesis nulas, significación, tamaño muestral ni resultados.

## 13. Variables, controles y ajuste justo

| Categoría | Candidatas | Precisión |
|---|---|---|
| Independientes | Método de entrenamiento/agregación; grado y distribución de velocidades; política local; pasos o plazo; heterogeneidad estadística; volumen; participación y selección | Bajo plazo fijo, $\tau_i^t$ se deriva de $s_i$ y $B_t$; no se manipulan como factores independientes sin cambiar la política |
| Dependientes primarias candidatas | Calidad global, tiempo hasta objetivo, calidad bajo presupuesto, proporción que alcanza el objetivo | No se escogen todavía indicadores principales ni umbrales |
| Diagnósticas secundarias candidatas | Media y dispersión por cliente; tiempo por ronda y acumulado; rondas; pasos y trabajo por cliente; esperas; comunicación; variabilidad entre semillas | Cada métrica necesita unidad y tratamiento de fallos explícitos |
| Controladas | Dataset; modelo; inicialización; partición; número de clientes cuando no se estudie; entrenamiento/validación/test; batch size; red; presupuesto; modelo temporal; semillas; evaluación y ajuste | Un factor puede ser independiente en otro experimento |

Imponer exactamente los mismos hiperparámetros a métodos distintos no garantiza justicia: se requiere ajuste comparable, reproducible y con presupuesto equivalente. No se favorece una propuesta con más búsquedas, no se ajusta con test y no se atribuye a un factor el efecto de cambios simultáneos. FedAvg, FedProx y FedNova siguen como candidatos, sin algoritmos, tasas, lotes, semillas ni cantidades definitivas seleccionados.

## 14. Diseño experimental preliminar y presupuestos

| Escenario | Capacidades | Datos y tamaños | Trabajo | Finalidad |
|---|---|---|---|---|
| A | Iguales | IID, equilibrados | Uniforme | Referencia homogénea |
| B | Diferentes | IID, equilibrados | Mismos pasos | Aislar el efecto temporal |
| C | Diferentes | IID, equilibrados | Plazo común o adaptación; pasos desiguales | Estudiar interacción entre política, trabajo y agregación |
| D | Diferentes | Non-IID, tamaños inicialmente controlados | Desigual | Interacción estadística y robustez |

A frente a B exige controlar la escala de velocidades homogéneas; conservar una media comparable es una posibilidad, no decisión. En una simulación donde velocidad solo cambia tiempos, sin afectar a gradientes, selección o pasos completados, B puede seguir la **misma trayectoria matemática** que A con las mismas realizaciones aleatorias. No se inventa una pérdida de accuracy por cambiar velocidades aisladas.

B frente a C cambia política, distribución de trabajo y a veces trabajo total: no aísla necesariamente un solo factor. C frente a D requiere conservar comparables los restantes factores. Diferentes métodos dentro de C y D permitirían estudiar respuesta a trabajo desigual y robustez, con presupuestos explícitos.

### 14.1. Mismo total de pasos, distinta distribución

**Ejemplo sintético**, velocidades $(20,10,5)$, paralelo, sin comunicaciones ni agregación:

| Política | Pasos A/B/C | Total | Tiempos A/B/C | Ronda | Rendimiento agregado |
|---|---|---:|---|---:|---:|
| Uniforme | 70 / 70 / 70 | 210 | 3,5 / 7 / 14 s | 14 s | $210/14=15$ pasos/s |
| Adaptada | 120 / 60 / 30 | 210 | 6 / 6 / 6 s | 6 s | $210/6=35$ pasos/s |

La reducción idealizada es $(14-6)/14=4/7\approx57{,}14\,\%$. Se conserva el total de pasos, pero no su distribución entre objetivos locales ni la trayectoria. Si los pasos tienen distinto coste o tamaño de lote, igualarlos no garantiza mismas operaciones, FLOPS o ejemplos procesados. Es una aproximación de trabajo comparable bajo costes por paso comparables, no un resultado experimental.

### 14.2. Qué pregunta responde cada presupuesto

| Comparación | Utilidad | Límite |
|---|---|---|
| Mismas rondas | Progreso por agregación | Trabajo y tiempo pueden diferir |
| Mismos pasos totales | Progreso bajo volumen de actualizaciones comparable | Distribución, coste por paso y bytes pueden diferir |
| Mismo tiempo | Calidad disponible por plazo | Debe distinguirse medido/virtual y tratamiento de checkpoints |
| Misma calidad objetivo | Coste hasta un umbral común | Algunos métodos pueden no alcanzarlo; requiere censura explícita |
| Misma comunicación | Progreso bajo coste de intercambio | Definir bytes, precisión y metadatos; puede cambiar cómputo |

No se exige igualar simultáneamente todas las dimensiones: pueden ser incompatibles. Se documentará qué comparación es principal y cuáles diagnósticas cuando se apruebe el protocolo.

## 15. Métricas y visualizaciones candidatas

| Representación futura | Pregunta | Variables necesarias | Límite e interpretación |
|---|---|---|---|
| Accuracy / rondas | ¿Qué progreso produce cada agregación? | Accuracy y versión global | No ordena tiempo ni trabajo |
| Loss / rondas | ¿Cómo evoluciona la pérdida? | Pérdida y conjunto evaluado | No equivale a accuracy ni prueba convergencia formal |
| Accuracy / tiempo | ¿Cuándo aparece una calidad? | Accuracy y tiempos acumulados | Cadencia y tipo de reloj condicionan la curva |
| Loss / tiempo | ¿Qué coste requiere reducir pérdida? | Pérdida y tiempos | Exige costes incluidos homogéneos |
| Tiempo hasta calidad | ¿Cuánto tarda en alcanzar un umbral? | Umbral, observaciones y tiempos | Registrar no alcanzados y censura |
| Calidad bajo tiempo común | ¿Qué modelo cabe en el plazo? | Presupuesto y checkpoint válido | No seleccionar con test |
| Distribución de duraciones | ¿Hay colas o rondas atípicas? | Duración de cada ronda | Una media oculta variabilidad |
| Pasos por cliente | ¿Cómo se reparte el trabajo? | $\tau_i^t$ y participantes | No mide por sí sola influencia |
| Trabajo acumulado | ¿Qué volumen se consumió? | Pasos, ejemplos o costes por cliente | Declarar unidad y repeticiones |
| Distribución de velocidades | ¿Qué heterogeneidad se configuró? | $s_i$, extremos y dispersión | Valores virtuales no son benchmarks |
| Rendimiento por cliente | ¿Quién se beneficia? | Tests locales, tamaños y modelo | No confundir macro-cliente con macro-clase |
| Convergencia con variabilidad | ¿Es estable entre ejecuciones? | Trayectorias y semillas | Dispersión y bandas necesitan método declarado |
| Calidad por grado de heterogeneidad | ¿Cómo cambia la respuesta? | Escenarios, velocidad y métricas | Controlar escala absoluta y demás factores |
| Frontera calidad-tiempo | ¿Qué opciones son no dominadas? | Pares comparables e incertidumbre | Frontera observada limitada al conjunto estudiado |
| Proporción que alcanza objetivo | ¿Con qué frecuencia hay éxito? | Éxitos y total de repeticiones | Necesita número de repeticiones y precisión de estimación |

No se generan curvas experimentales ni scripts de visualización. Las ilustraciones anteriores son sintéticas y no fijan selección definitiva de métricas.

## 16. Autoevaluación: doce preguntas y respuestas de referencia

Los doce enunciados desarrollan los facilitados por el usuario. Las soluciones son material de estudio **no respondido individualmente por el estudiante**. Todos los datos numéricos son sintéticos; no representan experimentos ni hardware medido.

### Pregunta 1. Escenario científico

**Enunciado:** Define nuestro problema de investigación indicando el tipo de aprendizaje federado, la arquitectura, el protocolo de coordinación y la principal fuente de heterogeneidad.

**Respuesta de referencia:** Se estudia HFL, con arquitectura cliente-servidor y coordinación síncrona. Los clientes conservan datasets con espacios compatibles y colaboran mediante entrenamiento local y agregación centralizada de un modelo global. La heterogeneidad principal es computacional: distintas velocidades pueden producir distintos tiempos con pasos fijos o trabajo desigual con un plazo común. El problema es caracterizar cómo ese trabajo afecta a agregación, convergencia, calidad y eficiencia temporal. La heterogeneidad estadística es inicialmente un factor secundario para controlar o estudiar interacciones. Es un escenario preliminar, sin diseño definitivo aprobado.

**Procedencia:** síntesis del alcance y de Yang, §4.1, p. 49, y fundamentos de coordinación recuperados de los apuntes anteriores.

### Pregunta 2. Capacidad computacional

**Enunciado:** Tres clientes tienen velocidades de 40, 20 y 5 pasos/s. Calcula $H_s$. ¿Qué limitación tiene utilizar únicamente este indicador para caracterizar la heterogeneidad?

**Respuesta de referencia:** La máxima es 40 y la mínima 5, de modo que $H_s=40/5=8$. En el modelo continuo, el más rápido puede realizar ocho veces los pasos del lento durante el mismo intervalo, con la cautela del redondeo para pasos enteros. El cociente solo utiliza extremos: no informa del número de lentos, capacidad media, distribución ni dispersión de valores intermedios. Escenarios escalados pueden tener igual razón y tiempos absolutos distintos. Puede complementarse con media, desviación poblacional y $CV_s$, sin seleccionar un descriptor definitivo.

**Procedencia:** definición descriptiva y ejemplo propios, no métrica atribuida a una publicación.

### Pregunta 3. Trabajo fijo

**Enunciado:** Los tres clientes anteriores realizan 200 pasos locales cada uno. Calcula el tiempo individual, la duración de la ronda síncrona y el número total de pasos. Ignora comunicación y agregación.

**Respuesta de referencia:** Con ejecución paralela, espera de todos y $T_i=\tau_i/s_i$:

$$
T_A=200/40=5\ \mathrm{s},\quad
T_B=200/20=10\ \mathrm{s},\quad
T_C=200/5=40\ \mathrm{s}.
$$

La ronda dura $\max(5,10,40)=40$ s y el trabajo suma $200+200+200=600$ pasos. Las esperas son $40-5=35$ s, $40-10=30$ s y cero. Hay velocidades heterogéneas, pero el trabajo en pasos es igual. Estos tiempos son idealizados, no mediciones.

**Procedencia:** modelo temporal propio, recuperado de semana 2 y de las políticas de este apunte.

### Pregunta 4. Presupuesto temporal

**Enunciado:** Los mismos clientes disponen ahora de diez segundos de entrenamiento local. ¿Cuántos pasos realiza cada uno y en total? ¿Qué ventaja y qué problema aparecen respecto al escenario anterior?

**Respuesta de referencia:** Aplicando el suelo,

$$
\tau_A=\lfloor40\cdot10\rfloor=400,\quad
\tau_B=\lfloor20\cdot10\rfloor=200,\quad
\tau_C=\lfloor5\cdot10\rfloor=50.
$$

El total es $400+200+50=650$. Todos consumen exactamente 10 s bajo estas velocidades y productos enteros. La duración baja de 40 a 10 s: $(40-10)/40=75\,\%$. El trabajo pasa de 600 a 650: $(650-600)/600=1/12\approx8{,}33\,\%$. Desaparece la espera idealizada y se aprovechan rápidos, pero las cantidades de entrenamiento difieren y pueden cambiar trayectorias y contribuciones. También cambia el trabajo total. No se concluye mejor accuracy ni menor tiempo hasta converger o alcanzar una calidad.

**Procedencia:** cálculo propio bajo la política temporal; no resultado experimental.

### Pregunta 5. Heterogeneidad y trabajo desigual

**Enunciado:** ¿La heterogeneidad computacional implica necesariamente diferentes cantidades de entrenamiento? Justifica la respuesta mediante las dos políticas estudiadas.

**Respuesta de referencia:** No. Con pasos fijos que todos completan se hace el mismo trabajo en tiempos distintos; los rápidos esperan y un lento puede determinar la barrera. Con presupuesto temporal común las velocidades distintas pueden producir distintos pasos $\lfloor s_iB_t\rfloor$. La capacidad y el trabajo efectivamente realizado son conceptos diferentes unidos por la política, no equivalentes por definición. Incluso velocidades distintas podrían dar los mismos pasos enteros con ciertos plazos cortos. Deben registrarse ambos, sin asumir desigualdad automáticamente.

**Procedencia:** distinción metodológica recuperada de semanas 1–2 y de los días 11–14.

### Pregunta 6. Coeficientes efectivos

**Enunciado:** Dos clientes tienen igual número de muestras. A hace 80 pasos y B hace 20. Calcula pesos explícitos de FedAvg, trabajo medio ponderado y coeficientes efectivos normalizados bajo gradientes constantes. ¿Son porcentajes reales y exactos de influencia sobre el modelo?

**Respuesta de referencia:** Con ambos agregados, $p_A=p_B=0{,}5$. El trabajo medio es

$$
\bar\tau=0{,}5\cdot80+0{,}5\cdot20=40+10=50.
$$

$$
q_A=\frac{0{,}5\cdot80}{50}=0{,}8,\qquad
q_B=\frac{0{,}5\cdot20}{50}=0{,}2,\qquad q_A+q_B=1.
$$

| Cliente | Peso explícito | Coeficiente efectivo aproximado |
|---|---:|---:|
| A | 50 % | 80 % |
| B | 50 % | 20 % |

La actualización aproximada es

$$
w^{t+1}\approx w^t-\eta\,50[0{,}8\nabla F_A(w^t)+0{,}2\nabla F_B(w^t)].
$$

Los pesos explícitos no cambian. Los coeficientes efectivos dependen de la aproximación y no incorporan por sí solos módulos o direcciones de gradientes, trayectoria, objetivos ni estados del optimizador. Por ello no son porcentajes exactos de influencia ni de responsabilidad sobre accuracy. La interpretación como objetivo aproximado requiere congelarlos respecto a $w$ en la ronda.

**Procedencia:** elaboración matemática propia basada en SGD y FedAvg; no teoría original de FedNova.

### Pregunta 7. Modelo temporal

**Enunciado:** Considera los siguientes tiempos y dos segundos adicionales de agregación del servidor. Calcula duración de ronda y tiempo tras 100 rondas idénticas. Las fases locales son secuenciales, los clientes paralelos y el servidor actúa después.

| Cliente | Entrenamiento | Descarga | Subida |
|---|---:|---:|---:|
| A | 5 s | 1 s | 2 s |
| B | 10 s | 1 s | 3 s |
| C | 20 s | 1 s | 4 s |

**Respuesta de referencia:** Las rutas son $T_A=1+5+2=8$ s, $T_B=1+10+3=14$ s y $T_C=1+20+4=25$ s. La fase paralela dura 25 s y la ronda $25+2=27$ s. Cien rondas idénticas suman $100\cdot27=2700$ s y $2700/60=45$ min. No se suman los tres clientes porque trabajan concurrentemente. El resultado depende de inicios comparables, ausencia de costes adicionales o solapamientos no modelados y espera de todos.

**Procedencia:** ejemplo matemático del modelo temporal propio.

### Pregunta 8. Eficiencia temporal

**Enunciado:** Dos algoritmos alcanzan 90 % de accuracy. A requiere 150 rondas de 20 s; B, 200 rondas de 10 s. ¿Cuál necesita menos rondas, cuál es más eficiente temporalmente y qué reducción tiene B respecto a A?

**Respuesta de referencia:** A utiliza menos rondas, 150 frente a 200, pero tarda $150\cdot20=3000$ s, 50 min. B tarda $200\cdot10=2000$ s, 33 min y 20 s. B alcanza antes esa calidad y reduce $(3000-2000)/3000=1/3\approx33{,}33\,\%$ el tiempo. Más rondas no implica necesariamente peor eficiencia temporal. La conclusión solo vale para ese objetivo y condiciones sintéticas, no cualquier calidad o conjunto de costes.

**Procedencia:** ejemplo propio que aplica el compromiso error-tiempo recuperado de Yang, §4.5, pp. 64–65, sin atribuir estos números a AdaComm.

### Pregunta 9. Frontera de Pareto

**Enunciado:** A tarda 20 min con 90 % de accuracy; B, 30 min con 95 %; C, 25 min con 88 %. ¿Qué métodos son no dominados? ¿Cuál está dominado y por quién?

**Respuesta de referencia:** A y B son no dominados dentro del conjunto. A tarda menos que B, pero B logra mayor accuracy, así que ninguno domina al otro. A domina C porque $20<25$ y $90>88$. B no domina C: $30>25$, aunque tenga mayor accuracy. El conjunto no dominado observado es $\{A,B\}$; la afirmación no se extiende a métodos que no figuran en el ejemplo ni demuestra superioridad estadística.

**Procedencia:** definición y ejemplo didácticos de evaluación multiobjetivo, sin atribución a Yang o Luzón.

### Pregunta 10. Aislamiento experimental

**Enunciado:** ¿Por qué convendría empezar con igual número de muestras y datos IID al estudiar heterogeneidad computacional? ¿Qué limitación tendría estudiar exclusivamente IID?

**Respuesta de referencia:** Tamaños iguales reducen diferencias de pasos por época y dan pesos explícitos iguales con participación completa. Una partición IID reduce heterogeneidad estadística sistemática deliberada. Con controles de modelo, inicialización, lote, participación y red se distinguen mejor los efectos de velocidad y política. Introducir conjuntamente velocidades, non-IID y desbalance dificulta la atribución causal.

Sin embargo, IID no elimina diferencias entre objetivos empíricos finitos y no cubre todas las distribuciones federadas posibles. Estudiarlo exclusivamente limita validez externa y puede ocultar interacciones entre trabajo desigual, deriva y reponderación. Se propone introducir después non-IID controlado, sin dar por cierta una amplificación en todos los casos ni aprobar hoy una partición definitiva.

**Procedencia:** propuesta de control del proyecto y revisión de fundamentos anteriores.

### Pregunta 11. Variables experimentales

**Enunciado:** Identifica al menos cuatro variables independientes, cuatro dependientes y cuatro controladas del futuro diseño. Explica las diferencias.

**Respuesta de referencia:** Las independientes se manipulan deliberadamente: método, grado de heterogeneidad computacional, política local y heterogeneidad estadística. Las dependientes se observan: accuracy global, loss global, tiempo hasta objetivo y duración de ronda. Las controladas se mantienen o ajustan de modo equivalente para evitar confusión: dataset, arquitectura, conjunto de evaluación y batch size. También se controlan, según el experimento, inicialización, semillas, clientes, comunicación y presupuesto.

Una variable cambia de categoría según la pregunta. El batch size puede controlarse al comparar métodos o manipularse para estudiar su efecto. Los pasos pueden asignarse directamente o derivarse del plazo y velocidad: en este último caso no son un factor independiente adicional. Ajustar hiperparámetros exige procedimiento comparable, sin usar test ni conceder a una propuesta más presupuesto de búsqueda.

**Procedencia:** diseño preliminar propio, no protocolo definitivo.

### Pregunta 12. Razonamiento científico

**Enunciado:** Supongamos hipotéticamente una modificación de FedAvg que normaliza actualizaciones según pasos y mejora respecto a FedAvg. ¿Basta para afirmar una aportación original? ¿Qué revisión, comparaciones y validaciones harían falta?

**Respuesta de referencia:** No. La idea o una formulación equivalente puede existir; mejorar un baseline no demuestra novedad. FedNova es una referencia relevante, pero no se presupone su equivalencia con esa modificación sin estudiar el original. Antes habría que:

1. Revisar originales de FedAvg, FedProx y FedNova.
2. Identificar métodos relacionados con trabajo desigual, normalización, heterogeneidad y tiempo.
3. Comparar matemáticamente las formulaciones.
4. Justificar una diferencia real respecto a antecedentes.
5. Identificar qué problema o limitación aborda.
6. Formular hipótesis contrastables.
7. Usar baselines relevantes correctamente implementados.
8. Dar presupuesto comparable al ajuste de hiperparámetros.
9. Diseñar experimentos reproducibles.
10. Examinar distintos niveles de heterogeneidad.
11. Estudiar IID y non-IID cuando corresponda.
12. Repetir con semillas diferentes.
13. Analizar variabilidad e incertidumbre.
14. Evaluar calidad y eficiencia temporal.
15. Realizar ablaciones pertinentes.
16. Examinar costes, límites y casos desfavorables, conservando resultados negativos.
17. Consultar y validar la propuesta con el tutor.

Una contribución podría ser una modificación original, combinación no estudiada, caracterización empírica rigurosa, análisis comparativo sobre una cuestión abierta o extensión teórica/metodológica. Ninguna modalidad queda seleccionada ni aprobada; su originalidad y relevancia exigen estado del arte. La mejora del enunciado es **hipotética**, no una observación del TFG.

**Procedencia:** reglas de integridad de AGENTS.md y razonamiento metodológico propio; revisión de originales pendiente.

## 17. Registro real de evaluación personal

El usuario comunica que el estudiante pasó directamente a documentación, sin responder individualmente la autoevaluación.

| Elemento | Registro real |
|---|---|
| Preguntas propuestas | 12 |
| Respuestas de referencia documentadas | 12 |
| Preguntas respondidas individualmente por el estudiante | 0 |
| Calificación | No realizada |
| Dominio personal verificado mediante evaluación | No evaluado |

Contenido explicado y documentado no equivale a comprensión declarada ni a conocimiento demostrado. No se inventan respuestas, calificaciones, errores personales, dominio o lecturas completadas. La omisión voluntaria permite continuar el cierre documental y queda como limitación de la verificación del aprendizaje.

## 18. Tabla consolidada de notación

| Símbolo | Significado y unidad cuando proceda |
|---|---|
| $N$, $\mathcal C$ | Número y conjunto de clientes; se evita usar $C$ para el conjunto y la fracción de participación a la vez |
| $V_t$, $L_t$, $H_t$, $S_t$ | Disponibles, seleccionados, completados y efectivamente agregados |
| $W_t$ | Clientes cuyas respuestas o plazos determinan la espera |
| $D_i$, $n_i$, $m_i$ | Dataset, muestras de entrenamiento y muestras de evaluación locales |
| $n$ | Total de contribuciones de entrenamiento; no número de participantes |
| $x_{ij}$, $y_{ij}$ | Características y etiqueta de la muestra $j$ en cliente $i$ |
| $w^t$, $w_i^{t,k}$ | Modelo global al iniciar ronda $t$ y local tras $k$ pasos |
| $w^*$ | Minimizador global cuando exista; no se presupone único |
| $t$, $i$, $k$, $R$ | Ronda, cliente, paso local y rondas completadas |
| $\ell$, $F_i(w)$, $F(w)$ | Pérdida individual y objetivos empíricos local y global |
| $\eta$, $g_i^{t,k}$ | Tasa de aprendizaje y gradiente local o estimador |
| $p_i$ | Peso global $n_i/n$ |
| $p_i^t$ | Peso explícito normalizado de participantes; llamado $q_i^t$ en días 12–14 |
| $\Delta_i^t$ | Modelo local final menos inicial; corresponde a $\delta_k^t$ en parte de semana 2 |
| $\tau_i^t$, $\bar\tau^t$ | Pasos locales enteros y promedio ponderado, que puede no ser entero |
| $q_i^t$ | Coeficiente efectivo aproximado normalizado; corresponde a $\alpha_i^t$ en semana 2 |
| $\widetilde F_t(w)$ | Objetivo efectivo aproximado con coeficientes de ronda congelados |
| $s_i$, $\bar s$, $\sigma_s$ | Velocidad efectiva en pasos/s, media y desviación poblacional |
| $H_s$, $CV_s$ | Cociente de extremos y coeficiente de variación; adimensionales |
| $B$, $E$ | Tamaño del minibatch y épocas; no se confunden con pasos |
| $B_t$ | Presupuesto temporal de entrenamiento local en segundos |
| $\mathcal A$, $\mathcal A_t$ | Regla genérica y vector de actualización global; tipografía distinta de accuracy |
| $T_{\mathrm{train},i}^t$ | Tiempo local de entrenamiento |
| $T_{\mathrm{download},i}^t$, $T_{\mathrm{upload},i}^t$ | Tiempos de descarga y subida |
| $T_i^t$, $T_{\mathrm{server}}^t$ | Ruta completa del cliente y coste posterior del servidor |
| $T_{\mathrm{round}}^t$ | Duración de ronda bajo el modelo declarado |
| $T_{\mathrm{total}}(R)$ | Tiempo acumulado al completar $R$ rondas |
| $T_{\max}$ | Presupuesto temporal global |
| $A(w)$, $Q(w)$, $L(w)$ | Accuracy, calidad genérica y pérdida evaluada; $L(w)$ no es el conjunto $L_t$ |
| $a$, $\ell^*$, $\mathcal E$ | Umbrales de accuracy y pérdida, e índices de modelos evaluados |
| $T_{\mathrm{target}}$ | Tiempo hasta el primer alcance observado del objetivo |

El símbolo $\delta$ se usó antes para tolerancia de rendimiento y para privacidad diferencial; son conceptos diferentes que requieren contexto. Hoy se usa $\Delta$ para la actualización. El $N$ de total de muestras en parte de semana 2 corresponde al $n$ actual; su número de clientes $K$ corresponde al $N$ actual. No se cambian masivamente los documentos históricos.

## 19. Glosario técnico de la jornada

Las denominaciones operativas como «coeficiente efectivo», «objetivo efectivo aproximado» y los indicadores de velocidad se emplean en el sentido didáctico definido aquí, sin presentarlos como nuevos métodos ni métricas universales.

| N.º | Término | Definición |
|---|---|---|
| 1 | Escenario federado | Conjunto de datos, participantes, recursos, arquitectura, protocolo y supuestos de un estudio de FL. |
| 2 | Cliente | Entidad que conserva datos y realiza trabajo local según el protocolo. |
| 3 | Servidor de agregación | Componente que coordina y combina contribuciones para mantener estado global. |
| 4 | Cliente disponible | Cliente elegible para participar según disponibilidad declarada. |
| 5 | Cliente seleccionado | Cliente invitado o asignado a la ronda por la política. |
| 6 | Cliente efectivamente agregado | Cliente cuya contribución entra realmente en la actualización de la ronda. |
| 7 | Capacidad computacional | Recursos y aptitud para ejecutar las tareas de cómputo consideradas. |
| 8 | Velocidad efectiva de entrenamiento | Pasos completables por segundo bajo condiciones específicas. |
| 9 | Heterogeneidad computacional | Diferencias de recursos, velocidad o disponibilidad de cálculo. |
| 10 | Heterogeneidad estadística | Diferencias entre distribuciones de datos de los participantes. |
| 11 | Desbalance de muestras | Diferencias del volumen local de observaciones. |
| 12 | Trabajo local desigual | Cantidades distintas de entrenamiento, medidas en una unidad definida. |
| 13 | Straggler | Cliente relativamente tardío que puede retrasar la barrera requerida. |
| 14 | Barrera de sincronización | Condición de coordinación que debe cumplirse para avanzar a la agregación o ronda siguiente. |
| 15 | Política de trabajo fijo | Asignación de una cantidad común declarada de trabajo, por ejemplo pasos. |
| 16 | Presupuesto temporal local | Límite de tiempo para entrenamiento u otra fase local expresamente indicada. |
| 17 | Modelo temporal | Relación entre fases, recursos y duraciones bajo supuestos explícitos. |
| 18 | Tiempo de entrenamiento local | Duración de los cálculos de entrenamiento en el cliente. |
| 19 | Tiempo de comunicación | Duración atribuida a transferencias según red y fases declaradas. |
| 20 | Tiempo de espera | Intervalo de inactividad respecto a una barrera o condición definida. |
| 21 | Tiempo de agregación | Coste de combinar contribuciones y actualizar el estado del servidor. |
| 22 | Tiempo de ronda | Duración de un ciclo global incluyendo los costes declarados. |
| 23 | Tiempo acumulado | Suma de costes desde el origen temporal hasta una versión o instante definido. |
| 24 | Wall-clock time | Tiempo real transcurrido entre instantes de una ejecución. |
| 25 | Tiempo de CPU | Uso temporal del procesador contabilizado para procesos o hilos. |
| 26 | Tiempo virtual | Duración calculada por el modelo de simulación, distinta de una medición física. |
| 27 | Simulación | Representación computacional o analítica de un sistema bajo supuestos. |
| 28 | Emulación | Ejecución con restricciones o comportamientos controlados para reproducir ciertos aspectos operativos. |
| 29 | Función objetivo local | Criterio $F_i$ que resume la pérdida del dataset local. |
| 30 | Función objetivo global | Criterio conjunto $F=\sum_i p_iF_i$ con pesos deseados. |
| 31 | Gradiente local | Derivada de $F_i$ en un punto; un estimador estocástico aproxima esa cantidad. |
| 32 | Peso explícito | Coeficiente realmente utilizado por la regla de agregación. |
| 33 | Actualización local | Diferencia de parámetros entre final e inicio común de la ronda. |
| 34 | Trabajo medio ponderado | $\bar\tau^t=\sum_i p_i^t\tau_i^t$, promedio de pasos bajo pesos explícitos. |
| 35 | Coeficiente efectivo | $q_i^t=p_i^t\tau_i^t/\bar\tau^t$ en la aproximación declarada, sin significado universal de influencia. |
| 36 | Objetivo efectivo aproximado | Combinación de funciones locales que representa la dirección aproximada con coeficientes de ronda congelados. |
| 37 | Inconsistencia del objetivo | Desajuste entre el objetivo deseado y el que refleja una dinámica o solución bajo supuestos concretos. |
| 38 | Deriva local | Separación de trayectorias o actualizaciones locales respecto a una referencia global especificada. |
| 39 | Time-to-quality | Tiempo hasta el primer alcance observado de una calidad prefijada. |
| 40 | Time-to-accuracy | Caso anterior con un umbral de accuracy. |
| 41 | Time-to-loss | Caso anterior con una pérdida por debajo o igual a un umbral. |
| 42 | Presupuesto computacional | Límite de trabajo expresado en pasos, operaciones u otra unidad declarada. |
| 43 | Presupuesto experimental | Recursos permitidos para comparación y, cuando se indique, ajuste de configuraciones. |
| 44 | Accuracy global | Proporción de aciertos sobre la colección de evaluación global definida. |
| 45 | Dominancia de Pareto | Mejora no estricta en todos los objetivos y estricta en al menos uno, con sentidos fijados. |
| 46 | Solución no dominada | Solución sin otra que la domine dentro del conjunto comparado. |
| 47 | Frontera de Pareto | Valores objetivos de las soluciones no dominadas del conjunto considerado. |
| 48 | Variable independiente | Factor manipulado para estudiar sus efectos. |
| 49 | Variable dependiente | Resultado observado o calculado como respuesta del sistema. |
| 50 | Variable controlada | Factor mantenido o tratado de manera equivalente para reducir confusión. |
| 51 | Factor de confusión | Variación que impide atribuir claramente un efecto al factor de interés. |
| 52 | Hipótesis científica | Afirmación de trabajo susceptible de contraste bajo condiciones definidas. |
| 53 | Baseline | Método de referencia que debe justificarse y configurarse de forma comparable. |
| 54 | Reproducibilidad | Capacidad de recuperar un procedimiento y sus resultados con registros, datos y condiciones declaradas. |
| 55 | Estudio de ablación | Comparación que retira o modifica componentes para analizar su contribución. |
| 56 | Validez interna | Grado en que el diseño permite atribuir los efectos dentro de sus condiciones. |
| 57 | Validez externa | Alcance de las conclusiones más allá de los escenarios concretos estudiados. |
| 58 | Originalidad científica | Diferencia relevante frente al conocimiento previo, sustentada en revisión y evidencia. |
| 59 | Criterio de parada | Regla previamente declarada para finalizar entrenamiento o comparación. |
| 60 | Observación censurada | Registro cuyo evento de interés no se observa dentro del intervalo o presupuesto disponible. |

## 20. Auditoría de la semana 3

### 20.1. Cobertura, fechas y preguntas documentadas

| Día | Archivo | Planificada | Real documentada | Contenido | Preguntas con respuestas de referencia |
|---|---|---|---|---|---:|
| 11 | [semana_03_dia_01.md](semana_03_dia_01.md) | 07/12/2026 | 30/11/2026 | Motivación, fundamentos y tiempo | 10 síntesis de preguntas originales |
| 12 | [semana_03_dia_02.md](semana_03_dia_02.md) | 08/12/2026 | 01/12/2026 | Definición, categorías y formulaciones | 16 |
| 13 | [semana_03_dia_03.md](semana_03_dia_03.md) | 09/12/2026 | 01/12/2026 | Privacidad y seguridad | 10 |
| 14 | [semana_03_dia_04.md](semana_03_dia_04.md) | 10/12/2026 | 01/12/2026 | HFL, optimización, FedAvg y trabajo | 12 |
| 15 | Este apunte | 11/12/2026 | 02/12/2026 | Escenario y diseño preliminares, auditoría | 12 |

El día 11 usa diez entradas numeradas en §9.2, **síntesis, no transcripciones literales**, con sus respuestas de referencia. Los días 12–15 suman $16+10+12+12=50$; incluyendo esas diez síntesis son **60**. Son recuentos de material documentado, no de preguntas personalmente respondidas. La estructura de semanas 2–3 sigue `semana_XX_dia_XX.md`; se conservan los nombres históricos de semana 1.

### 20.2. Evaluaciones reales, sin rellenar ausencias

| Día | Evaluación inicial | Refuerzo o seguimiento | Límite |
|---|---|---|---|
| 11 | 6,1/10 comunicada | 9/10 comunicado | Faltó justificar influencia efectiva en la pregunta 8; sin respuestas personales literales completas |
| 12 | 6,3/10 comunicada | Explicado; sin nota adicional | Preguntas 11–16 resueltas como referencia; comprensión declarada distinta de evaluación respondida |
| 13 | No realizada | No evaluado | 0 respuestas individuales |
| 14 | No realizada | No evaluado | 0 respuestas individuales |
| 15 | No realizada | No evaluado | 0 respuestas individuales |

El desglose del día 12 suma $1+1+1+1+0{,}75+0+0{,}25+0{,}4+0{,}9+0=6{,}3$. No se sustituyen evaluaciones omitidas por ceros ni se calcula una media de toda la semana. No se certifica dominio completo de fundamentos ni lecturas personales terminadas.

### 20.3. Revisión transversal y hallazgos

| Aspecto | Resultado de la revisión local | Evidencia y límite |
|---|---|---|
| HFL e IID | Espacios compatibles no implican distribuciones iguales ni tamaños iguales | Días 12 y 14; la diferencia de conjuntos no prueba disjunción |
| Arquitectura y coordinación | Cliente-servidor no implica sincronía; síncrono espera los requeridos | Días 12–15; se explicita $W_t$ frente a $S_t$ |
| Objetivo y calidad | $F$ pondera pérdidas; accuracy es otra métrica | Días 12, 14 y 15 |
| FedSGD/FedAvg | Equivalencia de un paso con condiciones; varias trayectorias no equivalen en general | Días 12 y 14, repasados hoy |
| Pesos y participación | Normalización por muestras no depende de pasos ni asegura insesgadez de selección | Días 11–15 |
| Trabajo e influencia | Se distinguen pasos, vectores y aproximación de gradientes constantes | Semana 2, día 3; días 14–15 |
| Deriva e inconsistencia | Conceptos diferentes; ejemplo finito no es teorema general | Semana 2 y días 12–15 |
| Tiempo | Máximo bajo concurrencia y supuestos; acumulación, calidad y censura separadas | Semana 2, día 4; días 11–15 |
| Privacidad | FL no garantiza privacidad por conservar registros locales | Días 11–14; no se amplía alcance experimental |
| Evidencia | Fuentes originales, referencias indirectas, síntesis y ejemplos propios diferenciados | PDF de Yang contrastado mediante ChatGPT según el usuario, no por Codex |
| Notación | Cambio local $p_i^t/q_i^t$ documentado en §8.1 | No se reescriben los días históricos |
| Bibliografía | Cinco claves únicas y tres candidatas indirectas, originales pendientes | BibTeX y CSV conservados; no búsquedas nuevas |

No se han identificado contradicciones científicas nuevas que requieran modificar los apuntes históricos revisados. Las respuestas iniciales del apunte de 24/11 contienen errores de aprendizaje **preservados junto a sus correcciones**; no se leen como conclusiones actuales. Los hallazgos de formato de la consolidación de semana 1 ya tienen seguimiento del saneamiento del 30/11; no se repiten como incidencias nuevas.

Sí se detecta información desactualizada en **README**: describía solo el día 11 y una matriz vacía. Se actualiza a la cobertura actual y las tres candidatas, sin modificar antecedentes. En semana 2, los días 1–2 solo indican fecha planificada y el día 5 no tiene encabezado de fecha real; no se inventan retrospectivamente fechas de realización. La existencia de los cinco entregables se distingue de esos metadatos incompletos.

La auditoría comprueba estructura, enlaces, estados bibliográficos, registros de evaluación y coherencia conceptual, y recalcula los ejemplos matemáticos pertinentes. No sustituye una revisión de los originales ni una prueba formal de todas las afirmaciones de las publicaciones. LaTeX y Mermaid tienen comprobación **estructural** de bloques, delimitadores y referencias de nodos; no compilación ni renderización. Tampoco se verifican instalaciones por aparecer en un calendario.

### 20.4. Cierre semanal y estado bibliográfico

Los avances documentados cubren motivación, arquitectura, privacidad, HFL, objetivos, entrenamiento, agregación y relación calidad-tiempo. Los resultados matemáticos son identidades y casos sintéticos: equivalencia de un paso, telescopado, reponderación aproximada, contraejemplos cuadráticos y cálculos temporales; no resultados experimentales.

| Fuente | Estado conservado |
|---|---|
| Luzón (2024) | Trabajada y documentada en jornadas anteriores; no nueva lectura directa hoy |
| Yang, capítulos 1, 2 y 4 | Documentados; localizadores verificados mediante ChatGPT según el usuario |
| FedAvg original | Consulta parcial previa documentada; revisión directa detallada pendiente |
| FedProx original | Revisión directa pendiente; sin entrada nueva inventada en BibTeX |
| FedNova original | Lectura introductoria previa; revisión directa detallada pendiente |
| SCAFFOLD | Lectura introductoria previa; no baseline seleccionado |
| AdaComm; Nishio y Yonetani; Xie et al. | Tres candidatas indirectas mediante Yang; originales y metadatos completos pendientes |

La matriz mantiene **15 columnas y tres filas**, sin duplicados ni cambios de datos en esta jornada. El BibTeX mantiene sus cinco entradas. La relevancia atribuida a candidatas es una estimación de pertinencia, no una comparación científica ya realizada.

Se consolidan como criterios de integridad separar factores, unidades, evidencia y relojes, conservar negativos y validar método/contribución con humanos. Simulación, IID y tamaños equilibrados, políticas locales, hipótesis H2–H4, indicadores y métricas siguen como **propuestas**. Se mantiene la exclusión inicial de privacidad avanzada y no se cierra algoritmo, framework, datos, modelo, partición, semillas, presupuesto o contribución. Falta revisión personal y del borrador de fundamentos, literatura específica, factibilidad CPU, modelo temporal y tutor.

## 21. Auditoría de las primeras quince jornadas y progreso documental

| Semana | Cobertura documental de jornadas | Evidencia | Qué no certifica |
|---|---:|---|---|
| 1 | 5/5 | [Índice de semana 1, §1](../semana1/2026-11-27-consolidacion-semana1.md): día 1 en archivos de arranque; cuatro apuntes para días 2–5 | No existen cinco apuntes diarios separados; no prueba todas las tareas personales realizadas |
| 2 | 5/5 | Cinco apuntes diarios y borrador de fundamentos, con síntesis en [día 5](../semana2/semana_02_dia_05.md) | Lecturas, revisión personal y algunos metadatos reales siguen pendientes |
| 3 | 5/5 | Los cinco apuntes de la tabla de §20.1 | Tres evaluaciones personales omitidas; cierre documental validado, sin certificar dominio personal |

El índice de semana 1 vincula expresamente el 23/11 con AGENTS.md, memoria y documentos de contexto: se cuenta esa jornada de arranque, sin fabricar un nuevo apunte para obtener cinco archivos. El total de **cobertura documental** es $15/121\cdot100\approx12{,}40\,\%$ y quedan $121-15=106$ jornadas del calendario base. Entre la fecha planificada del día 15, 11/12/2026, y la real, 02/12/2026, hay **9 días naturales**. No se deducen 45 horas reales por multiplicar quince por tres.

El porcentaje no mide desarrollo científico efectivo ni porcentaje de TFG completado. Se distingue: fase inicial cerrada documentalmente; dominio personal parcial/no evaluado según registro; estado del arte todavía pendiente; problema preliminar; implementación no iniciada; experimentos no iniciados; memoria final no redactada y tutor sin aprobación registrada. Tras la auditoría satisfactoria, la instrucción expresa del usuario ratifica **el cierre documental del día 15, la semana 3 y la fase inicial de fundamentos**. Esto no aprueba un método ni una contribución; el commit y push quedan autorizados con validación y revisión del índice, y sus resultados se verifican en Git y en el informe de cierre.

## 22. Preparación de la semana 4, sin ejecutarla

| Jornada y fecha planificada | Actividad pendiente |
|---|---|
| 16 — 14/12/2026 | Comprobar y probar OpenAlex MCP según su estado real; usar `literature-audit`; localizar originales, verificar autores, identificadores y versiones, y ampliar matriz de problema/hipótesis/método/límites |
| 17 — 15/12/2026 | Lectura original detallada de FedAvg; reproducir ecuaciones, pesos y supuestos sobre trabajo local |
| 18 — 16/12/2026 | Lectura original de FedProx, objetivo y término proximal; valorar idoneidad como baseline |
| 19 — 17/12/2026 | Lectura original de FedNova, normalización y comparación matemática con FedAvg |
| 20 — 18/12/2026 | Comprobar arxiv-mcp-server y, si procede y se autoriza, instalar/probar; localizar dos artículos adicionales, comparar diseños y medidas temporales y ampliar matriz |

No se ejecutan hoy búsquedas, revisión de originales, pruebas MCP ni instalaciones. No se asume que haya que reinstalar herramientas existentes: su comprobación corresponde a la jornada prevista. Se ha **consultado** la skill local de auditoría para revisar su pertinencia, sin elaborar fichas de originales ni adelantar su uso de semana 4.

Se mantiene el seguimiento del tutor previsto para el **07/12/2026**, sin convertir el adelanto del estudio en reunión realizada, correo enviado, respuesta o aprobación. Las cuestiones que deben validar alcance, contribución y método siguen en [questions.md](../../questions.md).

## 23. Continuidad y validaciones de la sesión

Se actualizan de forma compacta [scope.md](../../scope.md), [decisions.md](../../decisions.md), [questions.md](../../questions.md), [MEMORIA_PROYECTO_TFG.md](../../../MEMORIA_PROYECTO_TFG.md) y README para reflejar el escenario preliminar, propuestas, pendientes y cobertura auditada. No se crea un resumen o glosario central redundante: el cierre semanal está integrado aquí. Se conservan matriz, BibTeX, AGENTS.md, Serena y apuntes históricos, salvo que una comprobación final identifique un error que exija una corrección declarada.

Las comprobaciones matemáticas utilizan aritmética independiente de las cifras redondeadas: objetivos y coeficientes; extremos y CV poblacional; pasos, tiempos y esperas; reducciones; telescopado y equivalencias; normalización efectiva con trabajo uniforme, desigual y cero; duración y acumulación; calidad objetivo y censura; dominancias completas; y trabajo total equivalente. Las demostraciones se revisan con sus supuestos, sin confundir comprobaciones de ejemplos con una prueba universal. No se ejecutan entrenamientos ni experimentos.

Se revisan los cinco apuntes de semana 3 y su continuidad con semanas 1–2, las fechas disponibles, preguntas, soluciones, glosarios, enlaces, notación, fuentes y evaluaciones. Los PDF y originales siguen sin inspección directa por Codex en esta sesión; las comprobaciones bibliográficas son locales y con la atribución previa a ChatGPT. LaTeX y Mermaid solo se validan estructuralmente.

En la preparación y la validación previa al cierre se ejecutan `git status`, revisión de `git diff` y `git diff --check`; mientras es nuevo, el apunte se comprueba separadamente con `git diff --no-index --check -- /dev/null research/notes/semana3/semana_03_dia_05.md`. Su código 1 por diferencia de contenido no se confunde con un diagnóstico de espacios. Antes de preparar el commit se comprueban HEAD de partida, índice vacío y cambios limitados a los seis archivos autorizados. Durante la preparación inicial no se realizó commit ni push. La instrucción posterior de cierre autoriza versionarlos selectivamente tras revisar sus contenidos completos y ejecutar `git diff --cached --check`, seguido de `git push origin main` sin forzar ni reescribir el historial y comprobación final de publicación y sincronización. Los avisos de permisos del archivo global de exclusiones y conversiones LF/CRLF se informan, sin modificar configuración ni aplicar soluciones destructivas.

## 24. Referencias y documentos de apoyo

- Yang, Q.; Liu, Y.; Cheng, Y.; Kang, Y.; Chen, T.; Yu, H. (2019). *Federated Learning*. Morgan & Claypool Publishers. DOI existente `10.2200/S00960ED2V01Y201910AIM043`; clave `2019YangFederated`. Los localizadores recogidos en §1.1 de este apunte se recuperan de las comprobaciones anteriores mediante ChatGPT según el usuario.
- Luzón et al. (2024). *A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends*. IEEE/CAA Journal of Automatica Sinica, 11(4), 824–850. DOI existente `10.1109/JAS.2024.124215`; clave `luzonTutorialFederatedLearning2024`. Uso de las secciones previamente documentadas, sin localizadores nuevos.
- Claves existentes de antecedentes pendientes de revisión detallada: `pmlr-v54-mcmahan17a`, `NEURIPS2020_564127c0` y `pmlr-v119-karimireddy20a`. No se añade ni modifica BibTeX por su mera mención.
- [Síntesis de semana 2](../semana2/semana_02_dia_05.md), [borrador de fundamentos](../semana2/fundamentos_memoria_borrador.md) y [matriz de literatura](../../papers/literature-matrix.csv): evidencia y pendientes, no memoria final ni estado del arte completado.
