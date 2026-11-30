# Semana 2 — Día 3: Client drift y supuestos de FedAvg

**Fase:** Fundamentos\
**Fecha planificada:** 02/12/2026\
**Fecha real de realización:** 30/11/2026\
**Tema:** Aprendizaje federado síncrono con heterogeneidad computacional y cantidades desiguales de entrenamiento local.

## 1. Objetivos y fuentes

Esta jornada enlaza la función objetivo estudiada el día 1 con las actualizaciones SGD locales del día 2. Se pretende comprender por qué las trayectorias locales pueden separarse de la trayectoria que seguiría un optimizador centralizado, distinguir ese fenómeno del cambio de ponderación asociado al trabajo local desigual y elaborar un mapa de las condiciones que se deben controlar al experimentar con FedAvg.

Fuentes de la jornada:

- Luzón et al. (2024), sección III, pp. 826–829 (pp. 3–6 del PDF): flujo de trabajo, arquitecturas, categorías y privacidad. Sección VIII-B, p. 843 (p. 20 del PDF): mención explícita del *client drift* y referencia [93] a SCAFFOLD.
- Yang et al. (2019), sección 4.3.2, pp. 58–60 (pp. 78–80 del PDF), algoritmo 4.1: bucles de entrenamiento local, ponderación y agregación. Lectura de continuidad de la jornada anterior.
- McMahan et al. (2017): artículo original de FedAvg, ya incorporado a la bibliografía.
- Karimireddy et al. (2020), SCAFFOLD: ficha editorial y resumen; motivación relacionada con la deriva local ante datos heterogéneos.
- Wang et al. (2020), FedNova: ficha editorial y resumen; motivación relacionada con la inconsistencia del objetivo en optimización federada heterogénea.

SCAFFOLD y FedNova ya están importados en Zotero y tienen sus PDF adjuntos. Únicamente queda pendiente su lectura detallada, incluidos sus algoritmos y teoremas, correspondiente a jornadas posteriores de revisión del estado del arte. Las derivaciones de SGD, los ejemplos cuadráticos y la matriz de escenarios de estos apuntes son elaboraciones didácticas propias bajo supuestos explícitos, no reproducciones de resultados experimentales ni demostraciones generales de esos artículos. La fecha real indica el inicio de la jornada, no certifica que las lecturas y la autoevaluación hayan finalizado.

## 2. Elementos del aprendizaje federado y alcance del TFG

### 2.1. Flujo de trabajo (Luzón, III-A)

En una arquitectura cliente-servidor, una ronda típica comprende la selección de participantes y distribución del modelo global, el entrenamiento sobre los datos de cada cliente, el envío de modelos o actualizaciones locales y la agregación en el servidor. El resultado se convierte en el punto de partida de la siguiente ronda. El tutorial también contempla estrategias de actualización local diferentes de la sustitución completa, por ejemplo para personalizar modelos; no serán el objeto inicial del TFG.

Cada cliente puede poseer un conjunto de datos diferente. Incluso si todos utilizan una arquitectura común, pueden existir diferencias de hiperparámetros, de capacidad de cálculo y de cantidad de trabajo. Compartir parámetros en vez de datos brutos reduce la necesidad de centralizar datos, pero no garantiza privacidad absoluta: las actualizaciones pueden revelar información.

### 2.2. Arquitecturas y categorías (III-B y III-C)

- **Cliente-servidor:** un coordinador mantiene el modelo global y combina las contribuciones. Es el escenario inicial propuesto para aislar el efecto de la agregación.
- **Peer-to-peer:** los nodos intercambian información entre sí sin depender necesariamente de un único coordinador. Introduce cuestiones de topología y comunicación que quedan fuera del alcance inicial.
- **Horizontal FL (HFL):** los clientes trabajan con espacios de características compatibles y diferentes ejemplos. Por ejemplo, varios hospitales con las mismas variables clínicas registradas para distintos pacientes. El hecho de compartir esquema de características no implica que los ejemplos sigan la misma distribución.
- **Vertical FL (VFL):** distintos participantes disponen de diferentes características de entidades compartidas. Requiere mecanismos distintos para entrenar conjuntamente.

