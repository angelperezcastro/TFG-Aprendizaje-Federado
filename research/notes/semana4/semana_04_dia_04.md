# Semana 4 — Día 4: Ficha técnica de FedNova y trabajo local desigual

**Fase** — Revisión bibliográfica y preparación de la propuesta.
**Planificación v2.1** — Jornada 19, planificada para el 17/12/2026 y realizada el 04/12/2026. Dedicación prevista de tres horas, sin medición de duración.
**Commit de partida** — `393968020ebabc251a516d2cdafdde79f7842969`.
**Estado** — Día 19 cerrado documentalmente tras aprobar la actualización científica. Implementación, reproducción, autoevaluación individual y versionado pendientes.

**Resumen ejecutivo.** FedNova divide cada actualización por un factor que depende del solver. Después combina las direcciones con los pesos estadísticos y aplica una escala global por separado. Esto elimina el término de inconsistencia por ponderaciones en el análisis del artículo. La deriva local puede persistir. En las cuadráticas de los días 17 y 18, con $\eta=1/2$, el punto fijo exacto de FedNova es $14/19$ frente al óptimo $1$. Al tomar $\eta\to0^+$ después de converger para cada tasa y mantener los pasos fijos, ese punto fijo tiende a $1$, mientras el de FedAvg tiende a $3/2$. FedNova es un baseline candidato prioritario para caracterizar el efecto de los pasos desiguales. La asignación de trabajo y el tiempo hasta una calidad común siguen abiertos.

## 1. Fuentes y alcance de la revisión

Wang, Jianyu, Liu, Qinghua, Liang, Hao, Joshi, Gauri y Poor, H. Vincent (2020). *Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization*. *Advances in Neural Information Processing Systems*, 33, 7611–7623. Clave Better BibTeX `NEURIPS2020_564127c0`. El identificador arXiv:2007.07481 corresponde al preprint. Las garantías y los resultados atribuidos a la publicación se toman de la edición oficial de NeurIPS. [Publicación oficial][ne], [artículo][p], [suplemento][s].

Se leyeron las 13 páginas del artículo y las 20 del suplemento, incluidas las secciones A–I. Se cotejaron visualmente las figuras, la tabla 1 y las ecuaciones relevantes. **P** designa página del PDF del artículo y **S** página del PDF del suplemento. Ambos se cuentan desde 1. El suplemento imprime páginas 14–33. Se aplicó la skill [literature-audit][skill] y se reutilizaron las convenciones de participación parcial, las cuadráticas y el diseño provisional del TFG. [Día 17, FedAvg][avg], [día 18, FedProx][prox].

El cotejo de la versión pública fijó el commit `47b4e096dfb19dc43c728896fff335a5befb645d`. Los cuatro archivos coincidieron byte a byte con los servidos por `master` al verificar la versión. La consulta inicial usó enlaces de rama y no registró SHA. Queda por comprobar qué versión se ejecutó para producir los resultados históricos. El código se consultó por lectura estática. [Commit][commit], [entrenamiento][train], [lanzamientos][launch], [partición][util], [optimizador][optim].

| Tipo de contenido | Procedencia |
|---|---|
| Evidencia original | Afirmaciones, formulaciones y resultados del artículo y del suplemento oficiales. |
| Derivación propia | Reconstrucción algebraica o interpretación matemática, identificada como tal. |
| Ejercicio didáctico | Caso propio que aísla un mecanismo. Los cinco ejercicios se comprobaron en memoria con fracciones exactas. |
| Auditoría técnica propia | Comprobación de fórmulas o condiciones del texto. No se ha comprobado su originalidad en literatura posterior. |
| Recomendación candidata | Propuesta de diseño aún pendiente de validación. |
| Pendiente | Aspecto que requiere verificación documental, matemática o experimental posterior. |

Valoraciones externas comunicadas por el usuario: **9,7/10** del informe técnico y **9,9/10** de la propuesta bibliográfica. Ambas valoran documentos. La autoevaluación individual sigue pendiente.

## 2. Motivación y problema científico

| Dimensión | Qué describe | Ejemplo |
|---|---|---|
| Capacidad computacional | Velocidad o recursos para ejecutar trabajo. | Dos clientes tardan tiempos diferentes con el mismo minibatch. |
| Trabajo realizado | Pasos, épocas, minibatches o ejemplos efectivamente procesados. | Las mismas épocas pueden contener más pasos en un cliente con más muestras. |
| Progreso de optimización | Desplazamiento o mejora que produce el solver. | Dos clientes dan igual número de pasos con tasas o momentum diferentes. |
| Deriva local | Diferencia entre gradientes en la trayectoria y en el modelo global inicial. | Después de varios pasos se evalúa $\nabla F_i$ en puntos distintos de $x^t$. |
| Inconsistencia del objetivo | Diferencia entre la mezcla inducida por la agregación y la mezcla estadística deseada. | El promedio convencional con SGD induce pesos proporcionales a $p_i\tau_i$. |
| Sesgo de la solución | Separación entre un punto fijo o límite de la dinámica y el óptimo de referencia. | Las cuadráticas tienen óptimo $1$ y algunos mapas se estabilizan en otro punto. |
| Eficiencia temporal | Tiempo físico o virtual hasta una calidad común. | Un método puede necesitar menos rondas y tener rondas de mayor duración. |

El artículo motiva el problema a partir de tamaños locales, velocidades, disponibilidad y solvers que acumulan el gradiente de modo distinto. Igualar los pasos puede corregir la ponderación con SGD homogéneo. Si se exige que todos completen ese trabajo, los rápidos pueden esperar ociosos al más lento. Reducir el presupuesto al mínimo común también iguala pasos, con menos trabajo disponible. El original aporta un caso cuadrático, un marco que separa dirección y escala, cotas para el sustituto y el objetivo global y la regla normalizada FedNova. FedProx puede amortiguar la ponderación inducida por el trabajo y alterar también la escala de avance. Una política de esperas o de asignación de pasos es una decisión adicional. [Artículo, P1–4, §§1–3 y figura 1][p1].

## 3. Marco general de optimización

### 3.1. Objetivo, diferencias locales y dirección

Para $m$ clientes, $n_i=|\mathcal D_i|>0$, $n=\sum_i n_i$ y $x\in\mathbb R^d$, la ecuación (1) define

$$
F(x)=\sum_{i=1}^{m}p_iF_i(x),\qquad
p_i=\frac{n_i}{n},\qquad F_i(x)=\frac{1}{n_i}\sum_{\xi\in\mathcal D_i}\ell_i(x;\xi).
$$

En la ronda $t$ el cliente empieza en $x_i^{t,0}=x^t$ y ejecuta $\tau_i$ pasos. Se omite el índice de ronda de los coeficientes cuando queda claro.

$$
\begin{aligned}
\Delta_i&=x_i^{t,\tau_i}-x^t=-\eta G_i a_i,\\
G_i&=[g_i(x_i^{t,0};\xi_{i0}),\ldots,g_i(x_i^{t,\tau_i-1};\xi_{i,\tau_i-1})]
       \in\mathbb R^{d\times\tau_i},\\
a_i&=(a_{i0},\ldots,a_{i,\tau_i-1})^\top\in\mathbb R_{\ge0}^{\tau_i},
\qquad s_i=\|a_i\|_1,\\
d_i&=\frac{G_i a_i}{s_i}=-\frac{\Delta_i}{\eta s_i}\qquad(s_i>0).
\end{aligned}
$$

$\eta>0$ es una tasa de referencia. $a_i$ recoge cuánto contribuye cada gradiente previo a la diferencia final. La enumeración hasta $\tau_i-1$ da $\tau_i$ columnas y concuerda con la suma de SGD y con S4, ec. (46). P5 parece terminar la lista en $\tau_i$ pese a declarar dimensión $d\times\tau_i$.

Con coeficientes fijados en la ronda, el ruido estocástico tiene media condicional cero paso a paso bajo los supuestos del análisis. La parte de gradiente completo es $h_i=s_i^{-1}\sum_k a_{ik}\nabla F_i(x_i^{t,k})$. Generalmente $\mathbb E[d_i\mid x^t]$ difiere de $\nabla F_i(x^t)$ porque $h_i$ evalúa puntos de la trayectoria. Coinciden, por ejemplo, con un único gradiente insesgado en $x^t$ o si el gradiente es constante a lo largo de toda la trayectoria. Precondicionadores por coordenada, estados heredados o coeficientes dependientes del ruido actual necesitan justificar su representación y la prueba.

Para $s_i=0$, $d_i$ queda indefinida. Excluir a quien da cero pasos cambia la cobertura del objetivo. Asignarle dirección cero modifica el estimador. Una ronda vacía requiere regla operativa explícita, como omitir la actualización. [Artículo, P2–5, ecs. (1)–(6)][p2], [suplemento, S4, ecs. (46)–(48)][s4].

### 3.2. Regla general y recuperación exacta de FedAvg

$$
x^{t+1}=x^t-\eta\tau_{\mathrm{eff}}\sum_i w_i d_i,\qquad
w_i\ge0,\quad\sum_iw_i=1,\qquad \widetilde F=\sum_iw_iF_i .
$$

Los $p_i$ definen el objetivo estadístico. Los $w_i$ ponderan las direcciones normalizadas. $\tau_{\rm eff}$ escala el paso global y puede diferir tanto de la media aritmética $\bar\tau=m^{-1}\sum_i\tau_i$ como de la media ponderada $\sum_i p_i\tau_i$ o del trabajo total $\sum_i\tau_i$. Ninguna de esas cantidades expresa segundos. Para comparar FLOPs o ejemplos procesados se necesitan costes de operaciones y tamaños efectivos de minibatch.

Si $Z=\sum_i p_i s_i>0$, la derivación exacta es

$$
\sum_i p_i\Delta_i
=-\eta\sum_i p_i s_i d_i
=-\eta Z\sum_i\frac{p_i s_i}{Z}d_i .
$$

Con SGD local, $s_i=\tau_i$ y $w_i=p_i\tau_i/Z$. Esta identidad usa las direcciones efectivas de la trayectoria. Interpretar la combinación como mezcla de gradientes iniciales requiere aproximar todos los gradientes locales por $\nabla F_i(x^t)$, como en el día 17. La suma geométrica del día 18 cumple la misma función para SGD proximal. [Artículo, P4–6, ecs. (4)–(7)][p4].

## 4. Inconsistencia, cuadráticas y divergencia entre pesos

### 4.1. Objetivo original y sustituto

Si $w=p$, $\widetilde F=F$. Si las funciones locales son idénticas, las dos mezclas coinciden para cualesquiera pesos normalizados. También pueden coincidir por dependencias entre funciones, diferir solo en una constante o compartir minimizador. IID describe cómo se generan los datos. Los riesgos empíricos finitos pueden diferir aun con IID. Solvers o tasas diferentes pueden producir normas distintas con igual número de pasos. Cuando $w_i^t$ varía hay una mezcla instantánea $\widetilde F_t$, sin que exista necesariamente un único sustituto fijo.

