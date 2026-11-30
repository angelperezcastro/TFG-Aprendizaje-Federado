# Semana 2 — Día 5: Consolidación de fundamentos y redacción de la memoria

**Fase:** Fundamentos\

## 1. Objetivo y alcance

La página 7 de la planificación v2.1 establece: repasar los apartados I, II, III y V del tutorial, completar las notas con páginas y bibliografía y redactar dos páginas de fundamentos para la memoria. Esta síntesis reúne los contenidos de los días 1–4 y proporciona un índice de trazabilidad. El borrador académico independiente `fundamentos_memoria_borrador.md` constituye el tercer entregable de trabajo (extensión orientativa de dos páginas, pendiente de maquetar con la plantilla oficial). No se afirma que el alumno haya completado las lecturas o la autoevaluación por el mero hecho de disponer de estos documentos.

Se han consultado el PDF de Luzón y las páginas 55–57 de Yang del proyecto; se mantiene la comprobación de 4.3.2 de la jornada 2. Los artículos de SCAFFOLD y FedNova se incorporaron en la jornada 3 a partir de sus resúmenes y fichas editoriales; su estudio completo queda pendiente. La consolidación se ha contrastado con las versiones locales auditadas y versionadas de los apuntes de los días 1–4. No se añaden referencias ni se selecciona todavía un método definitivo.

## 2. Repaso dirigido del tutorial

En el PDF del proyecto la página física 1 corresponde a la página impresa 824; se cumple p. PDF = p. impresa − 823. Las secciones pueden compartir página con la siguiente o la anterior.

| Sección | Páginas impresas | Páginas PDF | Qué recuperar |
|---|---|---|---|
| I. Introduction | 824–825 | 1–2 | Motivación, contexto, alcance del tutorial. |
| II. Federated Learning: Why, What and What for? | 825–826 | 2–3 | Privacidad, comunicación, acceso a datos, aprendizaje por rondas; ec. (1), p. 826. |
| III. Federated Learning Foundations | 826–829 | 3–6 | Flujo de trabajo (fig. 2, p. 827), arquitecturas, categorías y mecanismos de privacidad. |
| V. Methodology for Designing a Simulated Federated Learning Scenario | 831–833 | 8–10 | Figura 6 (p. 831), problema/datos, modelo, agregación, entrenamiento y evaluación. |
| VIII-B. Personalized Federated Learning (complemento del día 3) | 843, comienzo | 20 | Mención de client drift y referencia [93] a SCAFFOLD. |

### 2.1. Apartados I y II: por qué y qué es FL

El aprendizaje federado (FL) permite que distintos propietarios de datos colaboren en el aprendizaje de un modelo sin reunir sus datos de entrenamiento en un servidor central. El tutorial sitúa su motivación en tres desafíos: privacidad, costes de comunicación y acceso a datos. Son motivaciones y ventajas potenciales, no garantías universales. Compartir parámetros en vez de datos originales no elimina el riesgo de inferencia sobre estos; tampoco garantiza menor comunicación en cualquier configuración. El propio apartado III-D introduce mecanismos de protección adicionales.

La ecuación (1) de Luzón (p. 826) describe una agregación general de modelos locales seguida de su distribución. No es la ecuación de pérdida empírica ponderada: esta última se desarrolla en Yang, ecuaciones (4.2)–(4.3). Distinguir ambas evita confundir el objetivo que se pretende minimizar con el procedimiento utilizado para hacerlo.

### 2.2. Apartado III: cómo se organiza el entrenamiento

La figura 2 distingue entrenamiento local, comunicación, agregación, entrega del resultado y actualización local. En el escenario inicialmente considerado, el servidor distribuye un modelo común a los clientes seleccionados; estos entrenan y devuelven contribuciones, y el servidor agrega las aceptadas antes de iniciar la siguiente ronda. Es una elección de protocolo centralizado y síncrono; no es una definición universal de FL. El FL horizontal (HFL) contempla participantes con espacios de características compatibles y diferentes ejemplos; en FL vertical (VFL), las características se distribuyen entre partes con entidades compartidas. El TFG se plantea inicialmente en HFL.

IID significa independiente e idénticamente distribuido, no que todos los clientes posean exactamente la misma cantidad de datos ni que sus pérdidas empíricas coincidan. La heterogeneidad estadística se refiere a diferencias de distribución; la cantidad de muestras y la capacidad computacional son dimensiones que conviene controlar separadamente.

### 2.3. Apartado V: cómo diseñar y evaluar un escenario