Se propone estudiar HFL, arquitectura cliente-servidor y agregación síncrona, con un modelo de estructura común y reemplazo del modelo local al inicio de la ronda. El carácter síncrono significa que el servidor agrega en puntos de sincronización definidos, no necesariamente que espere a todos los clientes existentes ni que todos hayan realizado el mismo número de pasos. Para las derivaciones de hoy se supone participación completa y recepción de todos los resultados. Las decisiones experimentales definitivas requieren validación con el tutor.

### 2.3. Privacidad (III-D)

El tutorial contempla mecanismos como computación multipartita segura, cifrado homomórfico y privacidad diferencial. Estas técnicas abordan problemas distintos de la heterogeneidad computacional. No se presupone su implementación; si se incorporaran, sus costes y posibles efectos sobre la optimización deberían controlarse. No se debe afirmar que el sistema es formalmente privado solo por ser federado.

## 3. Recordatorio matemático: objetivo y agregación

Sea $K$ el número de clientes, $n_k>0$ el tamaño de su conjunto de datos, $N=\sum_{k=1}^K n_k$ y $p_k=n_k/N$. El objetivo global es:

$$
F(w)=\sum_{k=1}^K p_kF_k(w),\qquad
F_k(w)=\frac{1}{n_k}\sum_{j=1}^{n_k}\ell(w;x_{k,j},y_{k,j}).
$$

El gradiente global, si las pérdidas son diferenciables, es la media ponderada de los gradientes locales calculados en **el mismo punto**:

$$
\nabla F(w)=\sum_{k=1}^K p_k\nabla F_k(w).
$$

Sea $S_t\ne\varnothing$ el conjunto seleccionado en la ronda $t$. En la variante de FedAvg que normaliza por las muestras de los participantes, suponiendo que todos devuelven su resultado:

$$
q_k^t=\frac{n_k}{\sum_{h\in S_t}n_h},\qquad
w^{t+1}=\sum_{k\in S_t}q_k^tw_k^t=w^t+\sum_{k\in S_t}q_k^t\delta_k^t.
$$

Aquí $w_k^t=w_{k,\tau_k^t}^t$ es el modelo local final y $\delta_k^t=w_k^t-w^t$. La notación $w_{k,s}^t$ representa el modelo después de $s$ pasos. Con participación completa, $q_k^t=p_k$. Con participación parcial no tienen por qué coincidir; tampoco se garantiza insesgadez del gradiente global solo por normalizar los pesos.

Para SGD sin momentum, con tasa común constante $\eta>0$, el cliente empieza en $w_{k,0}^t=w^t$ y realiza:

$$
w_{k,s+1}^t=w_{k,s}^t-\eta g_{k,s}^t,\qquad
\delta_k^t=-\eta\sum_{s=0}^{\tau_k^t-1}g_{k,s}^t.
$$

El número de pasos $\tau_k^t$ es entero no negativo; si es cero, la suma es vacía y la actualización es cero. Para simplificar los ejemplos siguientes, se empleará descenso por gradiente completo determinista, es decir, $g_{k,s}^t=\nabla F_k(w_{k,s}^t)$, sin ruido de minibatches. Esto permite estudiar los efectos sin confundirlos con ruido estocástico.

## 4. Qué es el client drift

### 4.1. Intuición y origen

Luzón et al. relacionan el *client drift* con las dificultades de convergencia ante datos heterogéneos. Karimireddy et al. estudian ese problema en SCAFFOLD. En términos intuitivos, cada cliente entrena para reducir **su propia pérdida**, no dispone del gradiente global y puede seguir una dirección diferente de la conveniente para el conjunto de clientes. Cuando realiza múltiples pasos sin consultar al servidor, esa diferencia puede acumularse y repercutir sobre la actualización agregada.