El desacuerdo de pesos puede persistir para tasas cada vez menores. La deriva a tasa finita puede producir un punto fijo desplazado incluso con pesos correctos. La coincidencia de pesos y la coincidencia del punto fijo son comprobaciones separadas. [Artículo, P3–7, lema 1 y teoremas 1–2][p3].

### 4.2. Caso original y orden de los límites

**Suplemento A.** Para cuadráticas con Hessiano $H_i\succ0$ y término lineal $-e_i^\top x$, el óptimo es $x^*=(\sum_i p_iH_i)^{-1}\sum_i p_i e_i$. Con descenso de gradiente proximal iniciado en $x^t$,

$$
\begin{aligned}
\Delta_i&=K_i(\eta,\mu)(e_i-H_i x^t),\\
K_i(\eta,\mu)&=[I-(I-\eta\mu I-\eta H_i)^{\tau_i}](H_i+\mu I)^{-1},\\
x^{t+1}&=\Bigl[I-\sum_i p_iK_i H_i\Bigr]x^t+\sum_i p_iK_i e_i .
\end{aligned}
$$

Si la parte lineal es contractiva, el fijo es $(\sum_i p_i K_i H_i)^{-1}\sum_i p_iK_i e_i$. Con $H_i=I$ y $\mu=0$, la ec. (29) da el punto fijo exacto a tasa constante, con $c_i(\eta)=1-(1-\eta)^{\tau_i}$:

$$
x_{\infty,\eta}=\frac{\sum_i p_i c_i(\eta)e_i}{\sum_i p_i c_i(\eta)} .
$$

La ec. (30) toma **después** $\eta\to0^+$. Como $c_i(\eta)/\eta\to\tau_i$, el límite es $\sum_i p_i\tau_i e_i/\sum_i p_i\tau_i$. Con pesos iguales se cancelan los $p_i$ del lema 1. Se distingue este desacuerdo persistente de ponderaciones del desplazamiento a tasa constante que resulta de evaluar gradientes a lo largo de la trayectoria. Para una sola ejecución con tasas variables hay que controlar la sucesión de mapas, la contracción acumulada y el error local. Por ejemplo, al iterar $x^{t+1}-x^*=A_t(x^t-x^*)+r_t$, intervienen tanto los productos de $A_t$ como los residuos $r_t$ propagados. [Artículo, P3–4, lema 1 y figura 2][p3], [suplemento, S1–2, ecs. (13)–(30)][s1].

**Interpretación propia sobre pasos aleatorios.** Con Hessiano identidad y los mismos marginales de $\tau_i^t$ independientes de la historia, FedAvg cumple $\mathbb E[\Delta_{\rm global}\mid x^t]=\mathbb E[c_i](\sum_i p_i e_i-x^t)$. Puede fluctuar alrededor del óptimo aunque el mapa en media se centre en él. La meseta de distancia de la figura 2 con calendario finito es compatible con error residual y fluctuaciones. Por sí sola no identifica un desplazamiento fijo de la media para toda ley IID de pasos.

### 4.3. Divergencia chi-cuadrado

$$
\chi^2_{p\|w}=\sum_i\frac{(p_i-w_i)^2}{w_i}.
$$

Es no negativa y es cero si y solo si $p=w$. Se omiten términos con $w_i=p_i=0$. Si $w_i=0<p_i$, la divergencia es infinita y la cota finita exige cobertura. Es una divergencia asimétrica de vectores de pesos y no se utiliza como contraste estadístico. El efecto sobre el gradiente depende también de la disimilitud de los gradientes locales. El ejercicio 5 muestra ambos efectos. [Artículo, P7, teorema 2][p7], [suplemento, S10–11, D y D.1][s10].

## 5. FedNova, escala global, solvers y pseudocódigo

### 5.1. Normalización y escala

FedNova fija $w_i=p_i$ en la ec. (4). De (11) a (12), con SGD y $\tau_i>0$,

$$
\begin{aligned}
x^{t+1}-x^t&=-\eta\tau_{\mathrm{eff}}^t\sum_i p_i d_i^t
 =\tau_{\mathrm{eff}}^t\sum_i p_i\frac{\Delta_i^t}{s_i^t},\\
s_i^t&=\tau_i^t,\qquad \tau_{\rm eff}^t=\sum_i p_i\tau_i^t .
\end{aligned}
$$

Primero se retira de $\Delta_i$ su factor de acumulación y luego se aplica el peso estadístico. Con participación completa, $s_i=s>0$ para todos y $\tau_{\rm eff}=s$ recuperan el promedio convencional de las mismas actualizaciones. Para coincidir con FedAvg desde el inicio también deben coincidir inicialización, participación, aceptación, ponderación, solver, lotes, tasas y optimizador del servidor. Igual $\tau_i$ basta para igualar $s_i$ con SGD común. Para otros solvers se comprueba la norma.

La opción $\tau_{\rm eff}=1$ usa la escala de un paso de referencia. La media ponderada de pasos restaura la escala convencional para SGD. La media ponderada de normas generaliza esa referencia a otros solvers. Con SGD proximal, §5 permite escalar por pasos aunque las normas sean menores. Una tasa escalar de servidor $\eta_s$ lleva a la magnitud efectiva $\eta_s\eta\tau_{\rm eff}$, sujeta a estabilidad. Momentum de servidor o precondicionamiento adaptativo también cambian la dinámica. En un mapa afín fijo, un escalado positivo constante conserva la raíz y puede cambiar si es atractiva. En general, cambiar la escala afecta trayectoria, magnitud, estabilidad y cota. [Artículo, P7–8, §5, ecs. (11)–(12)][p7].

### 5.2. Solvers locales

| Solver | Coeficiente $a_{ik}$ para $k=0,\ldots,\tau_i-1$ | Norma $s_i$ |
|---|---|---|
| SGD a tasa fija | $1$, por suma de incrementos. | $\tau_i$. |
| SGD proximal | $(1-\alpha)^{\tau_i-1-k}$, con $\alpha=\eta\mu$. | $[1-(1-\alpha)^{\tau_i}]/\alpha$ si $0<\alpha\le1$. En $\alpha=0$, $\tau_i$. |
| SGD con momentum local reiniciado | $\sum_{j=0}^{\tau_i-1-k}\rho^j=(1-\rho^{\tau_i-k})/(1-\rho)$, para $0\le\rho<1$. | $[\tau_i-\rho(1-\rho^{\tau_i})/(1-\rho)]/(1-\rho)$. |
| SGD con tasas locales variables | $\eta_{ik}/\eta$ si el paso usa la tasa escalar $\eta_{ik}\ge0$. | $\sum_k\eta_{ik}/\eta$. Si $\eta_{ik}=\eta\gamma_i^k$, es $(1-\gamma_i^{\tau_i})/(1-\gamma_i)$, con límite $\tau_i$ en $\gamma_i=1$. |

**Derivación proximal.** Para $\delta_k=x_i^{t,k}-x^t$, $\delta_{k+1}=(1-\eta\mu)\delta_k-\eta g_i(x_i^{t,k})$ y $\delta_0=0$. Al expandir la recurrencia,

$$
\delta_{\tau_i}=-\eta\sum_{k=0}^{\tau_i-1}(1-\eta\mu)^{\tau_i-1-k}g_i(x_i^{t,k}).
$$

Es una identidad que utiliza gradientes realmente evaluados. Congelarlos en el inicial, como en el día 18, es una aproximación adicional. En $\alpha=1$ queda únicamente el último gradiente en la representación final. Para $\alpha>1$ con varios pasos aparecen signos alternantes. La norma es entonces $\sum_{j=0}^{\tau_i-1}|1-\alpha|^j$ y puede diferir de la suma algebraica. Las cotas con coeficientes no negativos dejan de aplicarse directamente. La estabilidad también depende de la curvatura de $F_i$.

**Derivación de momentum.** Con $u_0=0$, $u_{k+1}=\rho u_k+g_k$ y $x_{k+1}=x_k-\eta u_{k+1}$, el gradiente $g_k$ reaparece con pesos $1,\rho,\ldots,\rho^{\tau_i-1-k}$. Si $u_0\ne0$, queda el término adicional $-\eta\sum_{j=1}^{\tau_i}\rho^j u_0$. La fórmula requiere el reinicio y esa recurrencia. Nesterov, momentum persistente o colocar la tasa dentro del buffer requieren derivaciones propias. Con tasas adaptativas dependientes de gradientes, representar el cambio algebraicamente no basta para justificar el control del ruido.

**Combinaciones documentadas.** §5 y S19, algoritmo 2, contemplan SGD proximal, momentum local y reducción de varianza entre clientes. El algoritmo 2 usa una corrección con la dirección agregada y la dirección local de la ronda anterior, además de reiniciar momentum. Requiere estado y el intercambio de una dirección adicional. La publicación también contempla momentum y optimizadores adaptativos del servidor. Las combinaciones documentadas o evaluadas no heredan automáticamente el teorema 3 para cualquier implementación. La publicación estudia FedNova-Prox. La combinación ya está contemplada en la fuente. [Artículo, P6–9, §§4.1 y 5–6][p6], [suplemento, S2–3, B y ecs. (31)–(45), y S19, H][s2].

### 5.3. Pseudocódigo explicativo

~~~text
Servidor conoce x, los pesos p, la tasa de referencia y la regla de escala.
Cada cliente conoce sus datos, su solver, su estado y su trabajo asignado.

Ronda con participación completa y SGD
    Enviar x y la tasa local a todos.
    Cada cliente inicia en x, ejecuta τ_i pasos y calcula Δ_i.
    Recibir d_i = −Δ_i / (η τ_i) y τ_i de cada cliente.
    Calcular λ = Σ_i p_i τ_i.
    Aplicar x ← x − η λ Σ_i p_i d_i.

Ronda con participación completa y solver admitido
    Enviar x y los parámetros locales.
    Cada cliente calcula Δ_i y s_i según su propia recurrencia.
    Recibir d_i = −Δ_i / (η s_i) y s_i, o el metadato que requiera λ.
    Aplicar x ← x − η λ Σ_i p_i d_i con la escala declarada.

Participación parcial del suplemento G
    Extraer q índices independientes con reemplazo según p.
    Recibir una dirección válida por extracción según el diseño.
    Aplicar x ← x − η λ (Σ_j d_{I_j}) / q con escala fijada previamente.

Participación parcial del pseudocódigo H, algoritmo 1
    Seleccionar un subconjunto S y recibir s_i y d_i válidos.
    Calcular P_S = Σ_{i∈S} p_i y λ_S = (Σ_{i∈S} p_i s_i) / P_S.
    Aplicar x ← x − η λ_S Σ_{i∈S} (p_i / P_S) d_i.
~~~

El servidor necesita el vector normalizado y el metadato escalar pertinente, sin recopilar $G_i$ ni $a_i$ completo. Extracciones repetidas, respuestas tardías, cero pasos y escalas no disponibles antes de seleccionar requieren especificación operativa. El texto que precede al algoritmo 1 de H escribe una suma sin dividir por $P_S$. Su línea 6 sí normaliza ese factor. [Suplemento, S15, G, ec. (153), y S19, H][s15].

## 6. Garantías de convergencia y lectura de las pruebas