La figura 6 y los apartados a–d guían la elección del tipo de problema y distribución de datos, modelo, agregación y estrategia de entrenamiento/evaluación. Las decisiones sobre participación, optimizador, rondas y métricas son parte del protocolo experimental. La evaluación debe distinguir rendimiento local y global del rendimiento del sistema. En el TFG, esta metodología orienta el diseño, pero aún no implica aprobar dataset, framework, arquitectura ni algoritmo novedoso.

## 3. Síntesis matemática del día 1: objetivo global

Sea $K$ el número de clientes, $D_k$ su conjunto de entrenamiento de tamaño $n_k>0$, y $w\in\mathbb R^d$ el vector de parámetros. Si cada observación se contabiliza una vez y tiene igual peso, se define:

$$
F_k(w)=\frac{1}{n_k}\sum_{j=1}^{n_k}\ell(w;x_{k,j},y_{k,j}),\qquad N=\sum_{k=1}^K n_k.
$$

$$
F(w)=\sum_{k=1}^K p_kF_k(w),\qquad p_k=\frac{n_k}{N},\qquad \sum_k p_k=1.
$$

El problema consiste en minimizar $F$. Sustituyendo $F_k$ se obtiene $F(w)=N^{-1}\sum_k\sum_j\ell(w;x_{k,j},y_{k,j})$, la pérdida media de la colección distribuida. Por ejemplo, si tres clientes tienen 100, 200 y 700 muestras, sus pesos son 0,1, 0,2 y 0,7. No son tres pesos iguales: se está ponderando por muestra, no por cliente. La identidad no presupone IID. Fuente: Yang et al., sección 4.3.1, pp. 56–57, ecuaciones (4.2) y (4.3), adaptadas a nuestra notación.

## 4. Síntesis del día 2: entrenamiento local

En la ronda $t$, $S_t$ es el conjunto no vacío de clientes seleccionados. En el caso ideal sin fallos todos ellos contribuyen a la agregación. Cada cliente parte de $w_{k,0}^t=w^t$ y, con SGD sin momentum y tasa constante $\eta>0$, realiza:

$$
w_{k,s+1}^t=w_{k,s}^t-\eta g_{k,s}^t,\qquad s=0,\ldots,\tau_k^t-1.
$$

El gradiente de minibatch $g_{k,s}^t$ se evalúa en el modelo local tras $s$ pasos. El estado terminal es $w_k^t=w_{k,\tau_k^t}^t$ y su desplazamiento es

$$
\delta_k^t=w_k^t-w^t=-\eta\sum_{s=0}^{\tau_k^t-1}g_{k,s}^t.
$$

Con minibatches de tamaño $B_k\in\mathbb N_{>0}$ y una actualización por minibatch, el número de pasos por época $L_k=\lceil n_k/B_k\rceil$ si se conserva el lote final incompleto. Para $E_k\in\mathbb N_0$ épocas completas, $\tau_k=E_k L_k$. Si se descarta el último lote incompleto, se usa el suelo; en ese caso el recorrido nominal de una época puede omitir muestras. Un presupuesto de pasos también puede terminar antes de completar una época. Yang, 4.3.2, pp. 58–60, algoritmo 4.1 (p. 59), describe los bucles locales; el tratamiento explícito de redondeos es una elaboración de los apuntes.

Ejemplo: $n_k=1000$, $B_k=32$ y $E_k=3$. Como 31 lotes completos contienen 992 muestras, quedan 8. Con el último lote hay 32 pasos por época y 96 en total; sin él hay 31 y 93, respectivamente. La media de los gradientes calculados en sucesivos modelos no es, en general, el gradiente medio de toda la época en un único modelo.

Para la variante de FedAvg ponderada por tamaño de muestra entre participantes que entregan resultados (aquí $S_t$),

$$
q_k^t=\frac{n_k}{\sum_{h\in S_t}n_h},\qquad
w^{t+1}=\sum_{k\in S_t}q_k^t w_k^t=w^t+\sum_{k\in S_t}q_k^t\delta_k^t.
$$

Con participación completa $q_k^t=p_k$; con participación parcial, estos pesos no garantizan por sí mismos insesgadez respecto al objetivo global. Si hay resultados rechazados o tardíos, se requiere distinguir el conjunto seleccionado del aceptado. Fuente de continuidad: McMahan et al. (2017), sección 2, desarrollo en p. 4 del PDF y algoritmo 1 en p. 5 del PDF; Yang, algoritmo 4.1. La normalización explícita de los participantes es la convención de este escenario.