No se requiere que todos los gradientes locales apunten en direcciones opuestas: basta con que las trayectorias o sus magnitudes difieran de forma relevante. Una heterogeneidad estadística puede aparecer aunque todos tengan el mismo número de muestras, utilicen el mismo hardware y realicen las mismas épocas. Los objetivos locales pueden tener mínimos distintos, curvaturas distintas o ambas cosas. Los gradientes también pueden diferir por variación muestral o ruido de SGD, incluso bajo un diseño IID; no todo desacuerdo estocástico constituye el mismo fenómeno sistemático que se analiza bajo objetivos heterogéneos.

Un gran desplazamiento local no es por sí solo una medida inequívoca de client drift: si todos tienen exactamente el mismo objetivo y siguen la misma trayectoria, pueden alejarse mucho de $w^t$ sin desviarse unos de otros ni de una trayectoria centralizada equivalente. El término no es sinónimo de falta de capacidad computacional, de sobreajuste local ni de cambios de distribución en el tiempo (*concept drift*).

### 4.2. Por qué importa que los gradientes se calculen en puntos diferentes

Con participación completa, gradientes completos y un solo paso por cliente:

$$
w^{t+1}=w^t-\eta\sum_k p_k\nabla F_k(w^t)=w^t-\eta\nabla F(w^t).
$$

Esta igualdad es exacta incluso si los objetivos locales son distintos. La heterogeneidad estadística no invalida automáticamente FedAvg. La clave es que todos evalúan el gradiente en el mismo punto y aplican el mismo paso.

Con dos pasos, en cambio:

$$
w^{t+1}=w^t-\eta\sum_k p_k\left[\nabla F_k(w^t)+\nabla F_k(w^t-\eta\nabla F_k(w^t))\right].
$$

Un optimizador centralizado que realice dos pasos evalúa el segundo gradiente en $z=w^t-\eta\nabla F(w^t)$, un punto común. FedAvg evalúa cada segundo gradiente en un punto local distinto. Por ello, ambas actualizaciones no son generalmente iguales. Pueden coincidir en casos especiales; no es correcto afirmar que múltiples pasos siempre degradan el resultado.

### 4.3. Una descomposición didáctica

Para un cliente determinista con $\tau_k^t>0$, se puede sumar y restar el gradiente local en el punto inicial:

$$
\delta_k^t=-\eta\tau_k^t\nabla F_k(w^t)-\eta\sum_{s=0}^{\tau_k^t-1}[\nabla F_k(w_{k,s}^t)-\nabla F_k(w^t)].
$$

El primer término expresa la dirección inicial multiplicada por el número de pasos; el segundo recoge la evolución del gradiente durante la trayectoria local. Es una identidad algebraica, no una definición universal del client drift. Tampoco el segundo término es necesariamente un error: el gradiente de una trayectoria centralizada también evoluciona.

Si se quiere comparar con una referencia centralizada determinista, se puede definir $z_0=w^t$ y $z_{s+1}=z_s-\eta\nabla F(z_s)$. Para una comparación de igual número de pasos, la distancia $\|w_{k,s}^t-z_s\|$ cuantifica cuánto se separa el cliente de esa referencia. Es un diagnóstico didáctico; no se presupone que el servidor real conozca los gradientes globales ni que esa métrica sea la única definición empleada en la literatura.

## 5. Ejercicio 1: deriva local con el mismo trabajo

### 5.1. Planteamiento

Dos clientes tienen igual peso $p_A=p_B=1/2$, diferentes pérdidas escalares y el mismo presupuesto de dos pasos de gradiente completo. Las funciones son:

$$
F_A(w)=\tfrac12(w+2)^2,\qquad F_B(w)=(w-1)^2.
$$

