# Semana 4 — Día 3: Ficha técnica de FedProx y trabajo local desigual

**Fase:** Revisión bibliográfica y preparación de la propuesta\
**Fecha planificada:** 16/12/2026\
**Fecha real de realización:** 04/12/2026\
**Jornada:** 18 de 121 previstas; semana 4, día de trabajo 3\
**Dedicación prevista:** 3 horas; no es un registro de horas reales\
**Referencia Git de partida:** `bb1d85333e16b84b542c35579f878044fbb6b823`\
**Estado:** estudio técnico realizado y revisión científica preliminar aprobada; implementación y reproducción pendientes. Día 18 cerrado documentalmente por instrucción expresa del usuario tras aprobar la actualización científica. Sin staging, commit ni push; versionado pendiente de autorización posterior. No se cierra la semana 4 ni se aprueba el protocolo experimental.

**Resumen ejecutivo.** FedProx permite admitir soluciones locales de calidad variable e introduce una penalización proximal respecto al modelo global. La aceptación de trabajo parcial y la proximalidad son mecanismos distintos. El análisis ofrece garantías condicionadas de descenso esperado y estacionariedad; los experimentos presentan pérdida y exactitud principalmente por rondas, sin demostrar una aceleración temporal física. Los desarrollos didácticos muestran que un parámetro proximal positivo no elimina necesariamente el desplazamiento del punto fijo con trabajo desigual. FedProx permanece como baseline candidato prioritario, sin selección definitiva ni novedad científica reivindicada.

## 1. Fuentes y procedencia

Li, Tian; Sahu, Anit Kumar; Zaheer, Manzil; Sanjabi, Maziar; Talwalkar, Ameet; Smith, Virginia (2020). *Federated Optimization in Heterogeneous Networks*. Proceedings of Machine Learning and Systems, 2, 429–450.

