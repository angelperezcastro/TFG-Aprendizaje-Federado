# Fundamentos del aprendizaje federado síncrono

> Borrador académico v0.2 — 30/11/2026. Texto provisional para integrar en la memoria, con citas de Pandoc/Markdown basadas en las claves de Better BibTeX y un objetivo orientativo de dos páginas.
>
> Pendientes para la integración en la plantilla LaTeX: comprobar la extensión maquetada, fijar el formato definitivo de las citas, eliminar las notas editoriales y actualizar las decisiones metodológicas cuando sean aprobadas. Esta nota editorial no forma parte del capítulo.

## Aprendizaje federado y formulación del problema

El aprendizaje federado (*Federated Learning*, FL) es un paradigma de aprendizaje automático distribuido en el que distintas entidades colaboran en el entrenamiento de un modelo sin transferir sus datos originales a un repositorio central. Entre sus motivaciones se encuentran las restricciones de acceso a datos, su privacidad y el coste asociado a su intercambio [@luzonTutorialFederatedLearning2024, pp. 824–826]. Mantener los datos en origen reduce el intercambio de información bruta, pero no garantiza por sí solo la privacidad frente a inferencias a partir de las actualizaciones del modelo [@luzonTutorialFederatedLearning2024, sección III-D, p. 828]. En este trabajo se considera inicialmente el aprendizaje federado horizontal, con espacios de características compatibles y ejemplos propios de cada participante.

Sea $K\in\mathbb Z_{>0}$ el número de clientes y $D_k=\{(x_{k,j},y_{k,j})\}_{j=1}^{n_k}$ el conjunto local del cliente $k$, con $n_k\in\mathbb Z_{>0}$. Para un modelo parametrizado por $w\in\mathbb R^d$, con $d\in\mathbb Z_{>0}$, se define la pérdida empírica local como

$$
F_k(w)=\frac{1}{n_k}\sum_{j=1}^{n_k}\ell(w;x_{k,j},y_{k,j}),
$$

donde $\ell$ es la función de pérdida por ejemplo. Bajo una ponderación uniforme por observación, el objetivo global se formula como

$$
\min_{w\in\mathbb R^d} F(w),\qquad F(w)=\sum_{k=1}^K p_kF_k(w),\qquad p_k=\frac{n_k}{\sum_{h=1}^K n_h}.
$$

Esta formulación equivale a minimizar la pérdida media de la colección distribuida, contabilizando cada observación una vez, sin exigir que los datos se encuentren físicamente centralizados. Se corresponde, con una adaptación de la notación, con las ecuaciones (4.2) y (4.3) de Yang et al. [@2019YangFederated, pp. 56–57]. La igualdad de tamaños de los conjuntos locales no implica igualdad de distribuciones, y las funciones objetivo locales pueden diferir sustancialmente en escenarios non-IID.

## Entrenamiento local y agregación

En una arquitectura cliente-servidor síncrona, el servidor distribuye el modelo global $w^t$, con $t\in\mathbb Z_{\geq0}$, a los clientes seleccionados. Estos entrenan y devuelven sus contribuciones, que el servidor agrega para obtener el modelo de la siguiente ronda [@luzonTutorialFederatedLearning2024, pp. 826–827]. Federated Averaging (FedAvg) alterna actualizaciones locales y agregación de parámetros [@pmlr-v54-mcmahan17a; @2019YangFederated, pp. 58–60]. Su desarrollo aparece en la sección 2 de McMahan: página 4 del archivo PDF y algoritmo 1 en la página 5, distintas de la paginación editorial 1273–1282.

Para SGD sin momentum, con tasa común y constante $\eta>0$, cada cliente comienza en $w_{k,0}^t=w^t$ y ejecuta $\tau_k^t\in\mathbb Z_{\geq0}$ actualizaciones locales:

$$
w_{k,s+1}^t=w_{k,s}^t-\eta g_{k,s}^t,\qquad s=0,\ldots,\tau_k^t-1.
$$