El mínimo de A está en $-2$ y el de B en $1$. Sus curvaturas son 1 y 2. Las funciones se eligen con fines didácticos; no representan un dataset real. El modelo global inicial es $w^t=0$ y $\eta=0{,}1$.

Los gradientes son $\nabla F_A(w)=w+2$ y $\nabla F_B(w)=2(w-1)$. Por tanto:

$$
\nabla F(w)=\tfrac12(w+2)+\tfrac12\,2(w-1)=1{,}5w.
$$

El mínimo global único es $w^*=0$. Hemos empezado exactamente en él para hacer evidente cualquier movimiento que se aparte del óptimo. Un optimizador centralizado permanece en cero porque su gradiente es cero.

### 5.2. Cálculo paso a paso

| Estado | Cliente A | Cliente B |
|---|---:|---:|
| Inicial | 0 | 0 |
| Gradiente inicial | 2 | -2 |
| Después del primer paso | -0,2 | 0,2 |
| Gradiente en el nuevo punto | 1,8 | -1,6 |
| Después del segundo paso | -0,38 | 0,36 |

En A, el segundo paso es $-0{,}2-0{,}1(1{,}8)=-0{,}38$. En B, el segundo paso es $0{,}2-0{,}1(-1{,}6)=0{,}36$. El servidor agrega:

$$
w^{t+1}=\frac{-0{,}38+0{,}36}{2}=-0{,}01.
$$

Tras un solo paso, la media de los modelos habría sido cero. Tras dos pasos, ya no lo es. Las trayectorias locales se han separado y sus segundos gradientes no se cancelan completamente. El objetivo global es $F(w)=0{,}75w^2+1{,}5$, de modo que $F(0)=1{,}5$ y $F(-0{,}01)=1{,}500075$. Aunque las pérdidas locales disminuyen en sus respectivas trayectorias, la agregación produce aquí un pequeño aumento de la pérdida global.

**Conclusión:** es posible observar efectos de deriva local sin diferencias en el número de pasos ni en la velocidad de procesamiento. Este contraejemplo no demuestra que FedAvg siempre aumente la pérdida ni cuantifica un efecto sobre una red neuronal.

## 6. Trabajo local desigual e inconsistencia del objetivo

### 6.1. Influencia de los pasos en FedAvg

Retomamos la identidad del día 2, con participación completa y SGD de tasa común:

$$
w^{t+1}=w^t-\eta\sum_k p_k\sum_{s=0}^{\tau_k^t-1} g_{k,s}^t.
$$

Para clientes con $\tau_k^t>0$, definimos su gradiente medio de trayectoria $\bar g_k^t=(1/\tau_k^t)\sum_s g_{k,s}^t$. Entonces, omitiendo los clientes de cero pasos del sumatorio (sus contribuciones son nulas):

$$
w^{t+1}=w^t-\eta\sum_{k:\tau_k^t>0}p_k\tau_k^t\bar g_k^t.
$$

Es una igualdad exacta. Aunque el peso de agregación del modelo siga siendo $p_k$, el número de pasos multiplica el gradiente medio de trayectoria. Esto no implica que el cliente que realiza cuatro pasos tenga siempre cuatro veces la magnitud de actualización de otro: los gradientes pueden cambiar de dirección y magnitud durante el entrenamiento.

Sea $\bar\tau^t=\sum_k p_k\tau_k^t>0$. Con $\alpha_k^t=p_k\tau_k^t/\bar\tau^t$, los coeficientes $\alpha_k^t$ suman uno y son cero para clientes sin pasos. La actualización puede reescribirse como una media de gradientes de trayectoria escalada por $\eta\bar\tau^t$. No es una modificación del peso oficial de FedAvg, sino otra representación algebraica de su efecto.

Si los desplazamientos locales son suficientemente pequeños y los gradientes completos cambian poco, $\bar g_k^t\approx\nabla F_k(w^t)$, y en ese caso:

$$
w^{t+1}\approx w^t-\eta\bar\tau^t\sum_k\alpha_k^t\nabla F_k(w^t).
$$