## 5. Síntesis del día 3: deriva local e inconsistencia del objetivo

Si todos participan, realizan un único paso de gradiente completo y comparten tasa de aprendizaje, la actualización agregada coincide con un paso sobre el gradiente global. Con varios pasos, los gradientes se evalúan en distintos estados locales. La heterogeneidad de objetivos puede producir *client drift*, incluso con trabajo igual. SCAFFOLD estudia este fenómeno y propone variables de control; se ha leído su motivación, no auditado todavía sus teoremas.

Con cantidades desiguales de trabajo, una aproximación de primer orden que reemplaza todos los gradientes de una trayectoria por el gradiente local inicial da

$$
\delta_k^t\approx -\eta\tau_k^t\nabla F_k(w^t).
$$

No es una identidad general: supone que los gradientes son suficientemente próximos al inicial (y prescinde del ruido de minibatches o lo trata de manera apropiada). Con participación completa, $\bar\tau^t=\sum_k p_k\tau_k^t>0$ y $\alpha_k^t=p_k\tau_k^t/\bar\tau^t$, resulta

$$
w^{t+1}\approx w^t-\eta\bar\tau^t\sum_k\alpha_k^t\nabla F_k(w^t).
$$

Si los coeficientes son fijos e independientes de $w$, esa dirección corresponde al objetivo reponderado $\widetilde F(w)=\sum_k\alpha_k F_k(w)$. Si cambian con las rondas o dependen de $w$, no puede suponerse un único objetivo fijo de esta forma. FedNova aborda la inconsistencia del objetivo asociada al trabajo local desigual; no debe identificarse automáticamente con cualquier client drift ni suponerse que resuelve todos los costes temporales.

Recordatorio del ejemplo del día 3: $F_A(w)=\tfrac12(w+2)^2$, $F_B(w)=\tfrac12(w-2)^2$, pesos iguales, $\eta=0{,}1$ y uno frente a cuatro pasos de gradiente completo. El óptimo global es cero. Partiendo de cero, los clientes devuelven −0,2 y 0,6878, y la media es 0,2439. La recurrencia exacta es $w^{t+1}=0{,}77805w^t+0{,}2439$. Con presupuestos fijos, su punto fijo es $4878/4439\approx1{,}098896$, mientras que el mínimo de la aproximación de primer orden es 1,2. Distinguir ambos valores es crucial: el ejemplo muestra una posibilidad, no una garantía general de comportamiento de FedAvg ni una demostración de superioridad de FedNova.

## 6. Síntesis del día 4: stragglers y tiempo

Un straggler entrega su contribución relativamente tarde respecto a los demás o al plazo del protocolo. La heterogeneidad de velocidad no obliga a tener diferentes números de pasos: con trabajo fijo, se manifiesta en tiempos distintos. Con un plazo común puede dar lugar a trabajo desigual.

Con velocidad idealizada $v_k^t>0$ en pasos/s, $T_{k,\mathrm{loc}}^t=\tau_k^t/v_k^t$. Si todos comienzan simultáneamente, entrenan en paralelo, no hay costes de comunicación y se espera a todos, $T_{\mathrm{ronda}}^t=\max_{k\in S_t}T_{k,\mathrm{loc}}^t$. Si se incluyen duraciones de descarga $d_k^t$ y subida $u_k^t$ y un coste de servidor no solapado, bajo rutas concurrentes se puede usar $\Lambda_k^t=d_k^t+T_{k,\mathrm{loc}}^t+u_k^t$ y $T_{\mathrm{ronda}}^t=T_{\mathrm{srv}}^t+\max_{k\in S_t}\Lambda_k^t$. No es una ley universal de un simulador o despliegue real. En el modelo local sin comunicación, la espera es $W_k^t=T_{\mathrm{ronda}}^t-T_{k,\mathrm{loc}}^t$ y la ocupación temporal idealizada es $U^t=\sum_{k\in S_t} T_{k,\mathrm{loc}}^t/(|S_t|T_{\mathrm{ronda}}^t)$, si la duración es positiva.

### Ejemplo integrado

Clientes A (lento), B (intermedio), C (rápido), con 320 muestras cada uno, minibatch 32 y velocidades 1, 2 y 4 pasos/s. Cada época completa son 10 pasos.