Aquí $g_{k,s}^t$ es el gradiente medio de la función de pérdida sobre el minibatch, evaluado en $w_{k,s}^t$ y normalizado por su número real de muestras. El tamaño nominal es $B_k\in\mathbb Z_{>0}$; el último lote puede ser menor. Para una ronda concreta se omite el superíndice $t$ en $B_k$, $E_k$ y $\tau_k$. Con $E_k\in\mathbb Z_{\geq0}$ épocas completas, conservando el lote final y realizando una actualización por minibatch, se obtiene $\tau_k=E_k\lceil n_k/B_k\rceil$. Los pasos dependen así del volumen de datos y del presupuesto de entrenamiento. El desplazamiento local es $\delta_k^t=w_{k,\tau_k^t}^t-w^t=-\eta\sum_{s=0}^{\tau_k^t-1}g_{k,s}^t$.

Si todos los clientes del conjunto seleccionado no vacío $S_t\subseteq\{1,\ldots,K\}$ aportan sus modelos, una agregación de FedAvg ponderada por muestras puede expresarse como

$$
w^{t+1}=w^t+\sum_{k\in S_t}q_k^t\delta_k^t,\qquad q_k^t=\frac{n_k}{\sum_{h\in S_t}n_h}.
$$

Los pesos $q_k^t$ coinciden con los del objetivo global cuando la participación es completa; en otro caso, dependen del conjunto participante. Mientras $F$ define el objetivo que se pretende minimizar, la regla de agregación determina cómo se combinan las contribuciones locales para intentar resolverlo.

## Heterogeneidad computacional y eficiencia temporal

La heterogeneidad estadística, asociada a las diferencias entre distribuciones de datos, debe distinguirse de la heterogeneidad computacional, asociada a diferencias de recursos y velocidades de procesamiento. En el primer caso, las trayectorias locales pueden desviarse de una referencia de optimización global, fenómeno denominado *client drift*. SCAFFOLD aborda esta dificultad mediante variables de control [@luzonTutorialFederatedLearning2024, p. 843; @pmlr-v119-karimireddy20a]. Por otra parte, clientes con capacidades diferentes pueden realizar cantidades desiguales de trabajo cuando el protocolo impone un presupuesto temporal común. En este contexto, la agregación convencional puede inducir una dinámica que favorezca un objetivo diferente del original. Este problema de inconsistencia del objetivo constituye la motivación central de FedNova [@NEURIPS2020_564127c0]. Ambos fenómenos están relacionados, pero no son equivalentes.

La heterogeneidad computacional también afecta a la duración de las rondas. Supongamos inicio simultáneo, ejecución paralela, velocidades locales constantes $v_k^t>0$ en pasos por segundo y espera de todos los participantes seleccionados. Si los costes de comunicación, servidor y agregación son despreciables, la duración idealizada de la ronda coincide con la de la fase local paralela:

$$
T_{\mathrm{ronda}}^t=\max_{k\in S_t}\frac{\tau_k^t}{v_k^t}.
$$

Con trabajo fijo, los participantes más lentos (*stragglers*) pueden limitar la ronda. Permitir trabajo desigual puede reducir la espera y aumentar la fracción de tiempo dedicada al entrenamiento bajo estos supuestos; no equivale a eficiencia energética ni a utilización física de CPU/GPU. Una ronda más corta tampoco garantiza alcanzar antes una calidad determinada. La evaluación debe combinar calidad predictiva, evolución por rondas y coste temporal, distinguiendo rendimiento del modelo y del sistema [@luzonTutorialFederatedLearning2024, pp. 831–833]. Interesa medir el tiempo acumulado hasta un umbral de calidad común: el tiempo de pared mide la duración transcurrida; el de CPU contabiliza ejecución del procesador, y el virtual expresa la duración calculada por la simulación. El objetivo del trabajo es investigar el compromiso entre eficiencia temporal y calidad de optimización con trabajo local desigual; la agregación concreta y el protocolo se definirán tras la revisión de la literatura.