Para pesos y presupuestos fijos e independientes de $w$, esta aproximación se corresponde con el gradiente de $\widetilde F(w)=\sum_k\alpha_k F_k(w)$, que no tiene por qué coincidir con $F(w)$. Si las cantidades de trabajo dependen del estado del modelo, no se puede concluir sin más que exista un único objetivo sustituto fijo. Y para pasos finitos, la aproximación de gradientes iniciales puede resultar insuficiente. Wang et al. (2020) estudian formalmente la inconsistencia del objetivo y presentan FedNova como método de normalización; aquí solo se introduce su motivación.

## 7. Ejercicio 2: mismos pesos, diferente trabajo local

### 7.1. Planteamiento y referencia global

Usamos dos pérdidas con la misma curvatura y mínimos distintos:

$$
F_A(w)=\tfrac12(w+2)^2,\qquad F_B(w)=\tfrac12(w-2)^2.
$$

Ambos clientes tienen igual número de muestras; por ello $p_A=p_B=1/2$. El objetivo es $F(w)=\tfrac12w^2+2$, cuyo mínimo es $w^*=0$. La tasa de aprendizaje es $0{,}1$ y ambos comienzan en cero. Nuevamente se usa gradiente completo, sin ruido ni costes de comunicación.

Si A y B realizan el mismo número de pasos, sus trayectorias son simétricas desde cero y la media permanece en cero. Que se separen entre sí no significa necesariamente que la agregación se aleje del óptimo. Ahora asignamos un paso a A y cuatro a B, por ejemplo por capacidades computacionales diferentes dentro de un límite de tiempo. No se modifican ni los datos ni los pesos del objetivo entre ambos escenarios.

### 7.2. Cálculo de las trayectorias

| Paso | A (lento) | B (rápido) |
|---|---:|---:|
| 0 | 0 | 0 |
| 1 | -0,2 (final) | 0,2 |
| 2 | — | 0,38 |
| 3 | — | 0,542 |
| 4 | — | 0,6878 (final) |

Para A, $w_{A,1}^t=0-0{,}1(0+2)=-0{,}2$. Para B, el gradiente es $w-2$. Sus cuatro actualizaciones son:

- $0-0{,}1(0-2)=0{,}2$.
- $0{,}2-0{,}1(0{,}2-2)=0{,}38$.
- $0{,}38-0{,}1(0{,}38-2)=0{,}542$.
- $0{,}542-0{,}1(0{,}542-2)=0{,}6878$.

FedAvg pondera los modelos finales por igual:

$$
w^{t+1}=\tfrac12(-0{,}2)+\tfrac12(0{,}6878)=0{,}2439.
$$

El servidor se mueve hacia el óptimo de B, aunque el objetivo global estaba minimizado al inicio. La pérdida global aumenta de 2 a $2+0{,}5(0{,}2439)^2=2{,}029743605$. Obsérvese que el gradiente inicial de B tiene la misma magnitud que el de A, pero B realiza más pasos. El desplazamiento de B es aproximadamente 3,439 veces el de A en magnitud, no exactamente cuatro, porque el gradiente se reduce a medida que se acerca a su mínimo local.

### 7.3. Qué sucede si repetimos las rondas

En estas cuadráticas, un cliente con mínimo $c_k$ realiza un paso dado por $w_{k,s+1}=0{,}9w_{k,s}+0{,}1c_k$. Por recurrencia, tras $\tau_k$ pasos:

$$
w_k^t=0{,}9^{\tau_k}w^t+(1-0{,}9^{\tau_k})c_k.
$$

Se comprueba sustituyendo $\tau_k=1$ y aplicando la recurrencia una vez más para pasar de $\tau_k$ a $\tau_k+1$. Con $c_A=-2$, $c_B=2$, $\tau_A=1$ y $\tau_B=4$, la agregación exacta es:

$$
w^{t+1}=0{,}77805w^t+0{,}2439.
$$

El coeficiente de $w^t$ tiene valor absoluto menor que uno, por lo que esta recurrencia converge al punto fijo que satisface $w^{t+1}=w^t$:

$$
w_{\mathrm{fijo}}=\frac{0{,}2439}{1-0{,}77805}\approx1{,}098896.
$$

No coincide con $w^*=0$. Esto demuestra un caso concreto donde la convergencia a un punto fijo no implica optimizar correctamente el objetivo original. El análisis es exacto para estas cuadráticas, estos presupuestos constantes y esta tasa de aprendizaje; no se extrapola como teorema general de convergencia de FedAvg.

La aproximación de gradiente inicial de la sección 6 asignaría coeficientes $\alpha_A=1/5$ y $\alpha_B=4/5$; el mínimo de ese objetivo aproximado sería $1{,}2$. No coincide exactamente con $1{,}098896$ porque la trayectoria local modifica los gradientes. En este ejemplo particular, los coeficientes efectivos del objetivo cuadrático exacto son proporcionales a $p_k(1-0{,}9^{\tau_k})$, no a $p_k\tau_k$.

## 8. Diferencias conceptuales: no confundir los fenómenos

| Concepto | Qué describe | Ejemplo o consecuencia |
|---|---|---|
| Heterogeneidad estadística | Diferencias entre los datos o los objetivos locales | Gradientes o mínimos locales diferentes |
| Heterogeneidad computacional | Diferencias en capacidad de cálculo o velocidad | Un cliente tarda más en ejecutar los mismos pasos |
| Trabajo local desigual | Diferentes cantidades de actualizaciones o ejemplos procesados | $\tau_A=1$, $\tau_B=4$ |
| Client drift | Separación de trayectorias locales respecto de una referencia global, con especial interés en la heterogeneidad de objetivos | Segundo paso evaluado en puntos distintos |
| Inconsistencia del objetivo | El procedimiento puede favorecer una solución distinta de la del objetivo global deseado | Punto fijo de la sección 7 |
| Straggler | Participante cuyo resultado se retrasa respecto de los demás | Aumenta la espera si el protocolo exige su resultado |

Son fenómenos relacionados, pero ninguno es automáticamente equivalente a otro. La heterogeneidad computacional solo produce trabajo desigual si la política de entrenamiento u otras condiciones hacen que cambie el número de pasos, por ejemplo con presupuestos temporales. Si $F_k=F$ para todos y los gradientes son deterministas, con presupuestos iguales y tasa común las trayectorias coinciden. Si los presupuestos difieren, los modelos finales pueden estar en puntos diferentes de la misma trayectoria, pero la reponderación de objetivos idénticos no cambia su mínimo. Esto no garantiza que cualquier dinámica o tasa de aprendizaje converja.

También es posible que un algoritmo tenga errores de optimización o converja a un punto distinto del óptimo por causas diferentes de las cantidades desiguales de entrenamiento, como ilustra el ejercicio 1. Por ello, los diagnósticos deben especificar la causa estudiada y la referencia de comparación.

## 9. Mapa de supuestos de FedAvg frente al TFG

La siguiente matriz distingue el funcionamiento de la variante básica analizada de las condiciones de control propuestas para los experimentos. No se presenta como un listado de requisitos universales de FedAvg ni como una caracterización completa de sus teoremas de convergencia.