| Magnitud | Dos épocas por cliente | Presupuesto común de 10 s |
|---|---:|---:|
| Pasos A/B/C | 20 / 20 / 20 | 10 / 20 / 40 |
| Tiempos locales A/B/C (s) | 20 / 10 / 5 | 10 / 10 / 10 |
| Pasos totales | 60 | 70 |
| Duración paralela (s) | 20 | 10 |
| Espera acumulada (s-cliente) | 25 | 0 |
| Ocupación temporal | 7/12 ≈ 58,33 % | 100 % |
| Ejemplos procesados (con repetición) | 1920 | 2240 |
| Recorridos globales equivalentes por volumen | 2 | 7/3 |
| Pasos/s agregados | 3 | 7 |

Los recorridos equivalentes no implican que cada muestra se haya procesado el mismo número de veces. La mejora temporal idealizada del 50 % y el incremento de trabajo de 1/6 (≈ 16,67 %) no son resultados predictivos ni mediciones. No prueban una mejora de convergencia. El ejemplo utiliza los nombres de clientes del día 2 y políticas descritas por su nombre, evitando ambigüedades con las etiquetas de estrategias.

### Tiempo hasta una calidad prefijada

Tras $R\in\mathbb N_0$ rondas, $T_{\mathrm{acum}}(R)=\sum_{t=0}^{R-1}T_{\mathrm{ronda}}^t$. Si se evalúa una accuracy $A(w^R)$ en cada ronda (incluyendo el estado inicial), el primer alcance de un umbral $A_\star$ es $R_\star=\min\{R\in\mathbb N_0:A(w^R)\ge A_\star\}$, cuando ese conjunto no está vacío. Si no se alcanza dentro del presupuesto, informar del presupuesto y calidad observada; no inventar un tiempo. En una ejecución real deben definirse los costes incluidos y distinguir tiempo de pared, tiempo de CPU y tiempo virtual de simulación. Alcanzar un umbral una vez no prueba convergencia matemática.

## 7. Mapa de trazabilidad bibliográfica de toda la semana

| Jornada | Afirmación o elemento | Fuente y localización verificable | Tipo de evidencia |
|---|---|---|---|
| 1 | Definición y rondas de FL | Luzón, II, pp. 825–826, ec. (1), p. 826 | PDF del proyecto |
| 1 | Limitaciones de privacidad y mecanismos adicionales de protección | Luzón, III-D, p. 828 para las limitaciones; pp. 828–829 para los mecanismos | Texto publicado del tutorial |
| 1 | Pérdida global y locales ponderadas | Yang, 4.3.1, pp. 56–57, ecs. (4.2)–(4.3) | PDF pp. 76–77 |
| 1–2 | FedAvg: entrenamiento local y agregación de modelos | McMahan et al. (2017), sección 2: desarrollo en p. 4 del PDF; algoritmo 1 en p. 5 del PDF. Paginación editorial del artículo: 1273–1282 | Artículo original; consulta parcial, lectura detallada pendiente |
| 2 | Hiperparámetros locales y participación | Luzón, III-A p. 827 y V-d p. 832 | PDF pp. 4 y 9 |
| 2 | Selección, bucles de SGD, agregación | Yang, 4.3.2, pp. 58–60, algoritmo 4.1 p. 59 | PDF pp. 78–80; comprobación previa |
| 2 | Techo/suelo y ejemplos | Derivación de los apuntes a partir de la definición de minibatch | Elaboración propia |
| 3 | Client drift | Luzón, VIII-B, p. 843, ref. [93]; Karimireddy et al., resumen | Tutorial y lectura introductoria |
| 3 | Objective inconsistency | Wang et al., resumen | Lectura introductoria |
| 3 | Recurrencias, punto fijo, matriz 2×2 | Ejercicios y propuesta de los apuntes | Elaboración propia |
| 4 | Metodología y evaluación | Luzón, V, pp. 831–833, fig. 6 y apartado d | PDF pp. 8–10 |
| 4 | Duración, espera, ocupación y umbral | Modelos idealizados y definiciones operativas de los apuntes | Elaboración propia |
| 5 | Síntesis para la memoria | Fuentes anteriores, distinguiendo límites de lectura | Borrador académico |

La matriz de trazabilidad complementa los apuntes ya versionados. Si Codex identifica una omisión relevante en los documentos anteriores, debe informar de la página y proponer una corrección concreta; no se reescriben los apuntes indiscriminadamente ni se atribuyen páginas no comprobadas a las fuentes primarias.

## 8. Diseño provisional y cuestiones pendientes

