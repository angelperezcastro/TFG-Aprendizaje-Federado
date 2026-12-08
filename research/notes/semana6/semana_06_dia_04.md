# Semana 6, día 4 — Sensibilidad al divisor y a la entrega

- **Jornada 29/121.** Fecha prevista **31/12/2026**. Fecha efectiva **08/12/2026**.
- **Estado.** Jornada cerrada documentalmente con veredicto **APTO CON PENDIENTES DOCUMENTADOS**.
- **Objetivos V2.1.** Explorar E a partir de sus antecedentes, derivar propiedades y contrastarla conceptualmente con los métodos de referencia. Formulación provisional para revisión. F sigue como segunda candidata y C como alternativa.

## 1. Comparación condicionada a una ronda

Se parte de la [jornada 26, §4](semana_06_dia_01.md). Condicionar al historial previo al sorteo, incluido el modelo inicial. Los pesos objetivo $\omega_i$ suman uno. Para cada cliente con peso positivo, $0<e_i,\widehat e_i\le1$ son las probabilidades real y estimada de entrega válida tras invitación. En este contraste toda entrega válida se incorpora. El trabajo previsto $\widehat s_i>0$ estima el coeficiente del solver representado en la actualización. La política asigna un número de pasos, el cliente ejecuta los que permite la ruta y el agregado puede incorporar solo un prefijo. Para SGD simple a tasa constante, $s_i$ cuenta los pasos **del desplazamiento**. En otros solvers se requiere su coeficiente de acumulación. Un intento fallido puede consumir trabajo.

Con $\alpha=1$, definir $c=\sum_j\omega_j/\widehat e_j$ y sortear con $p_i=\omega_i/(c\widehat e_i)$. En la comparación de divisores se conservan sorteos, realizaciones potenciales de trabajo, dirección y entrega, y escala global. Hay $K>0$ extracciones con reemplazo, se cuentan las multiplicidades y se divide por $K$ incluso si hay fallos. Cada entrega aporta la dirección multiplicada por $s_i/B_i$, con divisor observado $B_i=s_i$ o previsto $B_i=\widehat s_i$. Solo se evalúa el cociente para una actualización válida de trabajo positivo y divisor positivo. Fuera de ese dominio la contribución analítica es cero. El protocolo para ceros y parciales sigue abierto.

Para el cálculo escalar con trabajo fijo tras condicionar, multiplicar por $c$ da coeficientes esperados $\omega_i r_i$, pues $cp_ie_i=\omega_i e_i/\widehat e_i$. Así,
$$
r_i^{\rm obs}=e_i/\widehat e_i,\qquad
r_i^{\rm prev}=(e_i/\widehat e_i)(s_i/\widehat s_i).
$$
Los factores son adimensionales. Su suma ponderada es la masa esperada. Dividir cada coeficiente por esa masa positiva produce los pesos relativos esperados en el sentido de E1. Interpretarlos como coeficientes de las direcciones potenciales medias requiere separabilidad en media entre entrega y dirección. El §3 levanta ese supuesto para el divisor observado.

## 2. Compensación y fronteras exactas

**Contraejemplo.** Para dos clientes equiponderados, prever $(50,50)$ pasos y ejecutar $(100,50)$, con entregas que representan todo el trabajo al tener éxito. Con $\widehat e=(0,8;\ 0,8)$ y $e=(0,4;\ 0,8)$, los factores previstos son $(1,1)$ y los observados $(1/2,1)$. Las masas respectivas son $1$ y $3/4$, los pesos relativos $(1/2,1/2)$ y $(1/3,2/3)$ y las distancias de variación total (TV) a la distribución objetivo son $0$ y $1/6$. Al observar el trabajo desaparece el factor dos que compensaba exactamente el error de entrega del primer cliente.

**Regiones.** Sean $x=r_1^{\rm obs}/r_2^{\rm obs}>0$ e $y=(s_1/\widehat s_1)/(s_2/\widehat s_2)>0$. Para $z=x$ o $xy$, el primer peso es $z/(1+z)$ y la TV es $D(z)=|z-1|/[2(1+z)]=\tfrac12\tanh(|\log z|/2)$. Por monotonía estricta, observar el trabajo reduce la TV exactamente cuando $|\log x|<|\log(xy)|$. Al elevar al cuadrado y restar se obtiene $\log y\,(2\log x+\log y)>0$.

- **Menor TV observada** si $y<\min(1,x^{-2})$ o $y>\max(1,x^{-2})$.
- **Menor TV prevista** si $y$ queda estrictamente entre $1$ y $x^{-2}$. La compensación es exacta para $y=1/x$.
- **Igualdad** si $y=1$ (mismos pesos) o $y=x^{-2}$ (pesos intercambiados). Con $x=1$ el observado es exacto y solo hay empate para $y=1$. Al tender $z$ a cero o infinito la TV tiende a $1/2$. Los ceros exactos quedan fuera del dominio logarítmico.

Estas fronteras corresponden a dos clientes con pesos objetivo iguales. Describen pesos relativos y dejan abierta la comparación vectorial.

Las dos fronteras se cortan únicamente en $(x,y)=(1,1)$, pues la raíz positiva de $x^{-2}=1$ es $x=1$.

## 3. Sesgo de la dirección y varianza