| Dimensión | FedAvg básico / condición analizada | Situación en el TFG | Control propuesto (provisional) |
|---|---|---|---|
| Arquitectura | Coordinador y clientes | Cliente-servidor | Mantener fija |
| Sincronización | Agregación por rondas | Síncrona | Mantener fija y explicitar política de espera |
| Inicialización | Los participantes parten de un modelo global común dentro de una misma ronda; este modelo evoluciona entre rondas | Modelo inicial compartido por los participantes de cada ronda | Misma inicialización global entre comparaciones y semillas controladas |
| Modelo | Parámetros compatibles para promediarlos | Arquitectura común | Mantener fija |
| Objetivo | Ponderación por muestras | Optimizar $F(w)$ | Mantener fijos los datos y pesos $p_k$ entre comparaciones |
| Participación | Puede ser parcial | Completa al inicio como control | Introducir participación parcial después, si procede |
| Datos | No requiere IID como condición de ejecución | IID aproximado y non-IID como factor experimental posible | Separar de capacidad y presupuesto local |
| Cantidad de datos | Puede variar | Control inicial con cantidades iguales | Variar por separado si se estudia quantity skew |
| Optimizador local | SGD en la derivación | SGD inicial propuesto | Misma tasa, batch y regla del último lote |
| Trabajo local | Un número común de épocas no garantiza pasos iguales | Número de pasos desigual como variable de interés | Registrar $\tau_k^t$ real por cliente y ronda |
| Capacidad de cálculo | No se corrige explícitamente mediante la media ponderada | Perfiles de velocidad heterogéneos | Definir cómo se simulan o miden |
| Agregación | Promedio por número de muestras de participantes | Baseline de referencia | Comparar alternativas sin alterar inadvertidamente el objetivo |
| Coste temporal | Menos rondas no implica menos tiempo total | Eficiencia temporal relevante | Medir o modelar tiempos de cálculo, comunicación y espera |
| Calidad | La pérdida local no certifica calidad global | Pérdida/precisión global y convergencia | Comparar a presupuesto equivalente o calidad objetivo común |
| Privacidad y seguridad | No garantizadas por compartir solo modelos | Fuera del alcance inicial | No introducir mecanismos extra sin justificar y medir sus costes |

### 9.1. Matriz de cuatro escenarios

| | Trabajo local igual | Trabajo local desigual |
|---|---|---|
| Objetivos locales similares (aprox. IID) | Control de referencia | Aísla el efecto del presupuesto local en condiciones aproximadamente homogéneas |
| Objetivos locales diferentes (non-IID) | Estudia el efecto de la heterogeneidad estadística | Estudia la interacción entre ambos factores |

Las etiquetas IID/non-IID son una simplificación experimental: una partición aleatoria no asegura igualdad exacta de objetivos empíricos. La matriz puede complementarse con una condición de velocidades heterogéneas y pasos iguales para separar el efecto temporal de la desigualdad de trabajo. No se fija todavía dataset, modelo, distribución Dirichlet, número de clientes, semillas ni método novedoso.

La pregunta que se deriva es cómo diseñar y evaluar una regla de agregación cuando los clientes pueden realizar trabajo desigual, procurando conservar el objetivo global y mejorar el compromiso entre calidad y tiempo. No es una afirmación de novedad ni se declara superioridad de una estrategia. FedNova ya estudia la inconsistencia del objetivo, por lo que cualquier futura contribución deberá diferenciarse de ese y otros métodos existentes.

## 10. Notación adicional

| Símbolo | Significado |
|---|---|
| $z_s$ | Modelo de referencia centralizado después de $s$ pasos, desde $w^t$ |
| $\bar g_k^t$ | Gradiente medio de la trayectoria local, definido si $\tau_k^t>0$ |
| $\bar\tau^t$ | Número de pasos medio ponderado por $p_k$ |
| $\alpha_k^t$ | Coeficiente proporcional a $p_k\tau_k^t$, normalizado si $\bar\tau^t>0$ |
| $\widetilde F$ | Objetivo reponderado de la aproximación de gradientes iniciales y coeficientes fijos |
| $w^*$ | Minimizador global en los ejemplos cuadráticos |
| $c_k$ | Mínimo de la cuadrática de curvatura unidad del cliente $k$ (ejercicio 2); no redefine $a_k$, usado el día 2 para el número de épocas completas |
| $w_{\mathrm{fijo}}$ | Punto fijo de la recurrencia de agregación del ejercicio 2 |