### 6.1. Supuestos y restricciones

**Original, P6, §4.2.** Cada $F_i$ es $L$-suave. Cada gradiente estocástico tiene esperanza $\nabla F_i(x)$ en el punto evaluado y varianza acotada por $\sigma^2$. El supuesto 3 se formula para conjuntos de pesos normalizados $w_i\ge0$, $\sum_i w_i=1$. Para la mezcla correspondiente,

$$
\sum_i w_i\|\nabla F_i(x)\|^2
\le \beta^2\Bigl\|\sum_i w_i\nabla F_i(x)\Bigr\|^2+\kappa^2,
\qquad \beta^2\ge1,\quad \kappa^2\ge0.
$$

$\beta^2$ es el coeficiente multiplicativo. $\kappa^2$ admite diferencias locales incluso en un estacionario de la mezcla. FedProx usa $B_\epsilon$ fuera de la región de gradiente pequeño. Para la misma mezcla, $\sqrt{\beta^2+\kappa^2/\epsilon}$ es una cota admisible en $\|\nabla\widetilde F\|^2>\epsilon$ y acota por arriba al menor $B_\epsilon$ válido. El recíproco no se deduce. El $B$ que aparece en las cotas siguientes es otra cantidad.

El telescopado requiere ínfimo finito. La prueba usa ortogonalidad de errores de minibatch a lo largo de la trayectoria y entre clientes. La media condicional cero y las independencias del análisis justifican ese paso. Con trabajo o coeficientes aleatorios, una lectura conservadora fija la agenda o condiciona a la historia anterior a los minibatches y exige conservar esas propiedades. Detenerse según gradientes observados, correlacionar el trabajo con el ruido o reutilizar un mismo resultado para dos extracciones exige volver a justificar los términos cruzados. [Artículo, P6, supuestos 1–3][p6], [suplemento, S4–5, ecs. (46)–(62)][s4].

### 6.2. Teorema 1. Objetivo sustituto

Para participación completa y parámetros de la regla general fijos entre rondas en la demostración C, sea $a_{i,-1}$ el último coeficiente y $\bar\tau=\sum_i\tau_i/m$. P6, ec. (9), define

$$
A=m\tau_{\rm eff}\sum_i w_i^2\frac{\|a_i\|_2^2}{s_i^2},\qquad
B=\sum_i w_i(\|a_i\|_2^2-a_{i,-1}^2),\qquad
C=\max_i s_i(s_i-a_{i,-1}).
$$

$A$ controla la varianza agregada, $B$ cuantifica trabajo previo asociado al ruido de trayectoria y $C$ controla la deriva con disimilitud. Un cliente extremo puede dominar $C$. Con $T$ prefijado, $\eta=\sqrt{m/(\bar\tau T)}$ y bajo las restricciones de tasa, la ec. (8) acota el menor gradiente cuadrático esperado del sustituto:

$$
\begin{aligned}
\min_{0\le t<T}\mathbb E\|\nabla\widetilde F(x^t)\|^2
&\le O\!\left(\frac{\bar\tau/\tau_{\rm eff}}{\sqrt{m\bar\tau T}}\right)
+O\!\left(\frac{A\sigma^2}{\sqrt{m\bar\tau T}}\right)\\
&\quad+O\!\left(\frac{mB\sigma^2}{\bar\tau T}\right)
+O\!\left(\frac{mC\kappa^2}{\bar\tau T}\right).
\end{aligned}
$$

El primer término recoge la brecha inicial de objetivo y el factor $\bar\tau/\tau_{\rm eff}$. La versión explícita del suplemento, ecs. (96)–(97), acota la media de gradientes cuadrados esperados por

$$
\frac{4(\widetilde F(x^0)-\inf\widetilde F)}{\eta\tau_{\rm eff}T}
+\frac{4\eta L\sigma^2 A}{m}+6\eta^2L^2\sigma^2B+12\eta^2L^2\kappa^2C .
$$

Las ecs. (98)–(99) exigen $\eta L\tau_{\rm eff}\le1/2$ y $4\eta^2 L^2 C\le1/(2\beta^2+1)$. La ec. (101) da una condición suficiente más conservadora:

$$
\eta L\le\tfrac12\min\left\{
\frac{1}{\max_i s_i\sqrt{2\beta^2+1}},\frac1{\tau_{\rm eff}}
\right\}.
$$

En FedAvg, con media y varianza ponderadas por $p$,

$$
A=\frac{m\sum_i p_i^2\tau_i}{\sum_i p_i\tau_i},\qquad
B=\mathbb E_p[\tau]-1+\frac{\operatorname{Var}_p(\tau)}{\mathbb E_p[\tau]},
\qquad C=\tau_{\max}(\tau_{\max}-1).
$$

Con tamaños iguales, $A=1$ y $\tau_{\rm eff}=\bar\tau$, pero siguen influyendo la varianza de pasos y el máximo. El corolario 2 balancea la cota aproximada de FedProx con pesos iguales y muchos pasos. Obtiene $\alpha=O(m^{1/2}/(\bar\tau^{1/2}T^{1/6}))$ y tasa $O(1/\sqrt{m\bar\tau T}+1/T^{2/3})$ para el sustituto. La aproximación $s_i\simeq1/\alpha$ necesita que la potencia geométrica sea pequeña. El orden obtenido guía esa cota, con alcance condicionado. [Artículo, P6–7, ec. (8) y teorema 1][p6], [suplemento, S9–10, C.6–C.8, y S11–13, E][s9].

### 6.3. Teorema 2. Objetivo global

Por $\sum_i(p_i-w_i)=0$, se resta $\nabla\widetilde F(x)$ a cada gradiente local al calcular $\nabla F-\nabla\widetilde F$. Cauchy–Schwarz con factores $(p_i-w_i)/\sqrt{w_i}$ y $\sqrt{w_i}(\nabla F_i-\nabla\widetilde F)$ y el supuesto 3 dan

$$
\|\nabla F-\nabla\widetilde F\|^2
\le\chi^2_{p\|w}\bigl[(\beta^2-1)\|\nabla\widetilde F\|^2+\kappa^2\bigr].
$$

Para $\epsilon_{\rm opt}$ una cota del error esperado del sustituto,

$$
\min_{t<T}\mathbb E\|\nabla F(x^t)\|^2
\le
2[1+\chi^2_{p\|w}(\beta^2-1)]\,\epsilon_{\rm opt}
+2\chi^2_{p\|w}\kappa^2.
$$

Esta versión se obtiene tomando expectativas de la desigualdad puntual y minimizando. P7, ec. (10), y S10, ecs. (111)–(113), omiten la expectativa en la notación aunque $\epsilon_{\rm opt}$ se obtiene de cotas en esperanza. El término $2\chi^2\kappa^2$ puede persistir al desaparecer el error de optimización. Una cota superior positiva permite, pero no demuestra, un error positivo para una instancia dada. D.1 construye una instancia de ese orden. En su ec. (116), para mínimos $\pm a$, la varianza recalculada es

$$
w_1(2w_2a)^2+w_2(2w_1a)^2=4w_1w_2a^2.
$$

La expresión publicada imprime $2w_1w_2a^2$. El factor no cambia el orden de la construcción. La ec. (117) se lee junto con el límite de tasa pequeña de la ec. (30). [Artículo, P7, ec. (10)][p7], [suplemento, S10–11, ecs. (103)–(120)][s10].

### 6.4. Teorema 3. Trabajo y solvers variables entre rondas

**Original.** Cada ronda fija $w_i=p_i$, con lo que $\widetilde F=F$ y desaparece el término por divergencia de pesos. Se conservan brecha inicial, ruido agregado y deriva. Se acota estacionariedad esperada del objetivo verdadero bajo los supuestos y la elección de tasa. Esto no identifica necesariamente el último iterado ni un mínimo global. Sea $\bar\tau_t=m^{-1}\sum_i\tau_i^t$, $\widetilde\tau=T^{-1}\sum_t\bar\tau_t$. Entonces

$$
K_{\rm total}=\sum_{t=0}^{T-1}\sum_i\tau_i^t=m\widetilde\tau T,\qquad
\eta=\sqrt{m^2/K_{\rm total}}=\sqrt{m/(\widetilde\tau T)} .
$$

$K_{\rm total}$ cuenta minibatches si hay uno por paso. En E.2, S13, $K=\bar\tau T$ significa el presupuesto medio por cliente. F, S14, conserva la forma de (8) con $\widetilde\tau$ y medias de $A_t,B_t,C_t$. La prueba telescopa con una escala común $\tau_{\rm eff}$. Las ecs. (151)–(152) exigen cumplir la restricción en cada ronda. Si se usa escala variable, la lectura ronda a ronda de la condición suficiente lleva a

$$
\eta L\le\tfrac12\min\left\{
\frac{1}{\max_{i,t}s_i^t\sqrt{2\beta^2+1}},
\frac1{\max_t\tau_{\rm eff}^t}
\right\}.
$$

**Auditoría propia sobre escala variable.** La suma de (142) después de multiplicar cada ronda por $\eta\tau_{\rm eff}^t$ pondera los gradientes cuadrados por $\tau_{\rm eff}^t$. Con una agenda determinista se obtiene una media ponderada y, a partir de ella, una cota del mínimo esperado. El paso a la media no ponderada de (146)–(147) se obtiene directamente con una escala común. Con escalas aleatorias se requiere justificar el condicionamiento y, según la garantía, controlar cotas superiores e inferiores. Utilizar solo la media aritmética de las escalas no justifica el telescopado. [Artículo, P8, teorema 3][p8], [suplemento, S13–14, E.2 y F][s13].

### 6.5. Reconstrucción explicativa de las pruebas

1. **Descenso y ruido.** La suavidad acota el cambio de pérdida en función del producto con el gradiente global y del cuadrado de la actualización. Escribir $d_i=h_i+(d_i-h_i)$ y controlar los términos cruzados de errores con media condicional cero produce el término de varianza $A$.
2. **Deriva.** La polarización deja un error entre $\sum_iw_i h_i$ y el gradiente del sustituto. Jensen y la suavidad llevan a distancias $\|x_i^{t,k}-x^t\|^2$. La prueba intenta controlarlas con trabajo y disimilitud, lo que produce $B,C$ y una condición para absorber la contribución multiplicada por $\beta^2$. En §6.6 se comprueba el paso que utiliza los coeficientes finales en desplazamientos intermedios.
3. **Dirección y escala.** Los pesos fijan el objetivo que interviene en el descenso. La escala controla el tamaño del paso y el balance entre brecha inicial, ruido y estabilidad. Fijar $w=p$ elimina la comparación con un sustituto distinto. Los puntos locales siguen entrando en $h_i$.

La aceleración lineal de P7 se refiere al régimen asintótico donde domina $1/\sqrt{m\bar\tau T}$, con los demás factores suficientemente controlados. Multiplicar por $\gamma$ la población paralela permite en esa lectura usar aproximadamente $T/\gamma$ rondas para una precisión comparable. Comunicación, barreras, costes locales y capacidad del hardware quedan fuera de esa inferencia. [Artículo, P7, análisis de aceleración lineal][p7], [suplemento, S4–10, C][s4].