La hipótesis de trabajo no aprobada es que un protocolo que aproveche velocidades diferentes puede reducir espera y mejorar el tiempo hasta una calidad objetivo, pero que la agregación debe contemplar los efectos del trabajo local desigual. El problema de investigación exige evaluar ambos factores, no solo maximizar pasos/s. La matriz IID aproximado/non-IID × trabajo igual/desigual permite comenzar a separarlos, manteniendo controles de tamaño de datos, inicialización, optimizador, participación y presupuesto. La comparación definitiva se decidirá después del estado del arte y del contraste con el tutor. FedAvg es referencia natural; SCAFFOLD y FedNova son literatura pertinente, no métodos definitivamente elegidos. No se ha definido todavía contribución novedosa, dataset, framework ni resultados.

## 9. Autoevaluación de cierre (respuestas de referencia)

1. ¿Qué diferencia hay entre $p_k$ y $q_k^t$? El primero fija el objetivo global ponderado por muestras; el segundo pondera los participantes de una ronda bajo la convención indicada. Coinciden con participación completa.
2. ¿Cuántos pasos son tres épocas con 1000 muestras y lote de 32? 96 con lote incompleto, 93 si se descarta, suponiendo una actualización por lote.
3. ¿Por qué un cliente lento no implica necesariamente menos pasos? Porque con trabajo fijo tarda más; solo una política que permite variar el trabajo puede convertir velocidades distintas en números de pasos distintos.
4. ¿Qué separa client drift de objective inconsistency? El primero se refiere a la desviación de las actualizaciones/trayectorias locales; el segundo a que la dinámica favorece un objetivo distinto. Pueden coexistir, pero no son sinónimos.
5. ¿Por qué se utiliza el máximo de tiempos? Porque en una fase concurrente con espera de todos, termina cuando acaba el último cliente. La suma mide trabajo temporal acumulado o una ejecución secuencial.
6. ¿Qué mide el tiempo hasta objetivo? El tiempo acumulado hasta el primer alcance observado del umbral común; no una garantía de convergencia ni de estabilidad posterior.
7. ¿Qué queda por decidir? La propuesta específica, sus baselines definitivos, configuración experimental y alcance, tras revisar literatura y hablar con el tutor.

## 10. Bibliografía y estado de lectura

Claves contrastadas con `references/references.bib` de la rama local. No crear nuevas entradas.

- `luzonTutorialFederatedLearning2024`: Luzón et al. (2024), *A Tutorial on Federated Learning from Theory to Practice: Foundations, Software Frameworks, Exemplary Use Cases, and Selected Trends*. IEEE/CAA Journal of Automatica Sinica, 11(4), 824–850. DOI: 10.1109/JAS.2024.124215. Secciones I, II, III, V y VIII-B (inicio).
- `2019YangFederated`: Yang et al. (2019), *Federated Learning*. Morgan & Claypool. DOI: 10.2200/S00960ED2V01Y201910AIM043. ISBN electrónico corregido 9781681736983. Secciones 4.3.1–4.3.2, pp. 55–60.
- `pmlr-v54-mcmahan17a`: McMahan et al. (2017), *Communication-Efficient Learning of Deep Networks from Decentralized Data*. AISTATS, PMLR 54, 1273–1282 (paginación editorial). https://proceedings.mlr.press/v54/mcmahan17a.html. Referencia consultada parcialmente para FedAvg: sección 2, desarrollo en p. 4 del PDF y algoritmo 1 en p. 5 del PDF; lectura detallada pendiente.
- `pmlr-v119-karimireddy20a`: Karimireddy et al. (2020), *SCAFFOLD: Stochastic Controlled Averaging for Federated Learning*. ICML, PMLR 119, 5132–5143. https://proceedings.mlr.press/v119/karimireddy20a.html. Resumen; lectura detallada pendiente.
- `NEURIPS2020_564127c0`: Wang et al. (2020), *Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization*. NeurIPS 33, 7611–7623. Resumen; lectura detallada pendiente.

## 11. Criterios de cierre

- Repasar las secciones indicadas y contrastar la comprensión con los apuntes de los días 1–4.
- Validar la matriz de páginas y las cinco claves frente a las versiones locales; corregir solo carencias justificadas.
- Leer y revisar personalmente el borrador `fundamentos_memoria_borrador.md`, que no sustituye la memoria definitiva.
- Auditar ambos documentos con Codex y aplicar únicamente las correcciones pertinentes.
- Versionar los dos entregables y cualquier ajuste puntual de notas anteriores expresamente autorizado; excluir cambios de semana 1 y `.serena/`.
- Registrar el resultado del commit/push y confirmar la autoevaluación. No contabilizar horas planificadas como horas reales medidas.