Se conservan $w^t,w_{k,s}^t,w_k^t,\delta_k^t,\eta,p_k,q_k^t,S_t,n_k,N$ y $\tau_k^t$ con los significados de los días 1 y 2.

## 11. Autoevaluación

1. ¿Por qué dos clientes con el mismo número de muestras pueden tener gradientes diferentes? Porque sus distribuciones, ejemplos u objetivos empíricos pueden diferir.
2. ¿Por qué un único paso completo por cliente reproduce un paso global en las condiciones de la sección 4? Porque todos los gradientes se evalúan en el mismo punto y se combinan con los pesos del objetivo.
3. ¿Qué cambia al realizar el segundo paso? Cada cliente evalúa el gradiente en su propio modelo actualizado.
4. ¿Puede haber client drift con el mismo número de pasos? Sí; el ejercicio 1 ilustra trayectorias y una agregación diferentes de la referencia centralizada.
5. ¿Puede haber heterogeneidad de velocidad sin trabajo local desigual? Sí, con número fijo de pasos y diferentes tiempos de ejecución.
6. ¿Por qué un cliente con cuatro pasos no ejerce necesariamente cuatro veces el desplazamiento de otro? Porque los gradientes cambian a lo largo de la trayectoria.
7. ¿Qué significa inconsistencia del objetivo? Que la dinámica de optimización puede favorecer una solución distinta de la del objetivo global deseado.
8. ¿La convergencia de un modelo implica que ha minimizado el objetivo correcto? No; la sección 7 proporciona un punto fijo distinto del mínimo global.
9. ¿Es FedAvg incapaz de ejecutarse sobre datos non-IID? No; su ejecución y sus garantías o rendimiento de convergencia son cuestiones distintas.
10. ¿Qué factores se propone separar experimentalmente? Distribución de datos, cantidad de datos, trabajo local, capacidad de cálculo y política de participación/sincronización, entre otros.

## 12. Referencias bibliográficas

Referencias ya presentes en Zotero según el cierre del día 2:

- Luzón et al. (2024). *A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends*. IEEE/CAA Journal of Automatica Sinica. DOI: 10.1109/JAS.2024.124215. Clave: `luzonTutorialFederatedLearning2024`.
- Yang et al. (2019). *Federated Learning*. Morgan & Claypool Publishers. DOI: 10.2200/S00960ED2V01Y201910AIM043. ISBN electrónico: 9781681736983. Clave: `2019YangFederated`.
- McMahan et al. (2017). *Communication-Efficient Learning of Deep Networks from Decentralized Data*. AISTATS, PMLR 54, 1273–1282. https://proceedings.mlr.press/v54/mcmahan17a.html. Clave: `pmlr-v54-mcmahan17a`.

Referencias complementarias de esta jornada, ya importadas en Zotero con sus PDF adjuntos; únicamente queda pendiente su lectura detallada en jornadas posteriores:

- Karimireddy, S. P., Kale, S., Mohri, M., Reddi, S., Stich, S., y Suresh, A. T. (2020). *SCAFFOLD: Stochastic Controlled Averaging for Federated Learning*. ICML, PMLR 119, 5132–5143. https://proceedings.mlr.press/v119/karimireddy20a.html. Clave: `pmlr-v119-karimireddy20a`.
- Wang, J., Liu, Q., Liang, H., Joshi, G., y Poor, H. V. (2020). *Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization*. NeurIPS 2020. https://proceedings.neurips.cc/paper/2020/hash/564127c03caab942e503ee6f810f54fd-Abstract.html. Clave: `NEURIPS2020_564127c0`.

La revisión de los textos completos de los dos artículos complementarios y la verificación de sus resultados teóricos quedan reservadas para la fase bibliográfica. No se ha ejecutado ningún experimento ni se ha implementado algoritmo alguno durante esta elaboración didáctica.