### 6.6. Auditoría crítica adicional de las ecuaciones 69 y 142

**Comprobación didáctica propia, independiente de los cinco ejercicios del §9.** Sean $F_1(u)=u^2/2$ y $F_2(u)=(u-2)^2/2$, con $b_1=0,b_2=2$, $p_1=p_2=1/2$ y $x^t=1$. Se usa descenso determinista, participación completa, $\eta=1/10$, $\mu=10$, $\alpha=\eta\mu=1$, $(\tau_1,\tau_2)=(1,2)$ y $\tau_{\rm eff}=1$. El centro proximal permanece fijo en $1$:

$$
u_{i,k+1}=u_{i,k}-\tfrac1{10}[(u_{i,k}-b_i)+10(u_{i,k}-1)] .
$$

| Cliente | Trayectoria | Gradientes de $F_i$ evaluados | $\Delta_i$ | $a_i$ | $\lVert a_i\rVert_1$ | $d_i$ |
|---|---|---|---:|---|---:|---:|
| 1 | $1\to9/10$ | $1$ | $-1/10$ | $(1)$ | $1$ | $1$ |
| 2 | $1\to11/10\to109/100$ | $-1,-9/10$ | $9/100$ | $(0,1)$ | $1$ | $-9/10$ |

La representación final $\Delta_i=-\eta G_i a_i$ se cumple. En el cliente 2, el primer gradiente se cancela en la diferencia final, aunque sí desplaza el primer iterado. Para los objetivos base, $L=1$ y $\sigma^2=0$. Para cualquier par de pesos normalizados $v_1,v_2$, el segundo momento de los gradientes menos el cuadrado de su media es $4v_1v_2\le1$. Se puede tomar $\beta^2=1$, $\kappa^2=1$ para todos esos pesos. Los coeficientes son no negativos, las normas son positivas y el factor de la recurrencia local es $1-\eta(1+\mu)=-1/10$, de módulo menor que uno. Ambos vectores tienen norma L2 al cuadrado y último coeficiente iguales a uno. Con $w_i=p_i$, de (143)–(145) resulta

$$
A=2\cdot1(\tfrac14+\tfrac14)=1,\qquad B=0,\qquad C=0.
$$

Las restricciones (151)–(152) se cumplen en esta ronda y si se repite la configuración:

$$
\eta L=\tfrac1{10}\le\frac1{2\sqrt3},\qquad
\eta L\tau_{\rm eff}=\tfrac1{10}\le\tfrac12,\qquad
4\eta^2L^2C=0 .
$$

**1. Fallo de la identidad intermedia.** En (69), cliente 2 y $k=1$, el desplazamiento al cuadrado es $(11/10-1)^2=1/100$. Usar el prefijo del vector final $(0,1)$ da $\eta^2|0\cdot(-1)|^2=0$. El coeficiente correcto para el primer iterado es uno. En general, para $s<k$ el coeficiente proximal del gradiente $s$ en el paso $k$ es $(1-\alpha)^{k-1-s}$, mientras que el del modelo final es $(1-\alpha)^{\tau_i-1-s}$. También cambian los prefijos con momentum. Si se interpreta que los coeficientes dependen del iterado, se recupera la identidad con el vector pertinente y se necesita justificar de nuevo las cotas posteriores respecto al vector final. [Suplemento, S6–8, ecs. (69)–(85)][s6].

**2. Contraejemplo a la desigualdad intermedia bajo las condiciones explícitas examinadas.** La dirección agregada es $(1-9/10)/2=1/20$. Por tanto,

$$
x^{t+1}=1-\tfrac1{10}\tfrac1{20}=\tfrac{199}{200}=0{,}995,\qquad
F(x)=\tfrac12+\tfrac12(x-1)^2,\qquad
F(x^{t+1})-F(1)=\tfrac1{80000}.
$$

En (142) se obtiene

$$
\frac{\mathbb E[F(x^{t+1})]-F(x^t)}{\eta\tau_{\rm eff}}
=\frac1{8000}>0,\qquad
-\tfrac14\|\nabla F(1)\|^2
+\frac{\eta L\sigma^2 A}{m}
+\tfrac32\eta^2L^2\sigma^2 B+3\eta^2L^2\kappa^2 C=0.
$$

El lado izquierdo supera al derecho. Una restricción adicional que exigiera representar todos los iterados mediante prefijos del vector final excluiría este ejemplo proximal. El caso usa una escala constante y es independiente del problema de telescopar una escala variable. [Suplemento, S14, ecs. (142)–(152)][s14].

**3. Alcance aún no resuelto respecto al teorema 3 completo.** La prescripción $\eta=\sqrt{m^2/K_{\rm total}}$ depende del horizonte. Si se repiten pasos $(1,2)$, $K_{\rm total}=3T$. Con $\eta=1/10$ resultaría $T=400/3$, que no es un número entero de rondas. Además, el mínimo de la norma de gradiente entre los iterados ya incluye la inicialización óptima. El resultado identifica un fallo concreto en la justificación del descenso para el solver examinado. Evaluar la garantía completa exige rehacer el control de deriva y aplicar las hipótesis del horizonte. No se ha comprobado la originalidad de la observación ni se ha ampliado durante esta actualización la investigación de la prueba. [Artículo, P8, teorema 3][p8].

### 6.7. Registro consolidado de discrepancias

| Tipo | Localizador y tratamiento |
|---|---|
| Índices | P5, lista de $G_i$. Se explicita $0,\ldots,\tau_i-1$ por coherencia con $d\times\tau_i$ y S4, ec. (46). |
| Orden de límites | S2, ecs. (29)–(30). Primero se calcula el fijo con tasa constante y después se toma $\eta\to0^+$. Una ejecución con tasas variables exige otro argumento. |
| Error algebraico | S11, ec. (116), factor $4w_1w_2a^2$ donde se imprime $2w_1w_2a^2$. Véase §6.3. |
| Paso de prueba | S6–8, ec. (69) y siguientes. Los prefijos del vector final no representan todos los iterados de un solver proximal. Véase §6.6. |
| Paso de prueba | S14, ecs. (142), (146)–(147). Una escala global variable requiere justificar el paso de media ponderada a no ponderada. Véase §6.4. |
| Notación | P8, teorema 3, usa $K$ total. S13 usa $K$ medio por cliente. S10, ecs. (111)–(113), omite la expectativa que interviene en la cota para $\epsilon_{\rm opt}$. |
| Referencia editorial | S12, frase sobre $\alpha=0$. La ec. (132) compara FedProx con FedAvg, pese a la autorreferencia impresa. |
| Lectura corregida | Se retira expresamente la supuesta errata atribuida en el informe preliminar a la última línea de S13. La publicación recoge $K^{3/4}$, consistente con (141) y $T=K/\bar\tau$. |
| Esquemas y notación | G usa reemplazo según $p$ y promedio uniforme. H, algoritmo 1, normaliza pesos y escala en el subconjunto, y su línea 6 precisa un denominador que el párrafo introductorio omite. |
| Rotulado experimental | S20, figuras 6 y 7 izquierda. El eje dice *Training loss*, aunque el texto interpreta exactitud y las escalas son acordes con esa lectura. Se conserva la discrepancia. |

Son observaciones de auditoría técnica propia. Su originalidad no se ha contrastado en literatura posterior. Los resultados y pasos citados del texto quedan identificados por separado.

## 7. Participación parcial

**Suplemento G.** Con $q$ extracciones independientes $I_j\sim p$ con reemplazo y direcciones potenciales fijadas para la esperanza sobre selección,

$$
D_S=\frac1q\sum_{j=1}^q d_{I_j},\qquad
\mathbb E_S[D_S]=\sum_i p_i d_i .
$$

Esto estima la dirección normalizada poblacional. Respecto a $\nabla F(x^t)$ sigue existiendo el error de trayectoria. Si la escala se fija al condicionar, la actualización completa hereda la primera insesgadez. Si $\lambda_S$ es aleatoria,

$$
\mathbb E_S[\lambda_S D_S]
=\mathbb E_S[\lambda_S]\,\mathbb E_S[D_S]
 +\operatorname{Cov}_S(\lambda_S,D_S).
$$

La ec. (154) no controla esa covarianza. El corolario 3 usa $\eta=\sqrt{q/(\widetilde\tau T)}$ y expresa la cota

$$
O\!\left(\frac{\widetilde\tau/\tau_{\rm eff}}{\sqrt{q\widetilde\tau T}}\right)
+O\!\left(\frac{\tau_{\rm eff}/\widetilde\tau}{\sqrt{q\widetilde\tau T}}\right)
+O\!\left(\frac{q(B+C)}{\widetilde\tau T}\right).
$$

G simplifica con $a_i$ fijos y exige que (11) se cumpla en expectativa. La prueba usa $6\tau_{\rm eff}\eta L(1+\beta^2/q)\le1/2$, $D=4\eta^2L^2C\le1/(12\beta^2+1)$ y $\eta L\tau_{\rm eff}\le1/2$. El término de varianza $1/q$ necesita controlar el ruido entre extracciones. Reutilizar la misma actualización estocástica para dos índices repetidos no da dos errores independientes. [Suplemento, S15–18, G, corolario 3 y ecs. (153)–(183)][s15].

**Otras convenciones.** Con subconjunto uniforme sin reemplazo de tamaño $q$, $\sum_{i\in S}(m/q)p_i d_i$ es insesgado en selección porque cada inclusión tiene probabilidad $q/m$. P4, nota 1, indica esa construcción para diferencias. Normalizar por la masa observada $P_S=\sum_{i\in S}p_i$ produce un estimador de razón. Para $u_i=x^t+\Delta_i$, las tres reglas del día 17 son

$$
A_{\rm norm}=\sum_{i\in S}\frac{p_i}{P_S}u_i,\qquad
A_{\rm cero}=\sum_{i\in S}p_i u_i,\qquad
A_\Delta=x^t+\sum_{i\in S}p_i\Delta_i .
$$

La primera renormaliza a participantes, la segunda da masa cero en el modelo a ausentes y la tercera conserva el modelo previo para su masa. Ninguna equivale automáticamente a G. H normaliza por $P_S$ y usa escala muestral. En FedProx también hay que distinguir selección por $p_i$ y promedio uniforme de la teoría, de selección uniforme y pesos por muestras de sus experimentos. [Artículo, P4, nota 1][p4], [suplemento, S19, H, algoritmo 1][s19], [comparación del día 18, §5][prox].

**Capacidad y selección.** Si la probabilidad efectiva es $r_i$ y se promedian las extracciones de forma uniforme, la esperanza es $\sum_i r_i d_i$. Con cobertura, probabilidades conocidas y observaciones compatibles, el factor $p_i/r_i$ recupera la dirección poblacional por extracción, con varianza potencialmente alta. Si un grupo nunca responde, sus direcciones quedan sin observar. Si la aceptación afecta a los pasos hay que definir qué dirección potencial se quiere estimar. La participación completa inicial sigue siendo una recomendación para aislar el trabajo desigual. El ejercicio 5 conserva el ejemplo de covarianza entre escala y dirección.