- **Clave Better BibTeX:** `liFederatedOptimizationHeterogeneous2020`.
- **Identificador del preprint:** `arXiv:1812.06127`; no se presenta como DOI editorial.
- [Publicación oficial](https://proceedings.mlsys.org/paper/2020/hash/1f5fe83998a09396ebe6477d9475ba0c-Abstract.html).
- [PDF oficial, incluidos los apéndices](https://proceedings.mlsys.org/paper_files/paper/2020/file/1f5fe83998a09396ebe6477d9475ba0c-Paper.pdf).
- [Preprint identificado](https://arxiv.org/abs/1812.06127), no utilizado como evidencia complementaria en este estudio.
- [Implementación original identificada](https://github.com/litian96/FedProx), no inspeccionada ni ejecutada durante esta jornada.
- [Matriz bibliográfica](../../papers/literature-matrix.csv), [BibTeX](../../../references/references.bib), [antecedente del día 16](semana_04_dia_01.md) y [estudio de FedAvg del día 17](semana_04_dia_02.md).

Se leyeron las 22 páginas del PDF oficial completo, incluidas referencias y apéndices, durante el estudio técnico anterior. Se inspeccionaron visualmente los elementos relevantes de algoritmos, ecuaciones, figuras y tabla. Ninguna sección quedó inaccesible. Se reutiliza esa evidencia en esta consolidación, sin repetir identificación bibliográfica mediante OpenAlex ni consultar nuevas fuentes externas.

Todos los localizadores de esta ficha son **páginas PDF, contando desde la primera como 1**, distintas de las páginas editoriales 429–450. La sección A contiene las demostraciones; B, relaciones con antecedentes; C, configuraciones y evidencia adicional.

Se aplican AGENTS.md y `literature-audit`: propuesta, revisión humana y aplicación posterior expresamente autorizada. Según el usuario, el informe técnico recibió **9,6/10** y la propuesta bibliográfica **9,8/10** en revisiones externas. No son calificaciones del estudiante ni sustituyen la revisión metodológica del tutor. La autoevaluación individual sigue pendiente.

| Tipo de contenido | Significado en esta ficha |
|---|---|
| Original | Formulación, resultado, configuración o afirmación de la publicación oficial. |
| Derivación propia | Desarrollo matemático explicativo elaborado para el TFG. |
| Ejemplo didáctico | Problema construido para comprender un mecanismo; no experimento real. |
| Interpretación preliminar | Lectura propia todavía pendiente de contraste o implementación. |
| Recomendación candidata | Propuesta metodológica sin aprobación definitiva. |
| Pendiente | Aspecto no comprobado o insuficientemente especificado. |

## 2. Motivación y alcance

### 2.1. Problema original

FedProx estudia optimización federada con participación limitada, datos heterogéneos y clientes capaces de completar distintas cantidades de trabajo local. Su propuesta combina dos mecanismos:

1. Admitir soluciones locales parciales, expresadas mediante una condición de inexactitud.
2. Penalizar la distancia al modelo global recibido para controlar las trayectorias locales.

Descartar clientes que no completan un presupuesto prefijado desperdicia su trabajo. Admitir actualizaciones parciales sin controlar el entrenamiento local puede producir trayectorias problemáticas cuando los objetivos difieren. El artículo aporta un marco proximal, condiciones suficientes de convergencia y una evaluación mediante simulaciones. **Evidencia original:** PDF1–5, §§1–3; garantías en PDF5–7, §4.

### 2.2. Tres dimensiones de heterogeneidad

| Dimensión | Qué describe | Ejemplo |
|---|---|---|
| Capacidad o condiciones del sistema | Recursos, disponibilidad y restricciones de cómputo o comunicación. | Menor CPU disponible o ventana de ejecución más corta. |
| Trabajo efectivamente realizado | Cómputo local completado en una ronda. | Cinco pasos frente a veinte pasos. |
| Heterogeneidad estadística | Diferencias entre distribuciones y objetivos locales. | Distintas clases, características o cantidades de datos. |

La capacidad puede causar trabajo desigual, pero no son equivalentes. Asignar épocas diferentes simula un efecto de la heterogeneidad de sistemas; no reproduce automáticamente la capacidad física de los dispositivos. Una misma cantidad de épocas tampoco implica igual número de pasos con tamaños locales diferentes.

**Interpretación preliminar propia:** si lentitud y datos están relacionados, descartar sistemáticamente clientes lentos puede alterar la población representada. El artículo no establece por ello una garantía general de representatividad o equidad.

### 2.3. Aportaciones y exclusiones

**Original:** marco compatible con distintos solvers; soluciones locales inexactas variables entre clientes y rondas; garantías condicionadas; evaluación con heterogeneidad estadística y de sistemas.

El marco no proporciona por sí solo una asignación óptima de pasos, una normalización explícita general del trabajo desigual ni una garantía universal de alcanzar el mínimo global. Tampoco se demuestra una aceleración física de entrenamiento ni se establecen aquí garantías adicionales de privacidad diferencial, tolerancia bizantina o ejecución asíncrona. Estas exclusiones delimitan lo estudiado; no impiden combinaciones posteriores con mecanismos adicionales.

### 2.4. Relación con el TFG

La pregunta central es cómo interactúan trabajo desigual y agregación. FedProx es pertinente porque permite aceptar trabajo parcial y modifica las trayectorias locales, mientras que su agregación no divide explícitamente cada actualización por el número de pasos realizados. Es necesario distinguir estabilización local, aceptación, normalización, consistencia del objetivo y eficiencia temporal. No se deduce una contribución novedosa del TFG a partir de esta distinción.

## 3. Notación y formulación matemática

### 3.1. Símbolos y unidades

| Símbolo | Significado |
|---|---|
| $N$ | Número total de clientes en la notación de FedProx. |
| $K$ | Número de participantes seleccionados por ronda. |
| $n_k$ | Número de muestras locales. |
| $p_k$ | Peso poblacional, no negativo y con suma uno. |
| $F_k$; $f$ | Objetivo local; objetivo global. |
| $h_k(w;c)$ | Objetivo proximal, reservado exclusivamente a esta función. |
| $\lambda_k$ | Curvatura positiva de una cuadrática didáctica. |
| $w^t$; $c$ | Modelo global al inicio de ronda; centro proximal fijo en esa ronda. |
| $w_k^{t,j}$; $u_k$ | Iterado local; modelo local final. |
| $\tau_k^t$; $E$; $b$ | Pasos efectivos; épocas; tamaño de minibatch. |
| $\eta$; $\mu$ | Tasa de aprendizaje; parámetro proximal. |
| $\gamma_k^t$ | Tolerancia de inexactitud, no un número de pasos. |
| $L$; $L_-$; $\bar\mu$ | Suavidad; cota de curvatura negativa; $\mu-L_-$. |
| $B(w)$; $B_\epsilon$ | Disimilitud local; cota fuera de una región de estacionariedad. |
| $\rho$ | Coeficiente de descenso de la cota teórica. |

El $K$ de FedProx no debe trasladarse automáticamente al $K$ empleado para la población total en otras exposiciones de FedAvg. El parámetro de disimilitud $B$ tampoco es el tamaño de minibatch de FedAvg; aquí se utiliza $b$ para este último.

### 3.2. Objetivo global

**Original, PDF3, §3, ecuación (1):**

$$
\min_w f(w)=\sum_{k=1}^{N}p_kF_k(w)=\mathbb E_k[F_k(w)],
\qquad p_k\geq0,\quad\sum_kp_k=1.
$$

Es habitual tomar $p_k=n_k/\sum_i n_i$. El objetivo local puede expresarse como esperanza sobre una distribución local o riesgo empírico:

$$
F_k(w)=\frac1{n_k}\sum_{i=1}^{n_k}\ell(w;x_{ki}),
\qquad \nabla f(w)=\sum_kp_k\nabla F_k(w).
$$

La estructura global coincide con la estudiada para FedAvg. El cambio principal aparece en el problema que cada cliente resuelve durante una ronda.

### 3.3. Objetivo proximal, gradiente y Hessiano

**Original, PDF4, §3.2, ecuación (2):**

$$
h_k(w;w^t)=F_k(w)+\frac\mu2\|w-w^t\|^2.
$$

El centro $w^t$ permanece fijo durante la resolución local. Sus derivadas son

$$
\nabla h_k(w;w^t)=\nabla F_k(w)+\mu(w-w^t),
\qquad \nabla^2h_k(w;w^t)=\nabla^2F_k(w)+\mu I.
$$

Si $\nabla^2F_k(w)\succeq-L_-I$, entonces

$$
\nabla^2h_k(w;w^t)\succeq(\mu-L_-)I=\bar\mu I.
$$

La condición $\mu>L_-$ hace al subproblema fuertemente convexo con parámetro $\bar\mu>0$. Es una condición suficiente del análisis, no necesaria para toda convergencia posible. Con $\mu=L_-$, la cota solo asegura semidefinición positiva; no fuerte convexidad. **Localizador:** PDF6, teorema 4.

### 3.4. Diferencia frente a L2 y restricción de distancia

**Derivación propia:**

$$
\frac\mu2\|w-w^t\|^2
=\frac\mu2\|w\|^2-\mu\langle w,w^t\rangle
+\frac\mu2\|w^t\|^2.
$$

No equivale a añadir únicamente L2 centrada en cero: existe un término lineal dependiente del modelo recibido y el centro cambia entre rondas. Es una penalización suave, no una restricción estricta $\|w-w^t\|\leq R$. Las cotas de desplazamiento requieren hipótesis y dependen de la escala del gradiente, curvatura, precisión y $\mu$.

### 3.5. SGD local y primer paso

Para un gradiente de minibatch $g_k^{t,j}$, la especialización mediante SGD es

$$
w_k^{t,j+1}=w_k^{t,j}
-\eta\left[g_k^{t,j}+\mu(w_k^{t,j}-w^t)\right].
$$

La formulación original admite un solver abstracto; los experimentos utilizan SGD. Otro optimizador puede encajar en el marco si produce la precisión requerida, sin conservar automáticamente trayectorias ni garantías operativas.

Si $w_k^{t,0}=w^t$, el primer paso es

$$
w_k^{t,1}=w^t-\eta g_k^{t,0}.
$$

El término proximal es cero inicialmente. Con exactamente un paso, misma inicialización, tasa y minibatch, no modifica la actualización. Una época puede contener muchos pasos: $E=1$ no implica equivalencia de toda la trayectoria.

### 3.6. Equivalencia condicionada con FedAvg

Con $\mu=0$, $h_k(w;w^t)=F_k(w)$. La equivalencia completa exige además el mismo muestreo, participantes aceptados, agregación, optimizador y estado, tasa, inicialización, minibatches, orden de datos y cantidad de trabajo. FedProx con $\mu=0$ que acepta parciales no coincide con la variante experimental de FedAvg que los descarta.

## 4. Inexactitud de las soluciones locales

### 4.1. Definición original y residual

**Original, PDF3–4, definiciones 1–2:** un punto $u$ es una solución $\gamma$-inexacta si

$$
\|\nabla h(u;w_0)\|\leq\gamma\|\nabla h(w_0;w_0)\|,
\qquad\gamma\in[0,1].
$$

En el cliente $k$ y ronda $t$:

$$
\|\nabla F_k(u)+\mu(u-w^t)\|
\leq\gamma_k^t\|\nabla F_k(w^t)\|.
$$

El gradiente inicial proximal coincide con el de $F_k$ porque el punto inicial es el centro.

### 4.2. Casos límite y tolerancia mínima admisible

| Caso | Interpretación |
|---|---|
| $\gamma=0$ | Residual final nulo; identifica el mínimo único si el subproblema es fuertemente convexo. |
| $\gamma$ pequeño | Exigencia fuerte de reducción del residual relativo. |
| $\gamma$ cercano a uno | Condición de calidad débil. |
| $\gamma=1$ | El propio punto inicial es admisible sin progreso. |

Con residual inicial no nulo, sea

$$
R=\frac{\|\nabla h(u;w_0)\|}{\|\nabla h(w_0;w_0)\|}.
$$

Si $R\in[0,1]$, la tolerancia mínima admisible es $\gamma_{\min}=R$ y cualquier $\gamma\in[R,1]$ certifica el punto. **Si $R>1$, no existe un $\gamma$ admisible según la definición original.** No se denomina a ese cociente una tolerancia admisible.

Si el gradiente inicial es cero, el cociente no está definido: se utiliza la desigualdad original, que exige residual final cero. En problemas no convexos, estacionariedad no implica mínimo global. La interpretación como resolución exacta del mínimo queda justificada bajo las condiciones de fuerte convexidad del subproblema.

### 4.3. Residual, distancia y trabajo

La condición mide calidad residual, no distancia, disminución de pérdida, pasos, épocas o tiempo. Si $h_k$ es $\bar\mu$-fuertemente convexa y $\hat u_k$ es su minimizador,

$$
\|u_k-\hat u_k\|
\leq\frac{\|\nabla h_k(u_k;w^t)\|}{\bar\mu}
\leq\frac{\gamma_k^t}{\bar\mu}\|\nabla F_k(w^t)\|.
$$

Esta relación necesita fuerte convexidad. El mismo número de pasos puede producir residuales diferentes por curvatura, datos, ruido o estado inicial. Incluso con iguales épocas, no hay una identidad matemática que imponga un $\gamma$ común.

### 4.4. Variación entre clientes y rondas

El marco permite $\gamma_k^t$ variable. Representa distintas calidades de resolución, pero no determina una política de recursos ni una asignación óptima de pasos. En PDF8, §5.2, se asignan cantidades diferentes de trabajo y se asocian a una inexactitud implícita; no se documenta una medición sistemática de $\gamma_k^t$ ni una parada experimental que verifique su desigualdad. Son condiciones matemáticas y realización operativa diferentes.

## 5. Algoritmos, muestreo y agregación

### 5.1. Algoritmos 1 y 2

**Fuente original:** PDF4, algoritmos 1–2. El pseudocódigo siguiente es explicativo, no implementación del proyecto.

```text
Entradas comunes: w⁰, T rondas, N clientes, K participantes y pesos pₖ.
Algoritmo 1: además tasa η y E épocas para SGD local.
Algoritmo 2: además μ y requisitos de precisión γₖᵗ para un solver local.

Para t = 0, ..., T-1:
    seleccionar Sₜ según el esquema de muestreo especificado
    enviar wᵗ a los participantes

    en paralelo, para cada participante k:
        Algoritmo 1:
            inicializar en wᵗ
            ejecutar SGD sobre Fₖ durante E épocas
            devolver el modelo final uₖ

        Algoritmo 2:
            inicializar en wᵗ y mantener fijo ese centro
            resolver aproximadamente hₖ(w;wᵗ)
            obtener un punto γₖᵗ-inexacto uₖ
            devolver el modelo final uₖ

    cerrar la ronda síncrona y agregar los modelos aceptados
    en la formulación teórica: wᵗ⁺¹ = (1/K) · suma de uₖ seleccionados
```

Los clientes transmiten modelos finales, sin necesidad de transmitir sus datos locales. Admitir soluciones parciales no convierte el esquema en asíncrono.

### 5.2. Esquemas teórico y experimental

| Aspecto | Algoritmos y análisis | Experimentos |
|---|---|---|
| Selección | Según los pesos $p_k$. | Uniforme. |
| Agregación | Promedio uniforme de modelos seleccionados. | Pesos proporcionales a muestras locales. |
| Cobertura | Bajo los supuestos teóricos. | Los autores indican que ese cambio no está cubierto por su análisis. |

La distinción se declara en PDF8, §5.1, y PDF18, C.2. PDF22, C.3.4 y figura 12, compara los dos esquemas empíricamente. No se transfieren automáticamente las garantías entre ellos.

### 5.3. Estimador teórico y reemplazo

**Derivación propia:** si $I_1,\ldots,I_K$ son extracciones independientes con reemplazo y $\Pr(I_r=k)=p_k$, para soluciones locales fijadas,

$$
\widehat u=\frac1K\sum_{r=1}^{K}u_{I_r},
\qquad\mathbb E[\widehat u]=\sum_kp_ku_k.
$$

La selección aporta la ponderación poblacional. El artículo habla de subconjunto y probabilidades $p_k$, pero no explicita inequívocamente todos los detalles de reemplazo. Su demostración utiliza un control de varianza de orden $1/K$, compatible con extracciones independientes. No se registra esa interpretación como implementación histórica verificada.

Sin reemplazo, si $\pi_k$ es la probabilidad de inclusión,

$$
\mathbb E\left[\frac1K\sum_{k\in S}u_k\right]
=\sum_k\frac{\pi_k}{K}u_k.
$$

Para recuperar $\sum_kp_ku_k$ mediante esa media se necesita $\pi_k=Kp_k$, cuando sea factible. Las probabilidades conjuntas afectan a la varianza. Deben distinguirse probabilidades de una extracción y probabilidades de inclusión.

### 5.4. Estimador experimental y contraejemplo

La interpretación habitual de pesos proporcionales a muestras entre participantes es

$$
\widehat u_S=\frac{\sum_{k\in S}n_ku_k}{\sum_{k\in S}n_k}.
$$

Es un estimador de razón, generalmente sesgado para la media poblacional ponderada cuando se selecciona uniformemente y los tamaños difieren.

**Contraejemplo didáctico:** dos clientes con $p_1=0.1$, $p_2=0.9$ y selección uniforme de uno dan

$$
\mathbb E[\widehat u]=\tfrac12u_1+\tfrac12u_2
\neq0.1u_1+0.9u_2
$$

en general. Con tamaños iguales y selección uniforme de $K$ clientes distintos, la media participante sí es insesgada para la media poblacional uniforme. Queda pendiente comprobar reemplazo y renormalización exacta después del descarte en el código original.

### 5.5. Tres convenciones de participación parcial

Se recuperan del día 17 $\Delta_k=u_k-w^t$ y $P_S=\sum_{k\in S}p_k$:

$$
A_{\mathrm{norm}}=\sum_{k\in S}\frac{p_k}{P_S}u_k,
\qquad
A_{\mathrm{cero}}=\sum_{k\in S}p_ku_k=P_SA_{\mathrm{norm}},
$$

$$
A_\Delta=w^t+\sum_{k\in S}p_k\Delta_k
=(1-P_S)w^t+P_SA_{\mathrm{norm}}.
$$

La primera normaliza entre participantes; la segunda asigna implícitamente modelo cero a ausentes; la tercera conserva el modelo previo para su masa. El esquema experimental de FedProx corresponde conceptualmente a la primera si se normalizan pesos entre aceptados. La convención histórica exacta ejecutada por FedAvg permanece pendiente de verificación, según la nota del día 17, §5.

## 6. Análisis teórico de convergencia

### 6.1. Suavidad, curvatura y condiciones

**Original, PDF5–7, §4:** se exige suavidad local

$$
\|\nabla F_k(x)-\nabla F_k(y)\|\leq L\|x-y\|,
$$

control de curvatura $\nabla^2F_k\succeq-L_-I$, $\bar\mu=\mu-L_->0$, disimilitud acotada, soluciones locales suficientemente precisas y condiciones de participación y parámetros que hagan $\rho>0$. El caso convexo permite tomar $L_-=0$. La teoría no certifica que un número arbitrario de pasos de cualquier solver satisfaga la precisión.

### 6.2. Disimilitud y convención excepcional

**Original, PDF5, definición 3:**

$$
\mathbb E_k\|\nabla F_k(w)\|^2
\leq B^2\|\nabla f(w)\|^2,
\qquad
B(w)=\sqrt{\frac{\mathbb E_k\|\nabla F_k(w)\|^2}{\|\nabla f(w)\|^2}}
$$

cuando el gradiente global es no nulo. La esperanza utiliza $p_k$. Jensen implica $B(w)\geq1$. Mide magnitudes locales frente a su promedio; puede crecer cuando los gradientes se cancelan.

**Convención excepcional original, nota al pie 2 de PDF5:** se establece $B(w)=1$ cuando el gradiente global y todos los gradientes locales con peso positivo son cero. Si el gradiente global es cero por cancelación de gradientes locales no nulos, el cociente no está definido: no se le asigna uno mediante esa convención.

La hipótesis 1 introduce $\epsilon>0$ y una cota $B_\epsilon$ fuera de

$$
S_\epsilon=\{w:\|\nabla f(w)\|^2\leq\epsilon\},
\qquad w\notin S_\epsilon\Longrightarrow B(w)\leq B_\epsilon.
$$

No exige una cota uniforme arbitrariamente cerca de todos los puntos estacionarios. $\epsilon$ es un umbral de gradiente, no de exactitud predictiva. IID con muestras finitas no implica objetivos empíricos idénticos ni $B=1$.

### 6.3. Ejemplo propio de disimilitud

Para $F_1(w)=w^2/2$, $F_2(w)=(w-2)^2/2$ y pesos iguales:

$$
\nabla F_1=w,\quad\nabla F_2=w-2,\quad\nabla f=w-1,
\qquad V(w)=\tfrac12|1|^2+\tfrac12|-1|^2=1.
$$

Para $w\neq1$,

$$
B(w)^2=1+\frac1{(w-1)^2}.
$$

| $w$ | Gradiente global | $V(w)$ | $B(w)$ |
|---:|---:|---:|---:|
| $0$ | $-1$ | $1$ | $\sqrt2$ |
| $1/2$ | $-1/2$ | $1$ | $\sqrt5$ |
| $1$ | $0$ | $1$ | Cociente indefinido; diverge al aproximarse. |

Para $\epsilon=1/4$, fuera de $|w-1|^2\leq1/4$ sirve $B_\epsilon=\sqrt5$. La varianza constante no impide que aumente el cociente de disimilitud.

### 6.4. Teorema 4 y coeficiente completo

**Original, PDF6, teorema 4:** con las hipótesis anteriores, $B(w^t)\leq B$, inexactitud común $\gamma$ y parámetros tales que

$$
\begin{aligned}
\rho={}&\frac{1-\gamma B}{\mu}
-\frac{B(1+\gamma)\sqrt2}{\bar\mu\sqrt K}
-\frac{LB(1+\gamma)}{\bar\mu\mu}\\
&-\frac{L(1+\gamma)^2B^2}{2\bar\mu^2}
-\frac{LB^2(1+\gamma)^2}{\bar\mu^2K}(2\sqrt{2K}+2)>0,
\end{aligned}
$$

se obtiene

$$
\mathbb E_{S_t}[f(w^{t+1})]
\leq f(w^t)-\rho\|\nabla f(w^t)\|^2.
$$

La expectativa se condiciona al iterado previo y contempla la selección. Garantiza descenso esperado bajo los supuestos; no descenso en cada realización, mínimo global, exactitud creciente ni menor tiempo. Tampoco cubre automáticamente el muestreo experimental. Para el TFG relaciona heterogeneidad, precisión y participación, sin resolver la asignación del trabajo.

### 6.5. Observación 5 y ejemplo de positividad

**Original, PDF6, observación 5:** se necesitan $\gamma B<1$ y $B/\sqrt K<1$ para la positividad de la expresión considerada. No bastan por sí solas para asegurar $\rho>0$ ni son condiciones necesarias para toda convergencia del algoritmo.

**Comprobación propia:** con $L=B=1$, $L_-=\gamma=0$, $K=10$:

$$
\rho=\frac{1-\sqrt{2/10}}\mu
-\frac{1+1/2+(2\sqrt{20}+2)/10}{\mu^2}.
$$

| $\mu$ | $\rho$ |
|---:|---:|
| $1$ | $-2.0416407865$ |
| $10$ | $0.02933436854$ |

Las dos restricciones se cumplen en ambos casos. Una cota negativa indica falta de certificación por este argumento, no prueba de divergencia. El incumplimiento de una condición suficiente tampoco prueba que FedProx no converja.

### 6.6. Teorema 6 y telescopado

**Original, PDF6:** si las condiciones del teorema 4 se cumplen en cada iteración, con $B\geq B_\epsilon$ adecuado, y $\Delta=f(w^0)-f^*$ es finita, tras

$$
T=O\left(\frac\Delta{\rho\epsilon}\right)
\quad\text{se obtiene}\quad
\frac1T\sum_{t=0}^{T-1}\mathbb E\|\nabla f(w^t)\|^2\leq\epsilon.
$$

**Reconstrucción explicativa:** con descenso uniforme durante las iteraciones consideradas,

$$
\rho\sum_{t=0}^{T-1}\mathbb E\|\nabla f(w^t)\|^2
\leq f(w^0)-\mathbb E f(w^T)\leq\Delta.
$$

No se omite la exigencia de hipótesis válidas en cada iteración. Una cota de disimilitud fuera de una región no autoriza a asumirla dentro de ella. La conclusión es estacionariedad media, o de un iterado escogido apropiadamente, no optimalidad global ni una garantía general sobre el último iterado.

### 6.7. Corolario 7 y observación 8

**Original, PDF6–7:** para funciones locales convexas, resolución exacta $\gamma=0$ y régimen $1\ll B\leq\sqrt K/2$,

$$
\mu\approx6LB^2,\qquad\rho\approx\frac1{24LB^2},
\qquad T=O\left(\frac{LB^2\Delta}{\epsilon}\right).
$$

Son aproximaciones del régimen del corolario, no una receta universal. En A.3, PDF15, ecuaciones (15)–(16), la cota aproximada pasa por

$$
\mathbb E_{S_t}f(w^{t+1})
\lesssim f(w^t)-\frac1{2\mu}\|\nabla f(w^t)\|^2
+\frac{3LB^2}{2\mu^2}\|\nabla f(w^t)\|^2.
$$

Con varianza entre clientes acotada se obtiene la complejidad indicada

$$
O\left(\frac{L\Delta}\epsilon+\frac{L\Delta\sigma^2}{\epsilon^2}\right).
$$

La observación 8 reconoce que el análisis no demuestra mejores tasas que SGD distribuido clásico y que las actualizaciones locales pueden comportarse peor con datos no idénticamente distribuidos. No se interpreta la cota como predicción exacta del rendimiento.

### 6.8. Corolario 9 original y precisión propia sobre aleatoriedad

**Enunciado original, PDF7:** se permite $\gamma_k^t$ variable, se define

$$
\gamma^t=\max_{k\in S_t}\gamma_k^t,
$$

y se reemplaza $\gamma$ por $\gamma^t$ en la expresión completa:

$$
\begin{aligned}
\rho_t={}&\frac{1-\gamma^tB}{\mu}
-\frac{B(1+\gamma^t)\sqrt2}{\bar\mu\sqrt K}
-\frac{LB(1+\gamma^t)}{\bar\mu\mu}\\
&-\frac{L(1+\gamma^t)^2B^2}{2\bar\mu^2}
-\frac{LB^2(1+\gamma^t)^2}{\bar\mu^2K}(2\sqrt{2K}+2).
\end{aligned}
$$

El artículo presenta, con $\rho_t>0$ y sus restantes condiciones,

$$
\mathbb E_{S_t}[f(w^{t+1})]
\leq f(w^t)-\rho_t\|\nabla f(w^t)\|^2.
$$

**Precisión adicional propia, no atribuida a los autores:** si selección y tolerancias son aleatorias, el máximo sobre seleccionados y $\rho_t$ también pueden ser aleatorios. Su uso dentro o fuera de una esperanza requiere una justificación de condicionamiento; no se sustituye el máximo por una media ni por pasos medios.

Una condición suficiente conservadora para nuestro análisis sería disponer de una cota $\bar\gamma_t$, determinista o medible respecto a la historia $\mathcal F_t$ anterior a la selección, válida para todos los clientes que puedan participar, tal que $\gamma_k^t\leq\bar\gamma_t$ y $\rho(\bar\gamma_t)>0$. Bajo los restantes supuestos y un esquema al que se aplique el argumento, se podría trabajar con

$$
\mathbb E[f(w^{t+1})\mid\mathcal F_t]
\leq f(w^t)-\rho(\bar\gamma_t)\|\nabla f(w^t)\|^2.
$$

Es una condición conservadora propia para una aplicación rigurosa, no una modificación del enunciado original ni una garantía nueva demostrada para cualquier política.

### 6.9. Corolario 10 y teorema 11

**Original y reconstrucción algebraica, PDF14–15, A.2:**

$$
V(w)=\mathbb E_k\|\nabla F_k(w)-\nabla f(w)\|^2
=\mathbb E_k\|\nabla F_k(w)\|^2-\|\nabla f(w)\|^2.
$$

Para gradiente global no nulo,

$$
V(w)=(B(w)^2-1)\|\nabla f(w)\|^2.
$$

Si $V(w)\leq\sigma^2$ y $\|\nabla f(w)\|^2>\epsilon$,

$$
B(w)^2\leq1+\frac{\sigma^2}{\epsilon}.
$$

El teorema 11 utiliza esta cota en la expresión de $\rho$, manteniendo las restantes hipótesis y exigiendo su positividad, para garantizar descenso esperado fuera del umbral correspondiente. $\sigma^2$ controla diferencias entre gradientes de clientes, no automáticamente ruido de minibatches.

La identidad anterior es la relación que debe emplearse entre varianza y disimilitud. No se interpreta la redacción de §5.3.3 como una desigualdad general que compare directamente $V$ con $B_\epsilon$.

### 6.10. Reconstrucción de la demostración principal

**Desarrollo explicativo propio a partir de A.1, PDF13–14, ecuaciones (3)–(14).** Sean $w=w^t$, $u_k$ la solución inexacta y $\hat u_k$ el mínimo proximal exacto. El residual cumple

$$
e_k=\nabla F_k(u_k)+\mu(u_k-w),
\qquad\|e_k\|\leq\gamma\|\nabla F_k(w)\|.
$$

La fuerte convexidad permite

$$
\|u_k-\hat u_k\|\leq\frac\gamma{\bar\mu}\|\nabla F_k(w)\|,
\qquad\|\hat u_k-w\|\leq\frac1{\bar\mu}\|\nabla F_k(w)\|,
$$

$$
\|u_k-w\|\leq\frac{1+\gamma}{\bar\mu}\|\nabla F_k(w)\|.
$$

Para la media poblacional $\bar u=\mathbb E_k[u_k]$, usando disimilitud,

$$
\|\bar u-w\|\leq\frac{B(1+\gamma)}{\bar\mu}\|\nabla f(w)\|.
$$

Definiendo

$$
M=\mathbb E_k[\nabla F_k(u_k)-\nabla F_k(w)-e_k],
$$

la ecuación del residual da

$$
\bar u-w=-\frac1\mu[\nabla f(w)+M],
\qquad
\|M\|\leq B\left[\frac{L(1+\gamma)}{\bar\mu}+\gamma\right]\|\nabla f(w)\|.
$$

La suavidad del objetivo convierte estas cotas en descenso para la media poblacional. El control de la media participante añade

$$
\mathbb E\|w^{t+1}-\bar u\|^2
\leq\frac{2B^2(1+\gamma)^2}{K\bar\mu^2}\|\nabla f(w)\|^2.
$$

La corrección de muestreo en el descenso queda acotada por

$$
\left[
\frac{B(1+\gamma)\sqrt2}{\bar\mu\sqrt K}
+\frac{LB^2(1+\gamma)^2}{\bar\mu^2K}(2\sqrt{2K}+2)
\right]\|\nabla f(w)\|^2.
$$

Al restarla al descenso poblacional se obtiene $\rho$. El residual introduce $\gamma$; la curvatura proximal limita desplazamientos mediante $\bar\mu$; $B$ amplifica las diferencias locales; $K$ controla el error de participación bajo el esquema analizado. El factor $1/K$ no autoriza a cambiar de muestreo sin revisar el argumento.

## 7. Parámetro mu

### 7.1. Tres efectos separados

| Efecto | Consecuencia |
|---|---|
| Mínimo proximal exacto | Cambia el compromiso entre minimizar $F_k$ y permanecer cerca del centro. |
| Trayectoria finita | Modifica los pasos posteriores al primero y su acumulación. |
| Estabilidad del solver | Aumenta la curvatura; una tasa antes estable puede dejar de serlo. |

**Derivación propia:** para una cuadrática de curvatura $\lambda_k>0$, el factor local es

$$
r_k=1-\eta(\lambda_k+\mu).
$$

La contracción exige

$$
|r_k|<1\quad\Longleftrightarrow\quad0<\eta(\lambda_k+\mu)<2.
$$

Un $\mu$ mayor puede acercar el mínimo exacto al centro y empeorar una trayectoria finita si no se ajusta $\eta$. Para $r_k<0$ hay oscilación amortiguada si $|r_k|<1$; en el borde $r_k=-1$ no hay contracción general. La inexactitud depende conjuntamente de curvatura, tasa, $\mu$ y pasos.

### 7.2. Selección original

**Original, PDF10:** búsqueda entre $\{0.001,0.01,0.1,1\}$. Para la figura 1:

| Dataset | $\mu$ elegido |
|---|---:|
| Synthetic $(1,1)$ | $1$ |
| MNIST | $1$ |
| FEMNIST | $1$ |
| Shakespeare | $0.001$ |
| Sent140 | $0.01$ |

Los autores advierten que valores grandes pueden ralentizar y valores pequeños pueden tener poco efecto. No son recomendaciones universales. La tasa se ajustó sobre FedAvg y se reutilizó por dataset; no se presume que sea óptima para cada $\mu$.

### 7.3. Heurística adaptativa

**Original, PDF10, figura 3; PDF21–22, C.3.3 y figura 11:** aumentar $\mu$ en $0.1$ cuando aumenta la pérdida y reducirlo en $0.1$ después de cinco rondas consecutivas de disminución. Inicialización: uno para Synthetic-IID y cero para los sintéticos no IID.

Se trata de evidencia de una heurística, no garantía general. La selección automática queda abierta. Se debe comprobar en código el tratamiento de límites como $\mu\geq0$ y concretar disponibilidad y coste de la señal de pérdida antes de adoptar una regla semejante.

## 8. Configuración experimental

### 8.1. Tabla 1 y tamaños locales

**Original, PDF8, tabla 1:**

| Dataset | Clientes | Muestras | Media/cliente | Desviación típica |
|---|---:|---:|---:|---:|
| MNIST | 1000 | 69035 | 69 | 106 |
| FEMNIST | 200 | 18345 | 92 | 159 |
| Shakespeare | 143 | 517106 | 3616 | 6808 |
| Sent140 | 772 | 40783 | 53 | 32 |

Las entradas se contrastaron individualmente. Los cocientes son $69.035$, $91.725$, $3616.125874\ldots$ y $52.827720\ldots$, coherentes con las medias redondeadas. Las desviaciones se contrastaron con la tabla, sin recalcularlas sin tamaños individuales. No se supone que todas esas muestras sean exclusivamente de entrenamiento.

### 8.2. Sintéticos y grados de heterogeneidad

**Original, PDF7, §5.1; PDF18, C.1:** clasificación con $x\in\mathbb R^{60}$, $W\in\mathbb R^{10\times60}$, $b\in\mathbb R^{10}$ y etiqueta obtenida como máximo de softmax. El procedimiento genera

$$
W_k,b_k\sim\mathcal N(u_k,1),\quad u_k\sim\mathcal N(0,\alpha),
\qquad x_k\sim\mathcal N(v_k,\Sigma),\quad\Sigma_{jj}=j^{-1.2}.
$$

Cada componente de $v_k$ se genera a partir de $\mathcal N(B_k,1)$, con $B_k\sim\mathcal N(0,\beta)$. $\alpha$ controla diferencias entre clasificadores y $\beta$ entre distribuciones de características.

Se consideran $(0,0)$, $(0.5,0.5)$ y $(1,1)$, además de un caso IID separado. **Synthetic $(0,0)$ no equivale al caso perfectamente IID:** todavía se generan parámetros locales. En IID se comparte el mismo $W,b\sim\mathcal N(0,1)$ y una distribución de características común, con media cero y esa covarianza.

Hay **30 clientes** en todos los sintéticos y tamaños locales según ley de potencia. No se documentan en esa descripción todos los parámetros para reconstruir los tamaños exactos.

### 8.3. Modelos y particiones reales

| Dataset | Configuración original de C.1, PDF18 |
|---|---|
| MNIST | Regresión logística multinomial, entrada 784, diez clases; dos dígitos por cliente; tamaños según ley de potencia. |
| FEMNIST | Regresión logística; diez letras minúsculas a–j seleccionadas de EMNIST, cinco clases por cliente, entrada 784 y diez salidas. |
| Shakespeare | Dos capas LSTM, 100 unidades ocultas, embedding 8D; secuencias de 80 caracteres, 80 clases; cada personaje representa un cliente. |
| Sent140 | Dos capas LSTM, 256 unidades ocultas, GloVe 300D y clasificación binaria; cada cuenta representa un cliente. |

EMNIST tiene 62 clases en origen, pero el experimento FEMNIST descrito usa diez seleccionadas. No se registra como tarea experimental de 62 clases.

**Pendiente:** para Sent140, el apéndice habla de secuencias de 25 «caracteres» y salida de «un carácter», junto con GloVe y clasificación binaria. Esa inconsistencia requiere verificar preprocesamiento y código; no se corrige silenciosamente a palabras ni se inventa una configuración alternativa.

Se divide aleatoriamente cada cliente en 80 % entrenamiento y 20 % prueba. La definición de esos conjuntos debe conservarse en cualquier reproducción.

### 8.4. Hiperparámetros, controles y entorno

**Original, PDF8, §5.1; PDF18, C.2:**

| Parámetro | Configuración |
|---|---|
| Solver | SGD para ambos métodos. |
| Seleccionados | Diez por ronda en todos los datasets. |
| Minibatch | Diez. |
| Tasa, Synthetic | $0.01$. |
| Tasa, MNIST | $0.03$. |
| Tasa, FEMNIST | $0.003$. |
| Tasa, Shakespeare | $0.8$. |
| Tasa, Sent140 | $0.3$. |
| Decaimiento | No se utiliza. |
| Épocas | $E=20$ en la figura 1; caso adicional como máximo $E=1$. |
| Biblioteca original | TensorFlow 1.10.1. |
| Máquina original | Dos Intel Xeon E5-2650 v4 y ocho Nvidia 1080 Ti. |

La tasa se ajusta sobre FedAvg con $E=1$ y sin heterogeneidad de sistemas, y se reutiliza por dataset. Se comparten clientes seleccionados, stragglers y órdenes de minibatches dentro de cada comparación. No se localizaron semillas numéricas ni un número documentado de repeticiones independientes. No se infieren incertidumbres cuantitativas sin esa información.

El entorno original no permite inferir el coste del PC del TFG. No se ha inspeccionado ni ejecutado el código identificado.

### 8.5. Stragglers y precisión sobre E=1

**Original, PDF8, §5.2:** se marca 0 %, 50 % o 90 % de seleccionados y se asignan épocas según la distribución descrita como uniforme en $[1,E]$. FedAvg descarta los marcados; FedProx admite sus parciales. La figura 1 usa $E=20$ y Synthetic $(1,1)$ junto con los cuatro reales.

Con diez seleccionados y 90 % marcado, la política cambia también las contribuciones aceptadas. No se atribuye toda mejora al término proximal. FedAvg puede matemáticamente agregar modelos producidos con trabajo desigual; el descarte es la política del baseline experimental utilizado, no una imposibilidad intrínseca del promedio.

**Precisión aprobada:** la distribución de épocas $U[1,E]$ descrita en la publicación no explica por sí sola la generación de trabajo parcial cuando $E=1$. La definición operativa permanece pendiente de verificar mediante la implementación original. Una lectura literal de $[1,1]$ no produce menos de una época. También queda pendiente si el muestreo es discreto o continuo y cómo se traduce a minibatches. No se inventan fracciones o pasos no descritos.

### 8.6. Métricas y criterios de comparación

Se presentan pérdida global de entrenamiento, exactitud de prueba y varianza entre gradientes locales, principalmente frente a rondas. Los autores indican que las métricas se basan en el objetivo global; el detalle operativo de los promedios se deberá comprobar al reproducir.

**Original, PDF20, C.3.2:** para extraer las mejoras de exactitud se toman puntos asociados a convergencia, divergencia o suficientes rondas —por ejemplo, 1000—, lo que suceda antes. Los criterios descritos son

$$
|f_t-f_{t-1}|<0.0001\quad\text{y}\quad f_t-f_{t-10}>1,
$$

respectivamente. No se convierten en garantías de estacionariedad ni se asumen como una implementación universal de parada temprana para todos los experimentos.

### 8.7. Tiempo físico, virtual y rondas

**Original, PDF8, §§5.1–5.2:** se supone un reloj global y una marca de agregación por ronda. El trabajo se determina a partir de esa ventana y restricciones de sistemas; los resultados se presentan por rondas, no por FLOPs o tiempo de pared.

| Concepto | Alcance de la evidencia |
|---|---|
| Reloj global | Supuesto para cierre de ronda y disponibilidad de trabajo. |
| Tiempo físico | Sin cronometraje suficiente para afirmar aceleración física. |
| Tiempo virtual | Sin calibración documentada suficiente de cómputo y comunicaciones. |
| Rondas | Eje de comparación principal publicado. |

No se convierten rondas en segundos ni se deduce eficiencia temporal de una mejora de exactitud. La realización de la simulación sobre una máquina no equivale a medir la duración de una federación heterogénea real.

## 9. Análisis de figuras, tablas y apéndices

### 9.1. Tabla 1 — Estadísticas de datos

**Pregunta:** describir tamaños y desbalance de los datasets reales. **Configuración:** los cuatro datasets de §8.1. **Controles:** mismas columnas descriptivas. **Variable comparada:** dataset; no es una intervención causal. **Resultado:** medias y dispersiones muestran tamaños locales desiguales. **Lectura:** son escenarios federados con tamaños heterogéneos. **Límites:** las estadísticas agregadas no reconstruyen particiones ni permiten recalcular desviaciones. **TFG:** igualar épocas no iguala pasos o ejemplos. Localizador: PDF8, tabla 1.

### 9.2. Figura 1 — Trabajo parcial

**Pregunta:** cómo cambia la pérdida al descartar o admitir parciales y al añadir proximidad. **Configuración:** cinco datasets, $E=20$, diez seleccionados y filas de 0/50/90 % de stragglers; Synthetic $(1,1)$. **Controles:** dataset, tasa y realizaciones aleatorias compartidas dentro de la comparación. **Variables:** proporción marcada, aceptación y $\mu$.

**Resultado observado:** admitir parciales y, en varios casos, añadir proximidad mejora estabilidad y pérdida por rondas en los escenarios mostrados. Con 0 % marcado, la variante $\mu=0$ coincide con FedAvg bajo la configuración común. **Interpretación original:** admitir trabajo variable y controlar actualizaciones puede mejorar el comportamiento en entornos heterogéneos. **Límites:** algunas curvas cambian el número de modelos aceptados; no hay garantía universal ni comparación física de tiempo. **TFG:** se necesita aislar ambos mecanismos. Localizadores: PDF9, figura 1; PDF8, §5.2.

### 9.3. Figura 2 — Heterogeneidad estadística

**Pregunta:** efecto de heterogeneidad estadística y del término proximal. **Configuración:** Synthetic-IID, $(0,0)$, $(0.5,0.5)$ y $(1,1)$, $E=20$, sin stragglers. **Controles:** presupuesto en épocas y configuración de cada comparación. **Variables:** distribución y presencia de proximidad.

**Resultado observado:** $\mu=0$ muestra trayectorias más problemáticas en casos heterogéneos; la proximidad puede estabilizarlas y también ralentizar el avance en IID. **Interpretación original:** la medida de disimilitud acompaña el comportamiento de pérdida. **Límites:** el panel inferior presenta varianza de gradientes, no directamente el cociente $B(w)$; iguales épocas no implican iguales pasos. **TFG:** separar datos y trabajo. El término proximal no cambia $F_k$ en un punto fijo: cambia los puntos visitados, y por ello las medidas a lo largo de la trayectoria. Localizador: PDF10, figura 2 y §5.3.3.

### 9.4. Figura 3 — Adaptación de mu

**Pregunta:** si una regla de adaptación evita elegir un único $\mu$ fijo. **Configuración:** Synthetic-IID y $(1,1)$, con las reglas de §7.3. **Controles:** tarea y configuración local. **Variables:** $\mu=0$, positivo fijo y adaptativo.

**Resultado observado:** trayectorias competitivas de la heurística en esos ejemplos. **Interpretación original:** adaptar $\mu$ es una vía práctica prometedora. **Límites:** no demuestra optimalidad ni robustez general; faltan detalles operativos para una adopción completa y debe concretarse el coste de obtener la pérdida. **TFG:** el ajuste de hiperparámetros forma parte del coste comparativo. Localizador: PDF10, figura 3.

### 9.5. Evidencia adicional de los apéndices

| Elemento | Evidencia y lectura |
|---|---|
| Figura 4, PDF16, B | Comparación con FedDane en sintéticos, incluyendo participación y $\mu$. Aumentar participación no soluciona todos los comportamientos mostrados. Proximidad y correcciones adicionales pertenecen a métodos distintos; no se generaliza uno al otro. |
| Figura 5, PDF19, C.3.1 | Synthetic-IID con 0/50/90 % de stragglers. FedAvg es relativamente robusto al descarte; admitir parciales no produce siempre una mejora importante. |
| Figura 6, PDF19, C.3.2 | Añade exactitud de prueba y varianza de gradientes a los cuatro sintéticos de la figura 2. Pérdida y generalización deben observarse separadamente. |
| Figura 7, PDF20, C.3.2 | Exactitud de los experimentos de la figura 1. Sustenta el resultado reportado del 22 % bajo los criterios publicados. |
| Figura 8, PDF20, C.3.2 | Varianza de gradientes en cinco datasets sin descartes. Asociación con las trayectorias, no prueba causal general ni medición directa de $B$. |
| Figuras 9–10, PDF21, C.3.2 | Pérdida y exactitud con como máximo una época. Admitir parciales puede ayudar; la realización operativa de parciales para $E=1$ permanece pendiente. |
| Figura 11, PDF22, C.3.3 | Heurística adaptativa en los cuatro sintéticos. Extensión empírica, no garantía general. |
| Figura 12, PDF22, C.3.4 | Dos esquemas de muestreo con $E=20$. El esquema teórico muestra ventajas en las comparaciones presentadas y $\mu>0$ puede estabilizar ambos; no extiende la garantía al muestreo experimental. |

Se leyeron también los antecedentes de B, PDF16–17. La aportación no consiste en inventar el regularizador proximal: se distingue de usos previos en otros marcos. No se incorporan esos métodos como baselines aprobados ni se implementan.

### 9.6. Resultado cuantitativo del 22 % y alcance

**Resultado reportado por los autores:** mejora absoluta media de exactitud del **22 %** en el escenario de **90 % de stragglers**, asociada a la figura 7. Es una diferencia absoluta de exactitud, interpretable en puntos porcentuales al expresarla en porcentaje; no es un incremento relativo universal.

Pertenece a los datasets, configuración y criterios de C.3.2, PDF20, descritos en §8.6. Los puntos elegidos no necesariamente corresponden a presupuestos idénticos de **rondas, pasos, ejemplos procesados o tiempo**. El promedio no se ha recalculado a partir de resultados brutos. No constituye una reducción del tiempo de entrenamiento.

No se inventan cifras exactas leyendo curvas. Las observaciones visuales de esta ficha son cualitativas; la cifra 22 % se identifica expresamente como reportada por los autores.

## 10. Cuatro ejercicios matemáticos completos

**Todos los desarrollos de este apartado son propios y didácticos. No son resultados originales de Li et al. ni experimentos reales.** Se usa $\lambda_k$ para curvatura y se reserva $h_k$ para el objetivo proximal.

### 10.1. Ejercicio 1 — Mínimo proximal cuadrático

Sea

$$
F_k(w)=\frac{\lambda_k}{2}(w-a_k)^2,\qquad\lambda_k>0,
\qquad h_k(w;c)=F_k(w)+\frac\mu2(w-c)^2.
$$

El gradiente local es $F_k'(w)=\lambda_k(w-a_k)$ y el proximal

$$
\partial_w h_k(w;c)=\lambda_k(w-a_k)+\mu(w-c).
$$

La curvatura proximal es $\lambda_k+\mu>0$ para $\mu\geq0$. Resolviendo la condición de primer orden,

$$
(\lambda_k+\mu)m_k=\lambda_ka_k+\mu c,
\qquad
m_k=\frac{\lambda_ka_k+\mu c}{\lambda_k+\mu}.
$$

La diferencia al centro y sus límites son

$$
m_k-c=\frac{\lambda_k}{\lambda_k+\mu}(a_k-c),
\qquad |m_k-c|=\frac{\lambda_k}{\lambda_k+\mu}|a_k-c|,
$$

$$
\lim_{\mu\to0^+}m_k=a_k,\qquad\lim_{\mu\to\infty}m_k=c.
$$

Para $\lambda_k=2$, $a_k=3$ y $c=1$:

| $\mu$ | $m_k$ | Distancia $\lvert m_k-c\rvert$ |
|---:|---:|---:|
| $0$ | $3$ | $2$ |
| $1$ | $7/3$ | $4/3$ |
| $2$ | $2$ | $1$ |
| $6$ | $3/2$ | $1/2$ |

La distancia del mínimo exacto decrece en este caso. No demuestra una mejora monótona del error global tras pasos finitos.

### 10.2. Ejercicio 2 — Actualizaciones finitas

Se recuperan las cuadráticas del día 17:

$$
F_1(w)=\tfrac12w^2,\qquad F_2(w)=\tfrac12(w-2)^2,
\quad p_1=p_2=\tfrac12,\quad c=1,\quad\eta=\tfrac12.
$$

Ambas curvaturas son $\lambda_1=\lambda_2=1$. La recurrencia es

$$
w_{j+1}=w_j-\tfrac12[(w_j-a_k)+\mu(w_j-1)].
$$

Los valores $\mu\in\{0,1/2,1,2\}$ comparten una tasa estable porque $0<(1+\mu)/2<2$. El primer paso es $w_1=(1+a_k)/2$, independiente de $\mu$.

Las trayectorias completas de tres pasos son:

| $\mu$ | Cliente 1: $w_1,w_2,w_3$ | Cliente 2: $w_1,w_2,w_3$ |
|---:|---|---|
| $0$ | $1/2,\ 1/4,\ 1/8$ | $3/2,\ 7/4,\ 15/8$ |
| $1/2$ | $1/2,\ 3/8,\ 11/32$ | $3/2,\ 13/8,\ 53/32$ |
| $1$ | $1/2,\ 1/2,\ 1/2$ | $3/2,\ 3/2,\ 3/2$ |
| $2$ | $1/2,\ 3/4,\ 5/8$ | $3/2,\ 5/4,\ 11/8$ |

Por ejemplo, con $\mu=1/2$, el segundo paso del cliente 1 es

$$
\tfrac12-\tfrac12[\tfrac12+\tfrac12(\tfrac12-1)]=\tfrac38,
$$

y el tercero del cliente 2 es

$$
\tfrac{13}{8}-\tfrac12[(\tfrac{13}{8}-2)+\tfrac12(\tfrac{13}{8}-1)]
=\tfrac{53}{32}.
$$

Con **dos pasos en cada cliente**, por simetría,

$$
w^+=\tfrac12w_{1,2}+\tfrac12w_{2,2}=1
$$

para los cuatro valores. Con **un paso en el primero y tres en el segundo**:

| $\mu$ | Agregación global de la ronda |
|---:|---|
| $0$ | $\tfrac12(\tfrac12+\tfrac{15}{8})=\tfrac{19}{16}$ |
| $1/2$ | $\tfrac12(\tfrac12+\tfrac{53}{32})=\tfrac{69}{64}$ |
| $1$ | $\tfrac12(\tfrac12+\tfrac32)=1$ |
| $2$ | $\tfrac12(\tfrac12+\tfrac{11}{8})=\tfrac{15}{16}$ |

Aquí $\mu=1$ elimina el desplazamiento de esa ronda, pero $\mu=2$ lo introduce hacia el otro lado. El resultado $19/16$ es una ronda desde uno, no el punto fijo $14/11$.

### 10.3. Ejercicio 3 — Inexactitud local

Sea $F(w)=(w-2)^2/2$, $c=1$ y $\mu=1$. El gradiente proximal es $\partial_w h(w;1)=2w-3$, el mínimo $m=3/2$ y el residual inicial uno.

Con $\eta=1/4$, $w_{j+1}=w_j-(2w_j-3)/4$:

| Pasos | $w_j$ | Residual | Cociente residual | Tolerancia mínima admisible |
|---:|---:|---:|---:|---:|
| $0$ | $1$ | $1$ | $1$ | $1$ |
| $1$ | $5/4$ | $1/2$ | $1/2$ | $1/2$ |
| $2$ | $11/8$ | $1/4$ | $1/4$ | $1/4$ |
| $3$ | $23/16$ | $1/8$ | $1/8$ | $1/8$ |

Para una cuadrática general, la recurrencia respecto al mínimo es

$$
w_{j+1}-m=[1-\eta(\lambda+\mu)](w_j-m).
$$

Como $\partial_w h(w;c)=(\lambda+\mu)(w-m)$, cuando el residual inicial no es cero,

$$
R_\tau=\frac{|\partial_w h(w_\tau;c)|}{|\partial_w h(c;c)|}
=|1-\eta(\lambda+\mu)|^\tau.
$$

Solo si $R_\tau\in[0,1]$ es la tolerancia mínima admisible. Bajo contracción disminuye geométricamente; no es proporcional a pasos.

**Caso inestable:** con $\eta=5/4$, el factor es $-3/2$ y

| Pasos | $w_j$ | Cociente residual | ¿Existe $\gamma\in[0,1]$ admisible? |
|---:|---:|---:|---|
| $1$ | $9/4$ | $3/2$ | No. |
| $2$ | $3/8$ | $9/4$ | No. |
| $3$ | $51/16$ | $27/8$ | No. |

Más pasos empeoran la calidad. El cociente se calcula, pero no se llama $\gamma$ admisible. La distancia al mínimo es el residual dividido por $\lambda+\mu$ en este ejemplo; esa identidad no convierte pasos, residual y distancia en una misma magnitud general.

### 10.4. Ejercicio 4 — Transformación afín y punto fijo

Sea $F_k(w)=\lambda_k(w-a_k)^2/2$. El centro permanece en el modelo global $w$ recibido durante toda la ronda. Definimos

$$
r_k=1-\eta(\lambda_k+\mu),
\qquad m_k(w)=\frac{\lambda_ka_k+\mu w}{\lambda_k+\mu}.
$$

Tras $\tau_k$ pasos, por iteración de la recurrencia,

$$
u_k(w)=m_k(w)+r_k^{\tau_k}[w-m_k(w)].
$$

Como $w-m_k(w)=\lambda_k(w-a_k)/(\lambda_k+\mu)$,

$$
u_k(w)=w-c_k(w-a_k),
\qquad
c_k=\frac{\lambda_k}{\lambda_k+\mu}
\left[1-(1-\eta(\lambda_k+\mu))^{\tau_k}\right].
$$

La agregación con pesos fijos da

$$
w^+=Aw+b,\qquad
C=\sum_kp_kc_k,\quad A=1-C,\quad b=\sum_kp_kc_ka_k.
$$

Si $C\neq0$, existe el punto fijo único

$$
\bar w=\frac{\sum_kp_kc_ka_k}{\sum_kp_kc_k}.
$$

La recurrencia global satisface $w^{t+1}-\bar w=A(w^t-\bar w)$ y es contractiva si

$$
|A|<1\quad\Longleftrightarrow\quad0<C<2.
$$

Si $C=0,b=0$, todos los puntos son fijos; si $C=0,b\neq0$, no hay punto fijo. Con curvaturas positivas, pasos positivos, $\mu\geq0$ y contracción local $|r_k|<1$, se obtiene $0<c_k<2$ y, por los pesos, $0<C<2$. Son condiciones suficientes de estabilidad en este ejemplo.

El óptimo global original y la diferencia son

$$
w^*=\frac{\sum_kp_k\lambda_ka_k}{\sum_kp_k\lambda_k},
\qquad
\bar w-w^*=\frac{\sum_kp_kc_k(a_k-w^*)}{\sum_kp_kc_k}.
$$

No hay identidad general entre ponderaciones $p_kc_k$ y $p_k\lambda_k$.

#### 10.4.1. Comparación exacta con FedAvg

Para las cuadráticas del ejercicio 2 y $(\tau_1,\tau_2)=(1,3)$, $c_1=1/2$ para todos los valores considerados:

| $\mu$ | $c_2$ | $A$ | $b$ | Punto fijo $\bar w$ | Distancia a $w^*=1$ |
|---:|---:|---:|---:|---:|---:|
| $0$ | $7/8$ | $5/16$ | $7/8$ | $14/11$ | $3/11$ |
| $1/2$ | $21/32$ | $27/64$ | $21/32$ | $42/37$ | $5/37$ |
| $1$ | $1/2$ | $1/2$ | $1/2$ | $1$ | $0$ |
| $2$ | $3/8$ | $9/16$ | $3/8$ | $6/7$ | $1/7$ |

Con $\mu=0$ se recupera FedAvg: $A=5/16$, $b=7/8$ y $\bar w=(7/8)/(11/16)=14/11$. Para $\mu=1/2$, $C=37/64$ y $\bar w=(21/32)/(37/64)=42/37$. Con $\mu=2$, $C=7/16$ y $\bar w=(3/8)/(7/16)=6/7$.

**Conclusión propia:** $\mu>0$ no elimina necesariamente el desplazamiento ni lo mejora monótonamente. No se declara contradicción con el teorema 4 sin comprobar todos sus supuestos, incluida $\rho>0$ y las condiciones de disimilitud y participación.

#### 10.4.2. Resolución local exacta

Con minimización exacta,

$$
u_k(w)=\frac{\lambda_ka_k+\mu w}{\lambda_k+\mu},
\qquad c_k=\frac{\lambda_k}{\lambda_k+\mu}.
$$

Si las curvaturas son iguales, el punto fijo es $\sum_kp_ka_k$; en el caso simétrico, uno. La diferencia de cantidades de pasos desaparece al alcanzar ambos mínimos exactos, pero eso no asegura el óptimo original con curvaturas distintas.

Con $\lambda_1=1,a_1=0$, $\lambda_2=2,a_2=2$ y pesos iguales:

$$
w^*=\frac43,\qquad
\bar w_\mu=\frac{2\,[2/(2+\mu)]}{1/(1+\mu)+2/(2+\mu)}
=\frac{4(1+\mu)}{4+3\mu}.
$$

| $\mu$ | Punto fijo | Distancia a $4/3$ |
|---:|---:|---:|
| $0$ | $1$ | $1/3$ |
| $1$ | $8/7$ | $4/21$ |
| $2$ | $6/5$ | $2/15$ |
| $10$ | $22/17$ | $2/51$ |

La sucesión de puntos fijos tiende a $4/3$ cuando $\mu\to\infty$, mientras el avance por ronda se reduce. No se confunde ese límite con resolver rápidamente el problema: el mapa tiende a la identidad. El límite de resolución exacta tampoco autoriza a mantener una tasa arbitraria fija en un solver iterativo al crecer $\mu$.

## 11. Influencia efectiva con trabajo local desigual

### 11.1. Gradiente congelado y suma geométrica

**Derivación propia:** participación y pesos fijados, tasa constante, centro $c$ fijo y gradiente determinista. Se aproxima $\nabla F_k(w_j)\approx g_k=\nabla F_k(c)$ durante una ronda. No se presenta como garantía general de SGD.

Con $\delta_j=w_j-c$, la recurrencia aproximada es

$$
\delta_{j+1}=(1-\eta\mu)\delta_j-\eta g_k,\qquad\delta_0=0.
$$

Se obtiene

$$
\delta_{\tau_k}\approx-\eta s_{\tau_k}g_k,
\qquad s_\tau=\sum_{r=0}^{\tau-1}(1-\eta\mu)^r.
$$

Para $\mu>0$,

$$
s_\tau=\frac{1-(1-\eta\mu)^\tau}{\eta\mu},
\qquad\lim_{\mu\to0}s_\tau=\tau.
$$

La aproximación de FedAvg del día 17 se recupera como

$$
\Delta_{\mathrm{global}}\approx-\eta\sum_kp_k\tau_kg_k,
\qquad q_k=\frac{p_k\tau_k}{\sum_ip_i\tau_i}.
$$

Con FedProx,

$$
\Delta_{\mathrm{global}}\approx-\eta\sum_kp_ks_{\tau_k}g_k,
\qquad q_k^{\mathrm{prox}}=\frac{p_ks_{\tau_k}}{\sum_ip_is_{\tau_i}}
$$

cuando los coeficientes son positivos y el denominador no es cero. Se distingue peso explícito $p_k$ de coeficiente efectivo aproximado $q_k^{\mathrm{prox}}$.

### 11.2. Saturación y límites

Para $0<\eta\mu\leq1$, $s_\tau$ aumenta hacia $1/(\eta\mu)$. Si $1<\eta\mu<2$, la aproximación al límite puede oscilar y no es monótona. Con $|1-\eta\mu|\geq1$ no hay una contracción general de esta recurrencia simplificada. Su estabilidad no sustituye la del problema real, que incorpora la curvatura de $F_k$.

Con pesos iguales, $\eta=1/2$ y pasos uno y tres:

| $\mu$ | $s_1$ | $s_3$ | $q_1^{\mathrm{prox}}$ | $q_2^{\mathrm{prox}}$ |
|---:|---:|---:|---:|---:|
| $0$ | $1$ | $3$ | $1/4$ | $3/4$ |
| $1/2$ | $1$ | $37/16$ | $16/53$ | $37/53$ |
| $1$ | $1$ | $7/4$ | $4/11$ | $7/11$ |
| $2$ | $1$ | $1$ | $1/2$ | $1/2$ |

La tabla verifica la fórmula, no la precisión de congelar gradientes en cualquier trayectoria. Con $\mu=2$, la cuadrática exacta de §10.4 tiene punto fijo $6/7$, aunque esta aproximación produzca coeficientes iguales. No se usa la tabla para garantizar corrección del objetivo.

### 11.3. Cota del error de aproximación

**Derivación propia determinista:** escribimos $r=1-\eta\mu$, $\varepsilon_j=\nabla F_k(c+\delta_j)-\nabla F_k(c)$ y $\widetilde\delta_j$ para la trayectoria de gradiente congelado. La trayectoria exacta satisface

$$
\delta_{j+1}=r\delta_j-\eta g_k-\eta\varepsilon_j,
\qquad
\delta_\tau-\widetilde\delta_\tau=-\eta\sum_{j=0}^{\tau-1}r^{\tau-1-j}\varepsilon_j.
$$

Con suavidad $L$, $\|\varepsilon_j\|\leq L\|\delta_j\|$, de donde

$$
\|\delta_\tau-\widetilde\delta_\tau\|
\leq\eta L\sum_{j=0}^{\tau-1}|1-\eta\mu|^{\tau-1-j}\|\delta_j\|.
$$

La aproximación requiere desplazamientos y factores que mantengan controlable el error. El ruido estocástico necesita tratamiento adicional; no se añade una garantía de SGD a esta cota determinista.

### 11.4. Deriva y consistencia del objetivo

**Interpretación preliminar propia:** la proximidad puede amortiguar diferencias de progreso, pero no divide explícitamente cada contribución por el trabajo realizado. Pasos finitos desiguales pueden mantener influencias diferentes. Incluso una saturación aproximada no garantiza insesgadez ni consistencia exacta del objetivo.

Deriva local describe trayectorias que se separan de una referencia; inconsistencia del objetivo exige analizar el objetivo o ponderación efectiva inducidos por la agregación. No son sinónimos. No se atribuye a FedProx la normalización característica de métodos posteriores. La comparación detallada con FedNova queda para su estudio individual.

## 12. Escenarios de heterogeneidad y ablaciones

**Recomendaciones y expectativas candidatas:** no son resultados experimentales del TFG ni protocolo aprobado. Se conservan los escenarios propuestos el día 17.

### 12.1. A — IID y pasos iguales

Con objetivos idénticos y ejecución determinista común, las trayectorias coinciden. Con muestras IID finitas pueden persistir diferencias empíricas y ruido. No hay desequilibrio debido a pasos desiguales. FedProx modifica el mapa común y puede añadir una penalización innecesaria en el caso ideal; la evidencia IID muestra que puede ralentizar el avance. Se separan coste proximal, rondas y tiempo. Deben controlarse tamaños, partición, minibatches, tasa, pasos y participación.

### 12.2. B — IID y pasos desiguales

Los extremos locales pueden diferir por longitud de trayectoria. Con objetivos exactamente idénticos, distintas influencias no implican automáticamente ponderar objetivos estadísticos diferentes. Con muestras finitas pueden interactuar diferencias empíricas y trabajo desigual. FedProx amortigua progreso bajo condiciones, sin igualarlo necesariamente. Admitir parciales no demuestra ahorro temporal sin un modelo de cierre y costes. Registrar pasos, ejemplos, aceptados y ponderación es esencial.

### 12.3. C — Non-IID y pasos iguales

Igualar pasos elimina ese factor de desigualdad, no las diferencias de objetivos, curvaturas o trayectorias. Puede haber deriva y desplazamiento del punto fijo sin reponderación por cantidades diferentes de pasos. FedProx puede estabilizar bajo condiciones; no garantiza eliminar todos los desplazamientos, como muestra la minimización exacta con curvaturas diferentes. Deben controlarse intensidad estadística, tamaños, tasa, $\mu$, precisión, costes y presupuesto por rondas.

### 12.4. D — Non-IID y pasos desiguales

Es el caso más próximo al problema del TFG: objetivos distintos y progreso desigual interactúan. FedProx permite soluciones de calidad variable y puede reducir inestabilidad; el ejemplo exacto muestra que no corrige necesariamente influencias ni punto fijo. Deben controlarse correlación entre datos y capacidades, aceptación, normalización, trabajo, tasa y $\mu$. Una mejora por rondas no demuestra eficiencia física o virtual.

### 12.5. Ablación de aceptación y proximalidad

| Política de aceptación | $\mu=0$ | $\mu>0$ |
|---|---|---|
| Descartar a quien incumple el presupuesto | Variante sin proximidad y con descarte. | Variante proximal con el mismo descarte. |
| Admitir trabajo parcial | Variante con trabajo variable sin proximidad. | FedProx con trabajo variable. |

Para aislar proximalidad se deben igualar participantes aceptados, pasos, pesos, datos, inicialización, tasa y órdenes de minibatches. La equivalencia de objetivos con $\mu=0$ no compensa cambios en esos factores.

Para aislar aceptación se mantiene el objetivo local y se cambia esa política, registrando la renormalización y el conjunto agregado. Cambiar aceptación también cambia trabajo y representación: debe informarse, no ocultarse.

Rondas, cómputo total, ejemplos y tiempo son presupuestos diferentes; no se presume posible igualarlos simultáneamente. La participación completa inicial y el diseño factorial siguen como recomendaciones candidatas. No se aprueba un protocolo ni una política óptima.

## 13. Valoración como baseline candidato

| Criterio | Valoración y fundamento |
|---|---|
| Heterogeneidad computacional | Relevancia alta: soluciones de calidad variable; en la publicación se simula mediante trabajo desigual. |
| Trabajo local desigual | Tratamiento explícito por inexactitud y aceptación; sin asignación óptima ni igualación garantizada de influencia. |
| Heterogeneidad estadística | Proximidad pertinente y evidencia favorable en configuraciones concretas. |
| Solidez teórica | Garantías condicionadas con restricciones importantes de precisión, disimilitud y selección. |
| Evidencia experimental | Varios datasets y ablaciones útiles; faltan elementos para incertidumbre y reproducción completa sin código y resultados brutos. |
| Complejidad algorítmica | Cambio local conceptualmente pequeño: conservar el centro y añadir un término al gradiente. |
| Coste adicional | Estimación propia: $O(d)$ por paso y $O(d)$ para el centro bajo parámetros densos de dimensión $d$. |
| Hiperparámetros | Añade $\mu$, que interactúa con tasa y pasos; contabilizar búsqueda. |
| Implementación | Preliminarmente sencilla sobre SGD; pendiente implementar y verificar casos límite. |
| Reproducibilidad | Fuente y código identificados; ambigüedades documentales y ejecución pendientes. |
| Comparabilidad con FedAvg | Buena si se igualan selección, aceptación, solver, agregación y trabajo. |
| Utilidad frente a FedNova | Permite distinguir proximidad local de normalización y consistencia del objetivo. |

La estimación $O(d)$ supone operaciones densas y no incluye gradiente base, comunicación, evaluación ni sincronización. No es un cronometraje ni un benchmark. El coste real del solver y del ajuste queda pendiente.

**Recomendación candidata:** mantener FedProx como baseline candidato prioritario por su relación con trabajo parcial y por ofrecer un mecanismo distinto de FedAvg. Su selección definitiva necesita protocolo, implementación, factibilidad y revisión humana; no se realiza aquí.

## 14. Limitaciones y preguntas abiertas

### 14.1. Límites reconocidos por los autores

- Muestreo experimental fuera del análisis, PDF8 y PDF18.
- Tasas que no demuestran superioridad general frente a SGD distribuido, PDF7, observación 8.
- Selección de $\mu$: grande puede ralentizar y pequeño puede aportar poco; adaptación automática abierta, PDF10.
- Garantías suficientes y condicionadas, no universales; $\bar\mu>0$ no es condición necesaria de toda convergencia, PDF6.

### 14.2. Interpretaciones y limitaciones propias

- Inexactitud teórica no equivale a pasos ni a política de recursos.
- Aceptar parciales y añadir proximidad deben aislarse; el baseline con descarte cambia contribuciones aceptadas.
- Iguales épocas no equivalen a igual cómputo con tamaños diferentes.
- Proximidad no elimina necesariamente el desplazamiento del punto fijo ni mejora su error monótonamente.
- Varianza, disimilitud, deriva e inconsistencia son conceptos distintos.
- Los resultados por rondas no demuestran ahorro temporal y el 22 % no es una medida de tiempo.
- No se ha reproducido la publicación ni probado su factibilidad en el hardware del TFG.
- Las expectativas con tolerancias aleatorias requieren la precisión propia de §6.8 antes de usar una cota operacional.

### 14.3. Qué se puede concluir

| Objetivo | Alcance |
|---|---|
| Estabilizar trayectorias | Mecanismo proximal, garantías bajo supuestos y evidencia favorable concreta. |
| Incorporar parciales | Capacidad explícita del marco. |
| Normalizar trabajo | No es una operación explícita general de FedProx. |
| Corregir inconsistencia | Sin garantía universal; ejemplos propios de punto fijo desplazado. |
| Reducir tiempo | Requiere medición o simulación temporal adicional. |

### 14.4. Preguntas de investigación para después

1. ¿Cuánto beneficio procede de aceptar parciales y cuánto del término proximal?
2. ¿Cómo depende el punto fijo de $\mu$, $\eta$, curvaturas y pasos?
3. ¿Cómo relacionar pasos con residual sin calcular gradientes completos costosos?
4. ¿Qué ocurre si capacidad, tamaño y distribución estadística están correlacionados?
5. ¿Cuándo compensa la estabilidad las rondas adicionales y el coste de ajustar $\mu$?
6. ¿Qué conclusiones cambian al igualar pasos, ejemplos, cómputo o tiempo?
7. ¿Qué efectos son de selección y cuáles del solver o la agregación?
8. ¿Cómo separa FedNova normalización de trabajo y estabilización proximal?
9. ¿Cuándo una corrección de consistencia mejora también eficiencia temporal?
10. ¿Cómo comparar mecanismos con ajuste de hiperparámetros y costes trazables?

Son preguntas abiertas, no oportunidades de innovación demostradas.

### 14.5. Inventario de pendientes verificables

- Reemplazo, inclusión y normalización después del descarte en la implementación original.
- Definición operativa de parciales con $E=1$ y traducción de épocas a minibatches.
- Valores efectivos de $\gamma_k^t$ y justificación de coeficientes aleatorios.
- Parámetros de ley de potencia, semillas y repeticiones.
- Preprocesamiento y secuencias de Sent140.
- Límites de la adaptación de $\mu$ y coste de su señal.
- Reconstrucción del promedio 22 % con resultados brutos y puntos comparados.
- Correspondencia entre código, versión y configuraciones publicadas.
- Costes CPU, modelo temporal, calibración e incertidumbre.
- Baselines, protocolo, contribución y validación del tutor.
- Autoevaluación individual del estudiante.

## 15. Autoevaluación y soluciones razonadas

### 15.1. Diez preguntas por dificultad creciente

1. ¿Qué dos mecanismos distintos combina FedProx?
2. ¿Por qué capacidad, trabajo realizado y heterogeneidad estadística no son equivalentes?
3. Deriva gradiente y Hessiano del objetivo proximal. ¿Cuándo es fuertemente convexo?
4. ¿Por qué el primer paso de SGD coincide con $\mu=0$? ¿Sucede durante toda una época?
5. ¿Qué significa $\gamma$-inexactitud y qué precauciones requieren residual inicial cero, cociente mayor que uno y $\gamma=0$?
6. Calcula $B(0)$ y $B(1/2)$ para las cuadráticas del informe. ¿Qué sucede en $w=1$ y en un punto estacionario común?
7. ¿Qué garantiza $\rho>0$? ¿Bastan $\gamma B<1$ y $B/\sqrt K<1$? ¿Qué significa una cota negativa?
8. ¿Por qué no se traslada directamente la teoría a selección uniforme con promedio por muestras? ¿Qué precaución adicional requiere el corolario 9 aleatorio?
9. Deriva estabilidad y cociente residual para curvatura $\lambda$ y explica cómo aumentar $\mu$ puede empeorar una resolución finita.
10. Deriva el punto fijo con trabajo desigual y explica por qué $\mu>0$ no garantiza el óptimo ni mejora monótona.

### 15.2. Soluciones separadas

**Solución 1.** Aceptación de soluciones parciales y penalización proximal respecto al modelo recibido. La primera cambia qué trabajo se incorpora; la segunda cambia el objetivo local. Para atribuir efectos deben compararse por separado.

**Solución 2.** Capacidad describe recursos; trabajo, cómputo completado; heterogeneidad estadística, datos y objetivos. Una capacidad distinta puede compensarse con más tiempo y producir el mismo trabajo. Datos distintos pueden coexistir con hardware idéntico. Ninguna identidad automática relaciona las tres dimensiones.

**Solución 3.** El gradiente es $\nabla F_k(w)+\mu(w-w^t)$ y el Hessiano $\nabla^2F_k(w)+\mu I$. Con cota inferior $-L_-I$, basta $\mu>L_-$ para fuerte convexidad de parámetro $\mu-L_-$. No equivale a L2 centrada en cero ni a radio máximo obligatorio.

**Solución 4.** El iterado inicial coincide con el centro y anula el término proximal. Después del primer desplazamiento deja de anularse. Una época normalmente contiene varios minibatches, por lo que un paso y una época no son intercambiables.

**Solución 5.** Se exige residual final menor o igual que $\gamma$ veces el inicial, $\gamma\in[0,1]$. Con inicial no nulo y cociente en $[0,1]$, el cociente es tolerancia mínima admisible; si supera uno no existe tolerancia admisible. Con inicial cero se exige final cero sin dividir. $\gamma=0$ implica estacionariedad; con fuerte convexidad identifica el mínimo único, sin ella no garantiza mínimo global.

**Solución 6.** La fórmula es $B(w)^2=1+1/(w-1)^2$, de donde $B(0)=\sqrt2$ y $B(1/2)=\sqrt5$. En uno, el global es cero y los locales son $1,-1$: cancelación, cociente indefinido. Si todos los locales con peso positivo y el global son cero, la convención excepcional original fija $B=1$. La varianza del ejemplo es siempre uno.

**Solución 7.** Con todos los supuestos, $\rho>0$ certifica descenso esperado proporcional a norma de gradiente al cuadrado. Las dos restricciones no bastan: con $L=B=1$, $K=10$, $\gamma=L_-=0$ y $\mu=1$, $\rho\approx-2.04164$. No hay certificación por esa cota, pero no se prueba divergencia. La estacionariedad media necesita hipótesis válidas en las iteraciones utilizadas.

**Solución 8.** La media de extracciones independientes según $p_k$ es insesgada para la media ponderada. Normalizar muestras dentro de una selección uniforme produce un estimador de razón generalmente sesgado con tamaños diferentes; selección sin reemplazo necesita probabilidades de inclusión y control de varianza. En el corolario 9 se conserva el máximo original; si depende de selección y tolerancias aleatorias, hay que justificar condicionamiento. Una cota previa uniforme y coeficiente positivo es una opción suficiente conservadora propia, no afirmación adicional de los autores.

**Solución 9.** La recurrencia es $w_{j+1}-m=[1-\eta(\lambda+\mu)](w_j-m)$. La contracción exige $0<\eta(\lambda+\mu)<2$ y el cociente residual es $|1-\eta(\lambda+\mu)|^\tau$ con inicial no nulo. Crecer $\mu$ con tasa fija puede alejar el factor de cero y superar el intervalo estable. Una menor distancia del mínimo exacto al centro no implica menor error global finito.

**Solución 10.** Se obtiene $c_k=\lambda_k[1-(1-\eta(\lambda_k+\mu))^{\tau_k}]/(\lambda_k+\mu)$ y $\bar w=\sum_kp_kc_ka_k/\sum_kp_kc_k$, si el denominador no es cero. El óptimo original usa $p_k\lambda_k$, que no coincide en general con $p_kc_k$. En el ejemplo, $\mu=0,1/2,1,2$ da $14/11,42/37,1,6/7$. El error pasa de cero a $1/7$ al pasar de uno a dos; no hay mejora monótona universal.

### 15.3. Estado de evaluación personal

**Autoevaluación individual pendiente.** No se han registrado respuestas del estudiante ni se le asigna una calificación. Las revisiones externas 9,6/10 y 9,8/10 evalúan respectivamente el informe y la propuesta bibliográfica. No acreditan dominio individual ni aprobación del tutor.

## 16. Validación y registro diario

### 16.1. Alcance de la actualización científica previa

La actualización científica previa autorizó modificar exclusivamente la fila `liFederatedOptimizationHeterogeneous2020` de la matriz y crear esta nota. Se conservó la fila aprobada salvo la precisión expresa en `local_steps` sobre $U[1,E]$ y parciales con $E=1$. No se añadieron columnas, artículos ni nuevas decisiones definitivas. El cierre posterior se registra en §16.5.

Estado de matriz aprobado: `estudio_tecnico_realizado; revision_cientifica_preliminar_aprobada; implementacion_y_reproduccion_pendientes`. No implica selección definitiva ni autoevaluación superada.

### 16.2. Verificaciones matemáticas y documentales

Los cálculos didácticos se comprobaron con Python estándar y aritmética racional mediante `fractions.Fraction` cuando correspondía: mínimos, trayectorias, residuales, mapas afines, puntos fijos, distancias, coeficientes geométricos y ejemplo de disimilitud. Las evaluaciones de $\rho$ y medias de tabla se contrastan numéricamente. No son entrenamientos ni una implementación de FedProx como componente del proyecto.

La consolidación se verificó con Python estándar: lector CSV estricto, UTF-8 en ambos documentos, quince columnas, seis registros, IDs únicos, seis campos bibliográficos iniciales intactos, clave en BibTeX y estado exacto. Los cinco registros ajenos a FedProx y la cabecera se conservaron byte a byte, incluidos sus saltos CRLF; los hashes SHA-256 del contenido no sustituido coincidieron antes y después de escribir.

La nota nueva se comprobó separadamente, sin depender de que aparezca en el diff: dieciséis apartados, cuatro ejercicios, diez preguntas y diez soluciones separadas; delimitadores y llaves matemáticas, notación, tablas Markdown, espacios finales, enlaces locales y coherencia con la matriz. Los cálculos racionales y numéricos de los ejercicios y comprobaciones auxiliares pasaron. Esta validación estructural y matemática no sustituye la reproducción del artículo.

Se ejecutaron mediante RTK las comprobaciones solicitadas: `git status --short`, `git diff --stat`, `git diff -- research/papers/literature-matrix.csv` y `git diff --check`. El diff sustituye una fila de la matriz y no incluye automáticamente esta nota sin seguimiento. La comprobación de whitespace no detectó incidencias; la inspección de estado y del índice confirmó únicamente los dos archivos autorizados y ningún archivo staged. Git advirtió de permisos sobre su archivo global de exclusiones, sin impedir las consultas.

Los localizadores remiten a la edición oficial ya leída; no se ha repetido una auditoría bibliográfica externa. La validación local de enlaces y páginas no equivale a volver a medir disponibilidad remota ni a verificar la implementación original. Los detalles no comprobados siguen en §14.5.

### 16.3. Recomendaciones candidatas conservadas

- Mantener FedProx como baseline candidato prioritario.
- Separar admisión de parciales y proximalidad mediante ablaciones.
- Igualar participantes, pasos, pesos, datos, órdenes de minibatches y condiciones del solver para aislar el término proximal.
- Controlar conjuntamente $\mu$ y $\eta$ y contabilizar ajuste de hiperparámetros.
- No identificar $\gamma$ con pasos y no confundir estabilización, normalización, consistencia y tiempo.
- Mantener provisionalmente los cuatro escenarios y participación completa inicial del día 17.
- Contrastar mecanismos con FedNova durante el estudio posterior; no adelantar su implementación ni seleccionar baselines.

### 16.4. Límites de la actualización científica previa

Durante la actualización científica previa no se modificaron memoria persistente, decisiones, preguntas, alcance, BibTeX ni nota de FedAvg. No se instalaron dependencias ni se ejecutaron experimentos reales. No hay algoritmo propio, protocolo o contribución definitiva aprobados. No se realizó staging, commit ni push.

En ese paso, el cierre documental y las actualizaciones mínimas de contexto quedaron pendientes de autorización humana. La instrucción posterior del usuario autoriza ahora el cierre registrado a continuación, sin autorizar el versionado ni comenzar el estudio individual de FedNova.

### 16.5. Cierre documental del día 18 — 04/12/2026

El usuario aprueba las comprobaciones y autoriza el cierre documental de la jornada planificada para el 16/12/2026, dentro de la planificación v2.1. Antes de este cierre la nota contenía **1295 líneas, 78 bloques matemáticos, 16 apartados, cuatro ejercicios y diez preguntas con soluciones**. Se preserva el núcleo científico; las adiciones se concentran en metadatos y registro diario, sin copiar demostraciones a la memoria persistente.

| Trabajo realizado | Recuperación bajo demanda |
|---|---|
| Revisión oficial completa con apéndices; heterogeneidad estadística/de sistemas y distinción capacidad/trabajo. | §§1–2. |
| Objetivo proximal, gradiente, Hessiano, equivalencia condicionada con FedAvg, primer paso SGD e inexactitud. | §§3–4. |
| Algoritmos, estimadores, selección y agregación teórica frente a experimental. | §5. |
| Disimilitud, varianza, teoremas, corolarios, descenso rho y demostración explicativa. | §6. |
| Mu y eta, configuraciones, métricas, tabla, figuras y apéndices. | §§7–9. |
| Cuatro ejercicios verificados; punto fijo, influencia efectiva geométrica y cota del error. | §§10–11. |
| Comparación con FedAvg, cuatro escenarios, ablaciones y valoración de FedProx como candidato prioritario. | §§12–13. |
| Límites, preguntas, pendientes, diez preguntas de autoevaluación y soluciones separadas. | §§14–15. |
| Fila FedProx actualizada y validada tras revisión; precisión de parciales con E=1. | Matriz y §§8.5, 16.1–16.2. |

El cierre actualiza únicamente [memoria de continuidad](../../../MEMORIA_PROYECTO_TFG.md), [decisiones](../../decisions.md), [preguntas](../../questions.md) y esta nota. La matriz ya aprobada queda intacta, igual que BibTeX, scope.md y la ficha de FedAvg. No se repiten consultas bibliográficas ni auditorías científicas. Se conserva una conversación por semana salvo problemas de contexto, rendimiento o cambios de fase.

Las conclusiones persistentes distinguen aceptación y proximidad; calidad residual y trabajo; hipótesis de convergencia y resultados empíricos; muestreo teórico y experimental; trayectoria, normalización, consistencia y tiempo. Las derivaciones propias no reivindican novedad. Mu positivo no elimina siempre el desplazamiento del punto fijo ni mejora su error monótonamente. El 22 % reportado conserva todas las limitaciones de §9.6.

Las valoraciones documentales 9,6/10 y 9,8/10 y la autoevaluación pendiente se conservan según §15.3. Siguen abiertos implementación/reproducción, incertidumbres operativas de §14.5, calibración temporal, factibilidad CPU, protocolo definitivo, tutor y contribución. La cobertura documental pasa a 18/121 jornadas, aproximadamente 14,88 %; no mide horas reales ni aprendizaje individual.

La validación de cierre resultó satisfactoria: matriz completa y archivos protegidos idénticos a sus bytes anteriores; 78 bloques matemáticos y §§1–15 conservados. Se comprobaron CSV estricto, UTF-8, estructura, ejercicios, preguntas/soluciones, enlaces locales, alcance de cambios y posibles credenciales, además de esta nota sin seguimiento. Se ejecutaron `git status --short`, `git diff --stat` y `git diff --check`, sin incidencias de whitespace ni cambios ajenos.

Git reiteró la advertencia de permisos sobre el archivo global de exclusiones, sin impedir las comprobaciones. También avisó de la conversión futura LF a CRLF en decisions.md y questions.md. No se modificó la configuración de Git; ambos avisos se registran como advertencias, no como fallos de las comprobaciones.

El día 18 queda cerrado documentalmente, sin cerrar la semana 4 ni aprobar baselines, protocolo o contribución. No se instalan herramientas ni se implementan algoritmos o entrenamientos. No se hace staging, commit ni push: el versionado definitivo requiere autorización expresa posterior.

### 16.6. Preparación del día 19 — FedNova, sin comenzar el estudio

Jornada planificada para el **17/12/2026**. Estos son objetivos de continuidad, no tareas ejecutadas durante el cierre:

1. Estudiar el original de Wang et al. (2020), NeurIPS, identificado en la matriz como `NEURIPS2020_564127c0`.
2. Analizar formalmente la inconsistencia del objetivo causada por cantidades heterogéneas de entrenamiento local.
3. Estudiar el marco general de actualizaciones locales.
4. Comprender la normalización mediante coeficientes del solver local.
5. Distinguir normalización de la contribución local y escala de la actualización global.
6. Examinar garantías de convergencia y sus supuestos.
7. Comparar FedNova con FedAvg y FedProx.
8. Extender los ejemplos cuadráticos de los días 17 y 18.
9. Comprobar si la normalización elimina el desplazamiento del punto fijo en esos ejemplos y bajo qué condiciones.
10. Separar consistencia del objetivo, eficiencia temporal y asignación del presupuesto local.
11. Valorar FedNova como baseline candidato especialmente relevante, sin selección definitiva.
12. Proponer la actualización de su ficha bibliográfica después del estudio y aplicarla solo tras revisión humana.

No se comienza aquí esa lectura ni se adelantan sus conclusiones, implementaciones o experimentos. Continúan pendientes la revisión del tutor y la selección de contribución.