Sea $D_i$ la dirección potencial integrable bajo el trabajo considerado, definida incluso en un estado que impediría la entrega. Aquí $D_i$ denota un vector, no el dataset de la jornada 27. Todas las esperanzas por cliente condicionan al historial y a su invitación. Sean $\mu_i=\mathbb E[D_i]$ y $Z_i$ el indicador de entrega válida con trabajo positivo, de media $e_i$. Por definición componente a componente,
$$
\mathbb E[Z_iD_i]=e_i\mu_i+\operatorname{Cov}(Z_i,D_i).
$$
Con divisor observado y la escala anterior, $G=(c/K)\sum_{k=1}^K Z_{i_k}D_{i_k}$, donde cada sumando corresponde al intento $k$ y un fallo aporta cero. Por linealidad, $\mathbb E[G]=\sum_i(\omega_i/\widehat e_i)\mathbb E[Z_iD_i]$. Restando $G_\star=\sum_i\omega_i\mu_i$ resulta
$$
\mathbb E[G]-G_\star=
\sum_i\omega_i(e_i/\widehat e_i-1)\mu_i+
\sum_i(\omega_i/\widehat e_i)\operatorname{Cov}(Z_i,D_i).
$$
El primer término se anula con probabilidades exactas. El segundo se anula con separabilidad en media, pues la covarianza es $e_i(\mathbb E[D_i\mid Z_i=1]-\mu_i)$. También caben cancelaciones vectoriales dentro de cada suma o entre ambas. Los dos términos tienen unidades de dirección. Para desplazamientos se multiplican ambos lados por la misma tasa y signo $-\eta$. El objetivo promedia direcciones de trayectorias locales que pueden presentar deriva respecto del gradiente global en el punto inicial. Las direcciones no recibidas requieren una referencia potencial controlada para evaluar el sesgo.

**Estabilidad.** Para un cliente con dirección constante uno, entrega Bernoulli de probabilidad conocida $0<e\le1$ y un intento, $c=1/e$ y $X=Z/e$. Como $Z^2=Z$, $\mathbb E[X]=1$, $\mathbb E[X^2]=1/e$ y $\operatorname{Var}(X)=(1-e)/e$. Vale cero en $e=1$ y diverge al aproximarse a cero por la derecha. Una media correcta admite realizaciones muy dispersas. La varianza federada depende también de selección, direcciones y dependencia entre intentos.

## 4. Antecedentes y controles para una futura evaluación

| Comparador | Qué permite distinguir |
|---|---|
| FedAvg | La media por muestras de desplazamientos locales incorpora la magnitud acumulada del trabajo. Sirve de referencia convencional. [McMahan et al., algoritmo 1](https://proceedings.mlr.press/v54/mcmahan17a.html) |
| FedNova | Normaliza por el coeficiente del solver y aplica una escala común. E aísla el origen del divisor bajo un muestreo explícito por entrega. [Wang et al., §§3 y 5](https://arxiv.org/abs/2007.07481) |
| FedACS | Corrige la influencia mediante muestreo bajo su modelo de trabajo y entrega. El conocimiento imperfecto del fallo ya se plantea como problema. E particulariza el exponente y compara dos divisores. [Weng et al., §VI, ecs. 25–27 y nota 3](https://arxiv.org/html/2505.11304v4) |
| FedAU | Estima pesos de participación y relaciona su error con convergencia. Aquí la entrega se condiciona a haber sido invitado. [Wang y Ji, algoritmo 2 y teoremas 2–3](https://arxiv.org/pdf/2306.03401v3) |
| Zeng et al. | Combinan predicción temporal, asignación de épocas y FedNova. El error al asignar trabajo puede propagarse tanto al desplazamiento como a la entrega. [§3.4, ec. 12 y algoritmo 2](https://doi.org/10.1155/2022/6887040) |
| Previsto, control construido | Usa $\widehat s_i$ en el divisor. El contraejemplo y las fronteras ofrecen valores exactos para verificar una implementación. |
| Observado con entrega estimada | Usa el trabajo incorporado. Aísla el error de entrega en los factores escalares y conserva el término de dependencia vectorial. |
| Observado con entrega real, oráculo | Sustituye $\widehat e$ por $e$ en la distribución y su constante. Puede cambiar el sorteo respecto del caso estimado. Es un control separado del contraste puro entre divisores. Puede conservar sesgo por entrega informativa. |

**Alcance.** Las igualdades son deducciones propias del modelo y controles verificables. Las preguntas empíricas siguen siendo las de la [jornada 28](semana_06_dia_03.md): cuánto cambia la distorsión y si aumenta el sesgo en escenarios informativos preespecificados. El efecto sobre calidad a presupuesto fijo y tiempo hasta objetivo requiere evaluación con el [reloj de la jornada 27](semana_06_dia_02.md). Siguen pendientes la calibración, las trazas, los presupuestos, la métrica primaria, las reglas de recepción y la elección con el tutor. La comparación conceptual no establece originalidad ni compromete desarrollar E y F conjuntamente.

**Auditoría de cierre frente a `8fa17f1`.** Se recalcularon las masas y la TV del contraejemplo, las regiones de superioridad, la esperanza vectorial con escala común y los dos momentos del control escalar. Se explicitó la intersección de las fronteras. En el §3, una covarianza individual distinta de cero es compatible con sesgo global nulo si los vectores ponderados se cancelan entre clientes. Los comparadores, las hipótesis y el reloj son coherentes con las jornadas 26–28. Cumplidos los tres objetivos V2.1, sin hallazgos críticos, altos o medios que afecten a la validez. Cobertura acumulada de **29/121 jornadas (23,97 %)**.