## 8. Evidencia experimental

### 8.1. Configuración de los ensayos

| Configuración | Hechos verificados y límites |
|---|---|
| Cuadráticas, P4, figura 2 | 30 clientes, curvatura identidad, centros $e_i\sim\mathcal N(0,0.01I)$, GD determinista, $\eta=0.05$, reducida por factor 5 en las rondas 600 y 900, FedProx con $\mu=1$. Patrones: 30 pasos comunes, pasos fijos distintos en $[1,96]$ con media 30, y pasos gaussianos descritos como IID y variables con media 30 y el mismo rango. Dimensión y discretización de pasos pendientes. |
| Synthetic(1,1), P8–9 y S20 | Regresión logística sobre el sintético non-IID de FedProx, 30 clientes con tamaños de ley de potencia. Minibatch 20, tasa inicial 0.02, FedProx con $\mu=1$. Figura 5 hasta 200 rondas. $E_i=5$ con participación completa y con $C=0.3$. Ambos paneles indican $\bar\tau=94$. Tercer panel $C=0.3$ y $E_i^{(t)}\sim U(1,5)$. El pie indica selección aleatoria, sin precisar distribución, reemplazo y denominadores de esa ejecución. |
| CIFAR-10, P8–9 y S19–20 | VGG-11, 16 clientes, partición non-IID Dirichlet con concentración 0.1, test original sin particionar, 100 rondas, minibatch 32. $E_i=2$, $16\le\tau_i\le408$, y $E_i^{(t)}\sim U(2,5)$, $16\le\tau_i^t\le1020$ según la tabla. Comparaciones principales de participación completa, corroborada para el programa público de CIFAR. La tabla carece de tamaños individuales. |
| Ajuste y repeticiones | Decaimiento después del 50 % y 75 % de las rondas. En CIFAR, búsqueda de $\eta$ en $\{0.005,0.01,0.02,0.05,0.08\}$, con $0.02$ para momentum local y $0.05$ en los otros solvers según I. Se reutiliza $\eta$ al comparar el mismo solver. Momentum local 0.9. Búsqueda proximal $\{0.0005,0.001,0.005,0.01\}$. Se eligió $0.005$ para $E=2$ y $0.001$ para épocas aleatorias. Tres semillas en CIFAR según P9. S19 indica tres ejecuciones con distintas semillas en general. Los valores exactos y el emparejamiento de todas las ejecuciones quedan pendientes. |
| Entorno | S19 indica PyTorch, 16 máquinas con una NVIDIA TitanX cada una y Ethernet. Es la plataforma descrita. Esta descripción no contiene una serie de tiempo de entrenamiento ni acredita 30 máquinas físicas para 30 clientes sintéticos. |

**Contraste con el código público fijado.** El bucle CIFAR usa todos los rangos del grupo distribuido y una barrera de sincronización. En el ejemplo de lanzamiento aparecen 16 rangos y semillas 1 y 3 en dos invocaciones distintas. Eso no permite reconstruir las tres réplicas de la tabla. El programa público reduce la tasa a $0.1\eta_0$ y $0.01\eta_0$ en los dos hitos y usa `randint(low=2, high=localE)`, con límite superior excluido en esa rama. Se observa semilla fija 2020 en la partición Dirichlet, con asignación por clase y filtro de balance. Son detalles de la revisión pública identificada. Su correspondencia con parámetros y ejecuciones históricas sigue pendiente.

El bucle registra la duración del tramo de agregación y barrera. Las figuras y la tabla publicadas no presentan ese registro ni tiempo total hasta calidad. La regla exacta usada en los paneles sintéticos parciales queda pendiente. $C=0.3$ por sí solo no identifica el diseño del corolario 3. [Artículo, P8–9, §6][p8], [suplemento, S19–20, I][s19], [bucle y calendario CIFAR][train], [lanzamientos][launch], [partición][util].

### 8.2. Análisis individual de figuras

| Elemento | Pregunta, control y cambio | Observación, interpretación y utilidad |
|---|---|---|
| **P2, figura 1** | Ilustra dos clientes con punto de partida común. Cambia el trabajo local relativo. | El promedio puede inclinarse hacia un mínimo local. Motiva medir influencia efectiva. El dibujo carece de escala experimental. |
| **P4, figura 2** | Mismos objetivos cuadráticos, calendario de tasa y referencia óptima. Cambian método y patrón de pasos, manteniendo media nominal 30. | Con pasos iguales se superponen FedAvg y FedNova. FedNova alcanza menor distancia con pasos heterogéneos en los ensayos. FedProx mejora modestamente la meseta en las configuraciones mostradas y avanza más despacio. VRLSGD con la adaptación ensayada diverge en el panel aleatorio. Es un resultado de esa configuración y la evidencia se expresa en rondas. |
| **P5, figura 3** | Esquema con trayectorias locales dadas. Se modifican pesos y escala. | Cambiar $w_i$ altera la dirección y cambiar $\tau_{\rm eff}$ su longitud. Sirve para diseñar ablaciones. Es una construcción geométrica. |
| **P7, figura 4** | Ilustra cantidades de la cota con $m=30$, $p_i=1/m$ y $\tau_i\sim\mathcal N(20,20)$ según el pie. Varía $\alpha=\eta\mu$. | En esa ilustración disminuye la divergencia, crece la ralentización y la varianza relativa presenta un compromiso. No se especifica cómo se convierten las realizaciones en pasos positivos. La gráfica no mide pérdida, tiempo o error global en un entrenamiento. |
| **P9, figura 5** | Mismo sintético y comparaciones con solver común cuando procede. Varían participación, épocas y método. | FedNova alcanza menor pérdida en los tres paneles. Los autores atribuyen frente a FedAvg el cambio a ponderar direcciones normalizadas. Frente a FedProx también cambia el solver. La selección parcial exacta limita la atribución y la reproducción. |
| **S20, figura 6** | Mismo CIFAR y comparación emparejada por solver. Filas con épocas fijas y aleatorias, columnas con SGD y momentum local. | Los autores estiman aproximadamente la mitad de rondas para niveles comparables de exactitud en esas curvas. Los ejes verticales dicen *Training loss*, aunque el texto interpreta exactitud y escala y curvas concuerdan con esa lectura. Se conserva la discrepancia. La estimación pertenece a esas curvas. |
| **S20, figura 7 izquierda** | Compara FedNova sin momentum, con momentum de servidor e híbrido. | El híbrido aparece mejor al final. También cambia el optimizador, y el eje presenta la misma discrepancia de rotulado. La magnitud se toma de la cifra reportada en P9. |
| **S20, figura 7 derecha** | Mismo solver proximal con $E_i=2$. Compara escala por defecto, escala por pasos y escala por pasos más $w=p$. | La escala explica parte de la mejora. Los autores describen alrededor de cinco puntos al cambiar escala y alrededor de diez al corregir también pesos, respecto a FedProx en esa comparación. Falta el brazo con solo pesos corregidos a escala original para completar un factorial. |

Las figuras 1 y 3 son esquemas, la figura 4 ilustra parámetros del análisis y las restantes presentan trayectorias de simulaciones o entrenamiento. Las comparaciones mantienen rondas o configuraciones de trabajo nominal en brazos concretos. Los documentos no dan comparaciones completas por ejemplos procesados, FLOPs, energía o tiempo virtual calibrado. **FedAvg-min** es una comparación conceptual de §5, sin curva ni columna propia en los PDF. Con los mismos minibatches, $m\tau_{\min}\le\sum_i\tau_i$. Esa diferencia de presupuesto no establece por sí sola cuál alcanza antes una calidad dada. [Artículo, P2, P4, P5, P7 y P9, figuras 1–5][p2], [suplemento, S20, figuras 6–7][s20].

### 8.3. Tabla 1, CIFAR-10

Compara exactitud de prueba del modelo global en el test común de CIFAR-10. Cada celda representa **media ± desviación estándar entre tres ejecuciones con semillas distintas**, en porcentaje, para la configuración entrenada durante 100 rondas. La tabla deja sin precisar si se seleccionó el último checkpoint o el mejor de cada ejecución, y el denominador de la desviación. El programa público evalúa por ronda y lleva registro del mejor valor, lo que no identifica el criterio de extracción de la tabla. Las dispersiones son desviaciones estándar entre semillas.

| Épocas | Solver local | FedAvg | FedNova | Diferencia de medias en puntos |
|---|---|---:|---:|---:|
| $2$ | SGD | 60,68 ± 1,05 | 66,31 ± 0,86 | +5,63 |
| $2$ | Momentum | 65,26 ± 2,42 | 73,32 ± 0,29 | +8,06 |
| $2$ | Proximal | 60,44 ± 1,21 | 69,92 ± 0,34 | +9,48 |
| $U(2,5)$ | SGD | 64,22 ± 1,06 | 73,22 ± 0,32 | +9,00 |
| $U(2,5)$ | Momentum | 70,44 ± 2,99 | 77,07 ± 0,12 | +6,63 |
| $U(2,5)$ | Proximal | 63,74 ± 1,44 | 73,41 ± 0,45 | +9,67 |
| $U(2,5)$ | Reducción de varianza, referencia SCAFFOLD | 74,72 ± 0,34 | 74,72 ± 0,19 | 0,00 |
| $U(2,5)$ | Momentum + reducción de varianza | Sin comparador definido en la tabla | 79,19 ± 0,17 | — |

En los brazos SGD y momentum se coteja la agregación con el mismo solver. En el brazo proximal cambian los pesos y, según §6, se fija además la escala por pasos en FedNova-Prox. Las cifras **81,15 ± 0,38 %** con momentum híbrido y **77,49 ± 0,25 %** con momentum solo en servidor son resultados aparte para épocas aleatorias. Las diferencias entre solvers, escala y comunicación impiden atribuir el máximo de toda la tabla a la normalización por sí sola. [Artículo, P9, §6 y tabla 1][p9].

## 9. Cinco ejercicios comparativos verificados

Son **desarrollos didácticos propios**. Se verificaron con aritmética exacta de Python estándar en memoria. Las ecuaciones del marco proceden de P4–8. Las cuadráticas de los ejercicios 2–4 recuperan los problemas de los días anteriores. [Artículo, P4–8][p4], [FedAvg][avg], [FedProx][prox].

### 9.1. Ejercicio 1. Gradientes constantes y opuestos

Sean $p=(1/2,1/2)$, $\tau=(1,3)$, $\eta=1/2$, y gradientes constantes $g_1=1,g_2=-1$. El gradiente global es cero. Se obtiene

$$
\Delta=(-1/2,\,3/2),\qquad d=(1,-1),\qquad \tau_{\rm eff}=2.
$$

FedAvg suma $\tfrac12(-1/2)+\tfrac12(3/2)=1/2$, equivalente a $-\eta\,2[(1/4)1+(3/4)(-1)]$. Sus pesos efectivos son $1/4,3/4$. FedNova conserva $1/2,1/2$, así que su incremento es $-\eta\,2(1-1)/2=0$. La cancelación es exacta aquí porque el gradiente de cada cliente permanece constante en toda su trayectoria.

### 9.2. Ejercicio 2. Punto fijo de FedNova a tasa constante

Sean $F_1(x)=x^2/2$, $F_2(x)=(x-2)^2/2$, con los mismos pesos, pasos y tasa, y $x^0=x^*=1$. El cliente 1 va de $1$ a $1/2$. El cliente 2 va de $1$ a $3/2$, $7/4$ y $15/8$. Entonces

$$
\Delta=(-1/2,\,7/8),\qquad d=(1,\,-7/12),\qquad
x^1=1-\tfrac12\cdot2\cdot\tfrac{1-7/12}{2}=\tfrac{19}{24}.
$$

Para un modelo recibido arbitrario $x$, $\Delta_1=-x/2$ y $\Delta_2=-(7/8)(x-2)$. Con $\tau_{\rm eff}=2$,

$$
x^+=x+\Delta_1+\frac{\Delta_2}{3}
=\frac5{24}x+\frac7{12},\qquad
x_\infty=\frac{7/12}{1-5/24}=\frac{14}{19}.
$$

Es contractivo porque $|5/24|<1$. La distancia al óptimo es $5/19$. En FedAvg, $x^+=(5/16)x+7/8$ y se obtiene $14/11$, con distancia $3/11$. En FedProx con $\mu=1/2,1,2$ los fijos son $42/37,1,6/7$ y las distancias $5/37,0,1/7$. En FedNova las ponderaciones son correctas, pero el gradiente del segundo cliente se reduce en magnitud durante sus tres pasos. La dirección $-7/12$ no cancela el $1$ del primero. El teorema 3 vincula la tasa con el horizonte y cotas por ronda. Este ejemplo fija $\eta=1/2$ para toda la ejecución.

### 9.3. Ejercicio 3. Límite del punto fijo a tasa pequeña

Para la misma pareja, sea $s(\eta)=3-3\eta+\eta^2$. Entonces $c_1=\eta$ y $c_2=1-(1-\eta)^3=\eta s(\eta)$. A partir de los mapas contractivos,

$$
x_{\infty,\mathrm{Avg}}(\eta)=\frac{2s(\eta)}{1+s(\eta)},\qquad
x_{\infty,\mathrm{Nova}}(\eta)=\frac{2s(\eta)}{3+s(\eta)}.
$$

La contracción de FedAvg exige $0<\eta(1+s)/2<2$. Para FedNova, con escala 2, se exige $0<\eta(1+s/3)<2$. Son condiciones del mapa global, independientes de que el solver local satisfaga $0<\eta<2$.

| $\eta$ | FedAvg | FedNova |
|---:|---:|---:|
| $1/2$ | $14/11$ | $14/19$ |
| $1/4$ | $74/53$ | $74/85$ |
| $1/10$ | $542/371$ | $542/571$ |
| $1/100$ | $59402/39701$ | $59402/59701$ |
| $0^+$, tras converger para cada tasa | $3/2$ | $1$ |

En FedAvg persiste el efecto de ponderar por pasos en el límite. En FedNova se disipa el error de trayectoria de este ejemplo. Para ambas reglas el coeficiente del mapa se acerca a uno al disminuir $\eta$, por lo que converger a cada fijo puede requerir más rondas. El límite de los puntos fijos no certifica por sí solo la convergencia con una sucesión arbitraria de tasas.

### 9.4. Ejercicio 4. FedNova con solver proximal y dos escalas

Se conservan $x=1,\eta=1/2$ y pasos $(1,3)$. El cliente 1 termina en $1/2$, con $a_1=(1),s_1=1,d_1=1$. Para el cliente 2,

$$
u_{k+1}=u_k-\tfrac12[(u_k-2)+\mu(u_k-1)].
$$

Las tres configuraciones son localmente contractivas, pues $|1-\eta(1+\mu)|<1$.

| $\mu$ | Trayectoria del cliente 2 | $a_2$ | $s_2$ | $\Delta_2$ | $d_2$ |
|---:|---|---|---:|---:|---:|
| $1/2$ | $3/2,13/8,53/32$ | $(9/16,3/4,1)$ | $37/16$ | $21/32$ | $-21/37$ |
| $1$ | $3/2,3/2,3/2$ | $(1/4,1/2,1)$ | $7/4$ | $1/2$ | $-4/7$ |
| $2$ | $3/2,5/4,11/8$ | $(0,0,1)$ | $1$ | $3/8$ | $-3/4$ |

Para cualquier centro $x$, $\Delta_i=-c_i(x-b_i)$, con $b=(0,2)$ y

$$
c_i=\frac{1-[1-\eta(1+\mu)]^{\tau_i}}{1+\mu}.
$$

En FedProx el fijo es $2c_2/(c_1+c_2)$. En FedNova-Prox con escala $\lambda>0$, el mapa y el fijo son

$$
x^+=\left(1-\frac{\lambda}{2}(c_1/s_1+c_2/s_2)\right)x+\lambda c_2/s_2,
\qquad x_\infty=\frac{2(c_2/s_2)}{c_1/s_1+c_2/s_2}.
$$

Se comprobó $0<\lambda(c_1/s_1+c_2/s_2)/2<2$ con ambas escalas.

| $\mu$ | Escala por normas | $x^1$ Nova-Prox, normas | $x^1$ Nova-Prox, escala por pasos $=2$ | Fijo Nova-Prox con ambas escalas | Fijo FedProx |
|---:|---:|---:|---:|---:|---:|
| $1/2$ | $53/32$ | $243/296$ | $29/37$ | $21/29$ | $42/37$ |
| $1$ | $11/8$ | $191/224$ | $11/14$ | $8/11$ | $1$ |
| $2$ | $1$ | $15/16$ | $7/8$ | $6/7$ | $6/7$ |

FedNova con SGD dio $19/24$ en la primera ronda y fijo $14/19$. Aquí proximidad modifica las trayectorias, normalizar modifica la ponderación de sus direcciones y cambiar únicamente la escala modifica la contracción. La cancelación exacta de FedProx en $\mu=1$ es particular del ejemplo. Corregir pesos no garantiza aprovechar esa cancelación a tasa finita. La combinación de mecanismos está descrita en la publicación.

### 9.5. Ejercicio 5. Pesos, disimilitud y selección parcial

Supongamos $n_1=10,n_2=30$, $\tau=(1,3)$. Entonces $p=(1/4,3/4)$ y $\tau_{\rm eff}=5/2$. FedAvg induce $w=(1/10,9/10)$ y

$$
\chi^2_{p\|w}=
\frac{(1/4-1/10)^2}{1/10}+\frac{(3/4-9/10)^2}{9/10}=\frac14.
$$

FedNova usa $w=p$ y obtiene $\chi^2=0$. En las cuadráticas anteriores, $\beta^2=1$ y la varianza local de la mezcla inducida es $\kappa^2=4w_1w_2=9/25$. El sustituto tiene mínimo $9/5$ y el objetivo deseado tiene mínimo $3/2$. En $9/5$,

$$
|\nabla F|^2=(3/10)^2=9/100=\chi^2_{p\|w}\kappa^2.
$$

Para estudiar selección fijemos direcciones potenciales $d=(1,-1)$, obtenibles con gradientes constantes o consideradas como valores condicionados:

- Seleccionar uniformemente uno y normalizar por sus muestras da media $0$. El peso por muestras se cancela dentro del subconjunto.
- Seleccionar uno según $p$ da $\mathbb E[d_I]=-1/2=\sum_i p_i d_i$. Esto estima esa dirección. Estima el gradiente inicial si las direcciones locales tienen esa propiedad adicional.
- Seleccionar uniformemente uno y usar $2p_I d_I$ también da esperanza $-1/2$.
- Con escala fija $5/2$ y selección según $p$, $\mathbb E[\lambda d_I]=-5/4$. Si se usa $\lambda_I=\tau_I$, $\mathbb E[\tau_I d_I]=-2$. La covarianza es $-2-(-5/4)=-3/4$. Las actualizaciones tienen esperanzas $5\eta/4$ y $2\eta$. La segunda reproduce en esperanza la agregación acumulada convencional de este ejemplo.

## 10. Comparación matemática y coste

| Aspecto | FedAvg, SGD | FedProx, SGD proximal y promedio convencional | FedNova, agregación normalizada |
|---|---|---|---|
| Objetivo local | $F_i$. | $F_i+\frac\mu2\|x-x^t\|^2$. | El del solver elegido. Puede usar $F_i$ o el proximal. |
| Diferencia y acumulación | $-\eta G_i\mathbf1$. | $-\eta G_i a_i$, con pesos geométricos. | $\Delta_i=-\eta G_i a_i$ y se aporta la dirección dividida por $s_i$. |
| Normalizador explícito | El promedio de modelos conserva la escala local de $\Delta_i$. | El promedio de modelos conserva la escala de $\Delta_i$ proximal. | $s_i=\lVert a_i\rVert_1$ según solver. |
| Pesos estadísticos y efectivos | $p_i$ sobre modelos, $p_i\tau_i/\sum_jp_j\tau_j$ sobre direcciones. | $p_i$ sobre modelos, $p_i s_i/\sum_jp_j s_j$ sobre direcciones. | $p_i$ sobre direcciones con participación completa. |
| Escala | Implícita $\sum_i p_i\tau_i$. | Implícita $\sum_i p_i s_i$. | Explícita. Puede ser media ponderada de pasos o normas. |
| Trabajo parcial | Matemáticamente admite extremos con distintos pasos. El descarte depende de política. | Admite precisión local variable. | Admite trabajo variable representable y positivo. El plazo y la aceptación se deciden aparte. |
| Datos y deriva | Con varios pasos puede existir deriva, especialmente con objetivos distintos. | La proximidad puede amortiguar trayectorias según $\eta,\mu$ y curvatura. | Corrige los pesos con objetivos distintos bajo los supuestos. La deriva sigue dependiendo del solver. |
| Objetivo y teoría | FedNova §4 y E.1 caracterizan el sustituto en el esquema analizado. | El artículo de FedProx ofrece descenso condicionado bajo su propio esquema. FedNova E.2 caracteriza la ponderación inducida al promediar modelos. | Estacionariedad del objetivo original bajo condiciones. Un punto fijo a tasa constante puede desplazarse. |
| Hiperparámetros | Tasa, trabajo y selección. | Añade $\mu$ y su interacción con $\eta$. | Añade elección explícita de escala y, si se usa, optimizador de servidor. Hereda parámetros del solver. |
| Cómputo y almacenamiento, estimación propia | Coste base de gradientes y promedio. | $O(d)$ por paso proximal y $O(d)$ para el centro, con parámetros densos. | $O(d)$ para reescalar la diferencia de cada cliente por ronda. Un contador o escalar basta en SGD. Reutilizar la diferencia evita guardar todos los gradientes. Momentum añade buffer $O(d)$ donde se emplee. |
| Comunicación, estimación propia | Un vector de parámetros o diferencias por sentido, según implementación. | Orden equivalente bajo la misma política. | Un vector y metadatos escalares en la regla básica. Reducción de varianza puede añadir vectores y estado. |
| Implementación y tiempo | Referencia simple. | Fácil de comparar con SGD común si se controla $\mu$. | Simple con SGD positivo y participación completa. La fidelidad aumenta en dificultad con solvers y muestreo generales. El tiempo físico hasta calidad requiere medición independiente en los tres casos. |

Estas equivalencias suponen la misma convención de agregación y participantes. Las variantes experimentales de los artículos tienen configuraciones propias. Los costes citados son estimaciones, pendientes de medición. [Artículo, P4–8][p4], [nota de FedAvg][avg], [nota de FedProx][prox].

## 11. Relevancia para el TFG y valoración como candidato

| Escenario provisional | Expectativa a contrastar | Control principal |
|---|---|---|
| A. IID y pasos iguales | FedAvg y FedNova con SGD deben coincidir si todo lo demás coincide. Objetivos idénticos y gradiente determinista dan trayectorias comunes. Con muestras finitas puede haber heterogeneidad residual. FedProx puede cambiar velocidad o coste sin un desequilibrio por pasos que corregir. | Igualar particiones, minibatches, tasa, escala y aceptación. Usarlo como control de equivalencia. |
| B. IID y pasos desiguales | FedAvg modifica pesos efectivos. Con funciones exactamente idénticas la mezcla estadística sigue siendo la misma, aunque cambie la dinámica. FedProx amortigua algunos desplazamientos. FedNova restaura $p$, con posible efecto limitado si las diferencias empíricas son pequeñas. | Separar tamaños locales, variación por muestreo y pasos. Medir pasos totales y duración de ronda por separado. |
| C. Non-IID y pasos iguales | Puede haber deriva importante. Con SGD común, FedNova recupera FedAvg y la ponderación por trabajo no explica esa deriva. FedProx puede modificarla. Igual número de pasos no asegura normas iguales con solvers diferentes. | Variar heterogeneidad estadística manteniendo solver, escala, tamaños y pasos. |
| D. Non-IID y pasos desiguales | Aparecen diferencias de trayectoria y desajuste de ponderaciones. FedProx puede amortiguar ambos efectos. FedNova corrige los pesos relativos y puede conservar deriva apreciable. El orden por rondas y por tiempo hasta calidad queda abierto. | Controlar correlación entre capacidad, datos y tamaños, pasos, tasa, escala, aceptación y presupuesto de ajuste. |

### 11.1. Ablaciones y controles candidatos

1. Mantener FedAvg, FedProx y FedNova como candidatos prioritarios. Empezar con participación completa y SGD común.
2. Mantener particiones, inicializaciones, minibatches y agendas de pasos. Comparar reglas de agregación bajo idéntico trabajo local.
3. Variar $w_i\propto p_i s_i$ frente a $w_i=p_i$ a escala fija. Después variar la escala con pesos fijos.
4. Cruzar esos brazos con $\mu=0$ y $\mu>0$, recalculando el normalizador si cambia el solver. Separar proximalidad de aceptación de parciales. Variar por separado también la política de pasos o plazo y el optimizador del servidor si procede.
5. Conservar el diseño factorial IID/non-IID × trabajo igual/desigual. Registrar rondas, aceptados, pasos y ejemplos, y medir tiempo físico o virtual hasta un umbral común bajo una definición reproducible.
6. Contabilizar el presupuesto de ajuste de hiperparámetros. Reservar para revisión posterior la asignación adaptativa de pasos, plazos de ronda y escalado global.

Una agenda fija y el mismo conjunto aceptado aíslan proximalidad o normalización. Cambiar la política de asignación es otra pregunta. Estas recomendaciones son candidatas. Protocolo, selección final de baselines y contribución siguen pendientes.

### 11.2. Valoración provisional

| Criterio | Valoración |
|---|---|
| Relevancia, trabajo desigual y consistencia | Alta. Es la referencia directa para separar pesos estadísticos e influencia introducida por el trabajo. |
| Heterogeneidad estadística | El desacuerdo de pesos importa cuando cambian los gradientes locales. El método básico puede conservar deriva. |
| Fundamentación | Cotas expresas y ejemplos exactos. El alcance con escalas dependientes de la selección y solvers generales requiere las precisiones de §§6–7. |
| Evidencia | Cuadráticas, sintéticos y CIFAR permiten contrastar mecanismos. La reproducibilidad total de la selección sintética y de la tabla queda pendiente. |
| Complejidad, cómputo y comunicación | Coste marginal estimado bajo para SGD simple. Se añade una normalización escalar y metadatos mínimos. Falta un benchmark propio. |
| Ajuste e implementación | Candidato viable para estudiar en CPU con pocas variantes. Hay que declarar escala, tasa, presupuesto de ajuste y casos de cero trabajo para interpretar resultados. |
| Comparabilidad | Alta si se conserva solver, conjunto aceptado y trabajo. FedNova-Prox y momentum necesitan separar efectos adicionales. |
| Utilidad científica | Permite probar si una futura política de trabajo aporta algo sobre una referencia que ya corrige ponderaciones. Queda pendiente contrastar el estado del arte. |

## 12. Problemas abiertos y delimitación

**A** indica tratamiento explícito, **B** tratamiento bajo condiciones restrictivas, **C** cuestión fuera de la cobertura de estos PDF y **D** revisión pendiente en literatura posterior. La primera letra describe el alcance del original. Las líneas de literatura propuestas son temas de búsqueda posteriores.

| Cuestión | Clase y evidencia | Relevancia, relación y siguiente contraste |
|---|---|---|
| Asignación óptima de pasos | **C → D**. §5 recibe $\tau_i^t$ dadas. | Alta. Los tres pueden compararse bajo agenda común. Dificultad media con presupuestos discretos. Revisar programación adaptativa y FL con recursos limitados. |
| Presupuesto temporal de ronda | **B → D**. P1–3 motiva una ventana de trabajo. | Alta. Contrastar espera en FedAvg, parciales en FedProx y normalización de FedNova. Dificultad media. Revisar modelos de plazo, barreras y comunicación. |
| Capacidad dinámica | **B → D**. Teorema 3 trata trabajo y solvers variables con restricciones. | Alta. Contrastar agendas exógenas frente a trabajo dependiente de la ejecución. Dificultad media. Revisar disponibilidad dinámica y aprendizaje bajo plazos. |
| Correlación capacidad–datos | **C → D**. G selecciona según $p$ bajo un diseño específico. | Alta. El descarte o participación sesgada pueden afectar a los tres. Dificultad media-alta. Revisar disponibilidad sesgada y corrección por inclusión. |
| Participación parcial no uniforme | **B → D**. G admite muestreo por $p$ con reemplazo. | Media-alta. Contrastar con pesos por muestras y reglas parciales de FedAvg/FedProx. Revisar muestreo informativo, sin reemplazo y probabilidades de inclusión. |
| Cero pasos | **C → D**. $d_i$ requiere $s_i>0$. | Alta con plazos. FedAvg puede representar $\Delta_i=0$ y FedProx admite un punto inicial de baja precisión en condiciones distintas. Dificultad media. Revisar abandonos, datos no observados y positividad. |
| Comunicación | **B → D**. §5 y H describen vectores y estado. §6 señala coste adicional de reducción de varianza. | Media. Comparar mensajes base y bytes extra. Dificultad baja para bytes y mayor para latencia. Revisar compresión y costes de red. |
| Elección de escala global | **A/B → D**. Ec. (11), §5 y figura 7 ofrecen opciones y ablación parcial. | Alta. Distinguir escala implícita de FedAvg/FedProx y explícita de FedNova. Dificultad baja para una ablación inicial. Revisar tasas de servidor y escalado adaptativo. |
| Variación del progreso efectivo | **A**. §4.1 y B caracterizan varios solvers. | Alta. Con trabajo fijo pueden variar sus normas. Dificultad baja para SGD, media con estados de optimizador. Revisar normalización para solvers adaptativos si se amplía el alcance. |
| Deriva residual | **B → D**. $B,C$, C.5 y comparación de reducción de varianza. | Alta. FedProx cambia trayectoria y FedNova pesos. Dificultad baja en cuadráticas. Revisar SCAFFOLD, VRLSGD y análisis de puntos fijos de local SGD. |
| Tiempo hasta calidad | **C → D**. En §6 y S20 el eje es rondas. | Alta. Dificultad media con simulador idealizado y mayor para medición distribuida. Revisar evaluación por plazos y cómo registrar ejecuciones que no alcanzan el umbral. |
| Presupuesto computacional y energético | **B/C → D**. Teorema 3 cuenta minibatches. La publicación carece de balance energético. | El trabajo total ayuda a comparar los tres. Medir energía añade dificultad. Revisar perfiles de CPU, contabilidad de operaciones y coste por ejemplo. |
| Estabilidad con distintos solvers | **B → D**. S9–10 y S14 exigen cotas de tasa, escala y coeficientes. | Alta. Controlar conjuntamente tasa y $\mu$ también en FedProx. Dificultad media. Revisar momentum persistente, métodos adaptativos y escalas aleatorias si se usan. |
| Reproducción en hardware limitado | **C → D**. S19 indica clúster GPU. | Alta para factibilidad. Dificultad moderada con cuadráticas y modelos pequeños. Revisar benchmarks ligeros de FL y protocolos reproducibles en CPU. |

**Prioridades candidatas de coste acotado.** Comprobar si el desplazamiento se explica por ponderaciones o por deriva al variar $\eta$ en cuadráticas. Separar normalización y escala en un modelo pequeño. Contrastar trabajo fijo frente a un plazo explícito con igual umbral de calidad. La correlación capacidad–datos y la participación parcial pueden añadirse después de contar con un control de participación completa. La originalidad requiere revisión posterior.

**Pendientes de verificación documental, matemática y experimental.** Parámetros y ley de selección de la figura 5, respuestas repetidas o cero pasos, extremos y discretización de presupuestos aleatorios, semillas y checkpoints exactos de la tabla 1, convención del eje en figuras 6–7, correspondencia entre commit público y ejecuciones históricas, y alcance de las cotas con prefijos de solvers o escalas aleatorias. También siguen pendientes tutor, autoevaluación individual, implementación, reproducción, factibilidad CPU, calibración temporal y contribución.

## 13. Autoevaluación

La autoevaluación individual permanece **pendiente**. Las soluciones son material de referencia. Las valoraciones 9,7/10 y 9,9/10 evalúan respectivamente el informe técnico y la propuesta bibliográfica.

### 13.1. Diez preguntas

1. ¿Por qué dos clientes con el mismo número de épocas pueden completar distinto trabajo?
2. ¿Cuándo coinciden el objetivo ponderado por $p$ y el inducido por $w$?
3. ¿Qué pesos sobre las direcciones induce FedAvg con SGD y pasos desiguales?
4. ¿Qué representan $G_i,a_i,s_i,d_i$? ¿Qué ocurre si $s_i=0$?
5. ¿Cuándo recupera FedNova el promedio convencional y qué papel desempeña $\tau_{\rm eff}$?
6. ¿Cómo cambia el normalizador al usar proximidad o momentum local? ¿Por qué importa reiniciar el buffer?
7. ¿Qué término elimina $w=p$ y qué términos permanecen en la cota?
8. ¿Qué estimador es insesgado en G y cuándo podría fallar esa propiedad para la actualización completa?
9. ¿Cómo se reconcilian $14/11$, $14/19$, $3/2$ y $1$ en los ejercicios?
10. ¿Cómo diseñarías una comparación que distinga normalización, escala, aceptación y tiempo hasta calidad?

### 13.2. Soluciones razonadas

**Solución 1.** Tamaños locales y gestión del minibatch final determinan cuántos pasos contiene cada época. Velocidad y plazo condicionan cuántos pasos se llegan a ejecutar.

**Solución 2.** Basta $w=p$, o que las funciones sean idénticas. Pueden conservar el mismo mínimo con un minimizador común aun cuando las funciones mezcladas difieran. IID finito no implica igualdad de funciones empíricas.

**Solución 3.** Al factorizar $-\eta\sum_i p_i\tau_i d_i$ se obtiene $Z=\sum_i p_i\tau_i$ y $w_i=p_i\tau_i/Z$.

**Solución 4.** $G_i$ apila gradientes de la trayectoria, $a_i$ da su acumulación, $s_i$ es su norma L1 y $d_i$ la dirección normalizada. Con $s_i=0$ la división no está definida y hace falta una política de cobertura y aceptación.

**Solución 5.** Con las mismas contribuciones, pesos y participantes, $s_i=s$ y $\tau_{\rm eff}=s$ recuperan el promedio. La escala positiva multiplica la dirección global y afecta magnitud y estabilidad.

**Solución 6.** La proximidad produce potencias de $1-\eta\mu$. Momentum produce sumas de potencias de $\rho$. Un buffer persistente añade una contribución anterior a la ronda que queda fuera de la fórmula reiniciada.

**Solución 7.** Desaparece $2\chi^2_{p\|w}\kappa^2$ y deja de amplificarse la cota por el desacuerdo de ponderaciones. Persisten brecha inicial, varianza y deriva asociadas a pasos locales y escala.

**Solución 8.** La media de direcciones muestreadas estima $\sum_i p_i d_i$. Puede conservar deriva respecto a $\nabla F(x^t)$. Si se calcula la escala con los seleccionados, aparece una covarianza con la media.

**Solución 9.** $14/11$ y $14/19$ son los fijos exactos de FedAvg y FedNova para $\eta=1/2$. Al reducir la tasa después de calcular cada fijo, los límites son $3/2$ y $1$. El primero conserva reponderación por trabajo. El segundo elimina en ese límite el error de trayectoria de estas cuadráticas.

**Solución 10.** Igualaría participantes, minibatches, solver y trabajo para variar solo pesos, luego variaría la escala, y después cruzaría aceptación y proximalidad. Compararía calidad por rondas y por presupuestos medidos por separado. El resultado por ronda deja abierta la comparación temporal.

## 14. Actualización bibliográfica y verificación final

Se incorpora exactamente la fila autorizada de FedNova en la [matriz][matrix], con la clave `NEURIPS2020_564127c0` y el estado `estudio_tecnico_realizado; revision_cientifica_preliminar_aprobada; implementacion_y_reproduccion_pendientes`. La fila remite a P3–9 y a los localizadores del suplemento para solvers, selección, pruebas y evidencia experimental. La [referencia BibTeX][bib] conserva la identificación bibliográfica.

Python estándar verifica el CSV estricto, con 15 columnas, seis registros únicos, los seis metadatos iniciales, UTF-8 y estado exacto. Se comprueba la conservación byte a byte de la cabecera y los otros cinco registros, así como los saltos de línea. La nota se verifica separadamente al estar sin seguimiento, con los 14 apartados, cinco ejercicios, comprobación crítica adicional, diez preguntas y soluciones separadas. Las verificaciones algebraicas se realizan en memoria. Los enlaces a fuentes y código corresponden a los documentos y al commit consultados en la revisión.

La autorización científica previa abarcó actualizar FedNova en la matriz y crear esta nota. La autorización posterior abarca el cierre documental de la jornada. Los baselines definitivos, el protocolo y la contribución siguen pendientes.

### 14.1. Trabajo y resultados registrados en el cierre

Jornada 19 planificada para el 17/12/2026 y realizada el 04/12/2026, planificación v2.1. Antes del cierre, la ficha tenía **743 líneas, 38 bloques matemáticos y 14 apartados**, con cinco ejercicios, una comprobación adicional y diez preguntas con soluciones. El cierre registra el trabajo realizado y enlaza desarrollos bajo demanda. La matriz ya aprobada se conserva íntegra.

| Trabajo realizado | Recuperación |
|---|---|
| Revisión de las 13 páginas del artículo original de Wang et al. (2020) y las 20 del suplemento oficial. Identificación del commit público y remisión a los archivos permanentes. | §1 y §§8.1–8.3. |
| Inconsistencia del objetivo, formulación general con matrices de gradientes y vectores de acumulación, derivación exacta de pesos efectivos y divergencia chi-cuadrado. | §§2–4. |
| Normalización de FedNova, separación de la escala global, SGD, solver proximal, momentum reiniciado, tasas variables y pseudocódigo. | §5. |
| Teoremas 1, 2 y 3, supuestos, restricciones, reconstrucción de las pruebas, participación parcial y dependencia entre escala y dirección. | §§6–7 y §9.5. |
| Configuraciones experimentales, análisis de figuras y tabla. | §8. |
| Cinco ejercicios comparativos verificados, ocho puntos fijos y límites de tasa pequeña. | §9. |
| Comprobación crítica de (69) y (142), contraste de discrepancias y retirada de la supuesta errata del exponente $K^{3/4}$. | §§6.6–6.7. |
| Comparación de los tres métodos, baselines candidatos, cuestiones abiertas, autoevaluación y actualización bibliográfica aprobada. | §§10–14. |

### 14.2. Conclusiones, auditoría y continuidad científica

FedAvg agrega modelos de forma convencional y puede inducir pesos efectivos distintos de los estadísticos cuando el trabajo difiere. FedProx admite soluciones de calidad variable y modifica las trayectorias mediante proximalidad. Puede amortiguar el efecto del trabajo desigual y dejar una diferencia de ponderación. FedNova normaliza según la norma L1 del vector del solver, pondera con pesos estadísticos y permite elegir la escala global aparte. Corrige el desacuerdo de pesos dentro de su marco y las direcciones todavía reflejan las trayectorias. La asignación de trabajo es una decisión adicional. Los resultados por rondas de los tres métodos no establecen una ventaja universal en tiempo físico. Véanse §§10–11 y [las fichas de FedAvg][avg] y [FedProx][prox].

El ejemplo propio de §6.6 usa dos cuadráticas, pesos iguales, participación completa, descenso determinista desde el óptimo, tasa 0,1, proximalidad 10, pasos (1,2) y escala uno. El nuevo modelo es **199/200**, el objetivo sube **1/80000** y los lados de (142) son **1/8000 y 0**. (69) falla cuando se sustituyen los desplazamientos intermedios por prefijos del vector final. (142) falla bajo las condiciones explícitas examinadas. El alcance respecto al teorema 3 completo, la originalidad y su posible tratamiento posterior quedan pendientes. Es una auditoría técnica de alcance acotado y no una prioridad nueva.

Las recomendaciones de §11.1 se conservan como candidatas, incluido controlar conjuntamente tasa, pasos y proximalidad. Las prioridades altas y secundarias de búsqueda se registran en [preguntas][questions], sin inferir vacíos del estado del arte. Continúan pendientes la autoevaluación individual, las validaciones del tutor, implementación, reproducción, factibilidad en CPU, calibración temporal y las decisiones definitivas de baselines, protocolo y contribución. Las valoraciones de 9,7/10 y 9,9/10 corresponden al informe y a la propuesta bibliográfica. El commit público de §1 identifica código consultado. Su correspondencia con los experimentos históricos requiere evidencia adicional.

### 14.3. Preparación del día 20 — arXiv MCP

Para la siguiente jornada, planificada el **18/12/2026**, se registran objetivos preparatorios:

1. Revisar la herramienta prevista `arxiv-mcp-server` y comprobar compatibilidad con Codex.
2. Revisar procedencia, requisitos de instalación y configuración, y herramientas MCP disponibles.
3. Validar consultas bibliográficas reales y definir un flujo complementario entre OpenAlex y arXiv.
4. Mantener Zotero y Better BibTeX para gestión bibliográfica y evitar duplicar referencias o consultas.
5. Preparar búsquedas posteriores sobre las prioridades científicas de la semana.

El cierre actual solo documenta estos objetivos. La jornada 20 y el versionado definitivo del día 19 quedan pendientes.

### 14.4. Validaciones del cierre

Se verificó con Python estándar la conservación byte a byte de los apartados técnicos 1–13, los 38 bloques matemáticos y los enlaces permanentes. La matriz conserva los bytes de la versión aprobada: CSV estricto con seis registros únicos y quince columnas. Se comprobaron también UTF-8, los enlaces locales, coherencia documental y ausencia de cambios en BibTeX, alcance y fichas anteriores. La revisión de los cambios y la búsqueda por patrones no detectaron credenciales, tokens ni rutas privadas añadidas.

Se ejecutaron `git status --short`, `git diff --stat` y `git diff --check`, con comprobación separada de esta nota sin seguimiento. Git mantuvo la advertencia del archivo global de exclusiones y la de futura conversión LF a CRLF en decisiones y preguntas. No se modificó la configuración. HEAD permanece en el commit de partida, con índice vacío.

[questions]: ../../questions.md
[ne]: https://proceedings.neurips.cc/paper_files/paper/2020/hash/564127c03caab942e503ee6f810f54fd-Abstract.html
[p]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf
[p1]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf#page=1
[p2]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf#page=2
[p3]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf#page=3
[p4]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf#page=4
[p6]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf#page=6
[p7]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf#page=7
[p8]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf#page=8
[p9]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf#page=9
[s]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf
[s1]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=1
[s2]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=2
[s4]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=4
[s6]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=6
[s9]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=9
[s10]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=10
[s13]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=13
[s14]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=14
[s15]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=15
[s19]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=19
[s20]: https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Supplemental.pdf#page=20
[commit]: https://github.com/JYWa/FedNova/commit/47b4e096dfb19dc43c728896fff335a5befb645d
[train]: https://github.com/JYWa/FedNova/blob/47b4e096dfb19dc43c728896fff335a5befb645d/train_LocalSGD.py
[launch]: https://github.com/JYWa/FedNova/blob/47b4e096dfb19dc43c728896fff335a5befb645d/launch_exp.sh
[util]: https://github.com/JYWa/FedNova/blob/47b4e096dfb19dc43c728896fff335a5befb645d/util_v4.py
[optim]: https://github.com/JYWa/FedNova/blob/47b4e096dfb19dc43c728896fff335a5befb645d/distoptim/FedNova.py
[avg]: semana_04_dia_02.md
[prox]: semana_04_dia_03.md
[skill]: ../../../.agents/skills/literature-audit/SKILL.md
[matrix]: ../../papers/literature-matrix.csv
[bib]: ../../../references/references.bib
