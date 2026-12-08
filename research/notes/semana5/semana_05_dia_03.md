# Semana 5, día 3 — Stragglers, plazos y relojes experimentales

- **Jornada 23 del TFG.** Fecha real 08/12/2026. Fecha planificada 23/12/2026. Adelanto de 15 días.
- **Objetivos del plan v2.1, p. 10.** Estudiar dos trabajos sobre clientes rezagados y plazos, comparar el trabajo local y la agregación y precisar qué tiempo reportan.
- **Estado.** Estudios técnicos asistidos documentados, con auditoría **APTO CON PENDIENTES DOCUMENTADOS** tras corregir cuatro incidencias menores. 23 de 121 jornadas cerradas documentalmente (19,01 %). Día 23 realizado el 08/12/2026, planificado para el 23/12/2026, con 15 días de adelanto. Autoevaluación personal sin realizar.
- **Trazabilidad.** Se amplían la [revisión exploratoria del día 20](../semana4/semana_04_dia_05.md) y el [cribado del día 21](semana_05_dia_01.md). La [nota del día 22](semana_05_dia_02.md) documenta Zeng y FedaGrac. Las claves están en el [BibTeX](../../../references/references.bib) y la [matriz](../../papers/literature-matrix.csv). Los cálculos didácticos y las propuestas del protocolo son propios.

## 1. FedBalancer

Jaemin Shin, Yuanchun Li, Yunxin Liu y Sung-Ju Lee (2022), *FedBalancer: Data and Pace Control for Efficient Federated Learning on Heterogeneous Clients*, ACM MobiSys, pp. 436–449. Clave **shinFedBalancerDataPace2022**. Se utilizó el PDF editorial local verificado, de 14 páginas. [DOI](https://doi.org/10.1145/3498361.3538917) · [PDF editorial, copia de los autores](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf).

### Selección y control de pérdida (§§3.1–3.2, algoritmos 1–3)

El servidor envía modelo, umbral global de pérdida y plazo a los clientes seleccionados. Cada cliente estima cuántas muestras $S_i$ puede entrenar durante las $E$ épocas previstas con su latencia media por minibatch. Los autores toman diez muestras iniciales de latencia. El algoritmo 1 utiliza el conjunto entero si $S_i\ge |D_i|$. Si no, divide por pérdida almacenada en $OT_i$ (pérdida $\ge\ell_R$) y $UT_i$ (inferior), y pide $pL_i$ muestras del primer grupo y $(1-p)L_i$ del segundo, con $L_i=\max(S_i,|OT_i|)$ y $p\in[0{,}5,1]$. Los ejemplos de baja pérdida pueden ayudar a evitar olvido. El máximo puede superar lo que cabe en $E$ épocas. El pseudocódigo deja sin precisar redondeo, reemplazo y reasignación si un grupo carece de muestras suficientes.

El cliente obtiene su lista de pérdidas tras una primera pasada hacia delante y actualiza las entradas de ejemplos entrenados. Las pérdidas tienen distintas antigüedades. El algoritmo 2 recibe el mínimo y el percentil 80 locales con ruido gaussiano. Usa el mínimo de los resúmenes bajos $l_l$ y la media de los altos $l_h$, con $\ell_{R+1}=l_l+(l_h-l_l)\mathrm{ltr}$. El ruido protege resúmenes según el diseño publicado. El estudio no acredita una garantía integral de privacidad.

El algoritmo 3 usa $U_R=LSum_R/(L_R D_R)$, con suma de pérdidas y número de muestras seleccionadas de clientes que entregan y plazo $D_R$. Cada $w$ rondas compara dos ventanas consecutivas. Si la anterior tiene mayor utilidad, aumenta el ratio $\mathrm{ltr}$ en lss y reduce $\mathrm{ddlr}$ en dss. En otro caso invierte los cambios. Ambos se acotan a $[0,1]$ e inician en 0 y 1, respectivamente. Deducción: una caída de utilidad también puede proceder de un cambio de participantes. El filtrado por pérdida y la probabilidad de entrega pueden modificar la influencia estadística aun con pesos por muestras.

### Plazo y aceptación (§3.3, fig. 4 y algoritmo 4)

Para un cliente seleccionado, el servidor estima $\widehat C_i(e)=\overline T_i^\downarrow+\overline T_i^\uparrow+\widehat T_i^{train}(e)$. Las cantidades deben estar en segundos. La línea 7 suma medias como latencias, aunque la prosa habla de velocidades de red. La aproximación impresa de entrenamiento es $(|OT_i|-1)\bar B_i e/\mathrm{batchSize}$, donde $\bar B_i$ es la latencia media de un minibatch. El tamaño de $OT_i$ puede diferir del subconjunto utilizado por el algoritmo 1. Hay casos sin aclarar si el conjunto es pequeño o vacío.

$$
\mathrm{DDL\!-\!E}_e(t)=\frac{\sum_i\mathbf 1\{\widehat C_i(e)\le t\}}{t},
\qquad D_{R+1}=d_l+(d_h-d_l)\mathrm{ddlr}.
$$

El algoritmo 4 barre segundos enteros desde 1 hasta cubrir todas las finalizaciones estimadas. Obtiene $d_l$ y $d_h$ maximizando la razón para una época y para $E$ épocas, respectivamente. El plazo interpolado puede diferir de ambos máximos. Fig. 4: FEMNIST alcanza el pico publicado en 172 s y 2,57 finalizaciones/s, y Shakespeare en 157 s y 0,13 finalizaciones/s. DDL-E cuenta clientes completados por segundo. Su máximo en la rejilla carece de una garantía de optimalidad para el tiempo hasta calidad.

**Una ronda.** Seleccionar clientes y enviar modelo, umbral y plazo. Seleccionar muestras, entrenar las épocas que caben y reservar tiempo para devolver un modelo y metadatos. Aceptar entregas en plazo, agregar y recalcular los controles. Un modelo completo entrenado durante menos épocas puede aceptarse. Una entrega tardía queda descartada aunque el cómputo haya concluido. Con lotes de tamaño $b$ y último lote conservado, $e_i$ épocas completas sobre $m_i$ muestras implican $K_i=e_i\lceil m_i/b\rceil$ pasos y $e_i m_i$ ejemplos procesados contando reutilizaciones. Asignación, ejecución, aceptación y descarte son registros distintos.

La rama **SucFedAvg** inspeccionada el día 20 agrega $w^+=\sum_{i\in A}m_i^{rep}w_i/\sum_{j\in A}m_j^{rep}$, con $A$ el conjunto aceptado y $m_i^{rep}$ el conteo de muestras reportado. Conserva el modelo si falta el mínimo configurable de respuestas. La división por muestras aceptadas no normaliza cada actualización por pasos. La rama se consultó sin fijar commit. Queda por precisar qué conteo se comunica en todos los casos y la granularidad de los parciales. Prox permite soluciones locales parciales. En los ensayos principales se eligió $\mu=0$ en cuatro tareas y $0{,}1$ en CelebA. [Agregación inspeccionada el día 20](https://github.com/jaemin-shin/FedBalancer/blob/main/models/server.py#L414-L447).

**Ejemplo didáctico.** Plazo de 8 s, red de 2 s por cliente, dos épocas previstas y lotes de 10. Los conjuntos ya seleccionados tienen 20, 30 y 20 ejemplos. A tarda 1 s por lote y entrega dos épocas (4 pasos) a los 6 s. B tarda 2 s por lote y entrega una época (3 pasos) a los 8 s. C tarda 5 s por lote y necesitaría 12 s para una época con red. Con devolución al final de épocas completas, mínimo de dos respuestas y la convención didáctica «llegada ≤ plazo», A y B se aceptan. Si comunican modelos escalares $0{,}4$ y $-0{,}2$ y reportan 20 y 30 muestras, se obtiene $(20\cdot0{,}4-30\cdot0{,}2)/50=0{,}04$. C queda fuera del denominador. B pesa más por muestras pese a ejecutar menos pasos.

### Evidencia (§§4.1–4.6)

FLASH utiliza trazas y perfiles de más de 136.000 teléfonos. FEMNIST, CelebA y UCI-HAR usan CNN. Reddit y Shakespeare usan LSTM. Seleccionan 100 clientes en las tres tareas con más de 500 usuarios, diez en Shakespeare y cinco en HAR. Se configuran cinco épocas y lotes de diez, salvo Shakespeare con cien. Comparadores: FedAvg y Prox, plazos $1T$ y $2T$, SmartPC al 80 %, espera a todos y selección de muestras. Tres semillas con media y desviación estándar. El horizonte procede de FedAvg+$1T$ y el umbral de la mejor exactitud entre cuatro variantes de FedAvg.

- Tabla 1, configuración común $(w,lss,dss,p)=(20,0{,}05,0{,}05,1)$, aceleración media hasta objetivo para FEMNIST/CelebA/Reddit/Shakespeare/HAR: **1,57 ± 0,03**, **1,43 ± 0,07**, **4,48 ± 0,23**, **1,20 ± 0,10** y **1,56 ± 0,28**, respectivamente. En Reddit, la comparación es frente a FedAvg+WFA y la exactitud final es **0,146 ± 0,001**. Tabla 2 distingue A (mejor exactitud) y S (mejor aceleración). Tabla 3 muestra sensibilidad, incluido el mejor promedio de Reddit con $p=0{,}75$ frente a 1.
- Fig. 6, selección sobre Prox degrada el resultado mostrado en FEMNIST y el control del plazo añadido lo mejora. En Reddit ambos pasos mejoran el resultado. La secuencia carece de una rama con solo control del plazo. Fig. 7 reporta en FEMNIST aceleraciones de 1,84, 1,19 y 1,31 para combinación con Oort, q-FFL y Structured Updates. OortBalancer limita la selección a un lote.
- Banco Android, UCI-HAR, 21 teléfonos de 13 modelos con Wi-Fi, Flower y TensorFlow Lite. Tabla 5: **1,33 ± 0,08** y exactitud **0,885 ± 0,017**. §4.6 informa 1,34× frente a FedAvg y 1,29× frente a Prox. Fig. 8 separa cómputo y red. La variabilidad relativa media de la comunicación fue 0,59 en banco y 0,40 en simulación.

**Precisión sobre el banco.** El README oficial indica que el servidor espera físicamente a todos los clientes, descarta las respuestas tardías y calcula **elapsed_time** bajo el supuesto de que la ronda termina al vencer el plazo. Las latencias son físicas y el cierre temporal es simulado. El indicador no representa el tiempo de pared íntegro. La revisión fija acredita esa descripción, sin identificar necesariamente el código que produjo las cifras publicadas. [README del banco, «Note»](https://github.com/jaemin-shin/flower-FedBalancer-testbed/blob/4f030684828bed9d6c38a461887f9cdb471c2c85/README.md#note).

La evidencia es empírica. Quedan abiertos el commit del simulador, el coste inicial de perfilado e inferencia, la cadencia y los cruces por semilla. Las garantías de FedProx no se trasladan automáticamente al sistema conjunto.

## 2. ADEL-FL

Asaf Goren, Natalie Lang, Nir Shlezinger y Alejandro Cohen, *Adaptive Deadline and Batch Layered Synchronized Federated Learning*. Clave **gorenAdaptiveDeadlineBatch2026**. PDF local verificado de 13 páginas, arXiv:2505.23973v2, 16/03/2026. [PDF v2](https://arxiv.org/pdf/2505.23973v2).

### Sistema, calendario y agregación (§§II–III)

La ec. (1) minimiza $F(w)=U^{-1}\sum_u F_u(w)$, con conjuntos locales del mismo tamaño. Las ecs. (2)–(3) usan un gradiente sobre un minibatch por cliente desde el modelo común. En B1 el tiempo de retropropagación por capa es exponencial con media $S_{ut}/P_u$ segundos. $P_u$ representa capacidad y $S_{ut}$ ejemplos del minibatch. Las medias pueden variar entre clientes y rondas. B2 reserva $B_u$ segundos de comunicación constantes por cliente. Quedan $T_t^d-B_u$ segundos de cómputo. B3 usa $S_{ut}=\lfloor mP_u(1-B_u/T_t^d)\rfloor$, con $m$ una escala global en segundos.

El problema 1 busca minimizar la distancia cuadrática esperada al óptimo global tras $R$ rondas. El problema 2 usa como sustituto la cota del teorema 1. Una región de confianza busca el calendario y $m$ con $\sum_tT_t^d\le T_{\max}$, plazos no crecientes y $p_t^1<0{,}2$. El servidor planifica una sola vez al inicio. Una implementación debe asegurar ventana positiva y minibatches válidos.

**Algoritmo 1.** Calcular los lotes con B3, difundir el modelo, tomar un lote y retropropagar de salida a entrada hasta el corte efectivo. Transmitir los bloques terminados. Al plazo común, el servidor agrupa por capa los bloques recibidos a tiempo. Si espera a todos sin plazo, la finalización dependería del cliente más lento. Aquí puede aprovecharse parte del gradiente de un cliente, una unidad distinta de un modelo completo entrenado con menos épocas.

Para capa $l$, sea $U_t^l$ el conjunto de contribuyentes y $p_t^l=\Pr(U_t^l=\varnothing)$. La ec. (5) equivale a conservar la capa si el conjunto está vacío y, en otro caso, aplicar

$$
\widetilde w_{t+1}^l=\widetilde w_t^l-
\frac{\eta_t}{1-p_t^l}\frac{\sum_{u\in U_t^l}g_{u,t}^l}{|U_t^l|}.
$$

El factor compensa la ausencia colectiva de la capa. La media condicionada aún puede sobreponderar clientes con distinta probabilidad de entregar. El artículo no precisa empaquetado incremental ni uso de una capa sin terminar.

### Teorema 1, condiciones y límites

A1–A3 requieren fuerte convexidad $\rho_c$, suavidad $\rho_s$, varianza acotada por $\sigma_u^2/S_{ut}$ y segundo momento del gradiente acotado por $G^2$. El enunciado también usa B1–B3, tasas no crecientes con $\eta_t\le2\eta_{t+1}$ y $\eta_1\le 1/(4\rho_s)$, plazos no crecientes y $p_t^1<0{,}2$. La ec. (10) acota el error final por

$$
\Delta_1\prod_{t=1}^R(1-\eta_t\rho_c)
+\sum_{t=1}^R \eta_t^2(B_t+C_t)\prod_{\tau=t+1}^R(1-\eta_\tau\rho_c).
$$
$$
B_t=\frac1{U^2}\sum_u\frac{\sigma_u^2}{mP_u(1-B_u/T_t^d)-1}+6\rho_s\Gamma,\qquad
C_t=\frac{4UG^2}{U-1}\sum_l\frac{1+q_{lt}}{1-5q_{lt}}.
$$

Aquí $\Delta_1$ es el error cuadrático inicial, $\Gamma=F(w_{\rm opt})-U^{-1}\sum_u\min_wF_u(w)$ y $q_{lt}=Q(L+1-l,T_t^d/m)^U$ acota la probabilidad de capa vacía, con $Q$ la gamma incompleta superior regularizada. Aumentar $m$ reduce el término de ruido de muestreo y tiende a elevar el de truncamiento. La expresión requiere $U>1$, $mP_u(1-B_u/T_t^d)>1$ y $q_{lt}<0{,}2$ para denominadores positivos. Verificar solo $p_t^1<0{,}2$ no garantiza esa condición sobre la cota $q_{1t}$.

**Deducción sobre B3 y (A.7).** En el modelo de Poisson del apéndice A, la tasa de capas completables es $\lambda_{ut}=P_u(T_t^d-B_u)/S_{ut}$. Sin suelo se iguala a $T_t^d/m$. Con lotes enteros positivos puede variar por cliente, aunque sigue siendo al menos $T_t^d/m$. Bajo independencia, el producto de probabilidades individuales aún permite acotar la ausencia colectiva. La ec. (A.7) del apéndice B usa uniformidad del conjunto de contribuyentes condicionado a su cardinalidad. La pérdida de simetría por redondeo requiere justificar ese paso o medir el sesgo residual, especialmente si capacidad y datos se asocian. Se revisaron enunciados y pasos relevantes. Sigue abierta la verificación íntegra de las demostraciones. También requiere justificación compatibilizar fuerte convexidad global con segundo momento uniformemente acotado en todo el espacio.

**Ejemplo didáctico.** Tres clientes, tres capas escalares, plazo 5 s, $B_u=1$ s, $m=1$ s y $P=(6,4,2)$. Los lotes son $(4,3,1)$. En una realización A completa capas 3 y 2 en 3 s, B solo la 3 en 3 s y C ninguna antes del corte de 4 s. Con modelo $(1,1,1)$, $\eta=0{,}1$, $g_A^2=3$, $g_A^3=2$, $g_B^3=4$ y probabilidades didácticas $p^2=0{,}10$, $p^3=0{,}05$, resulta $(1,0{,}6667,0{,}6842)$. Las probabilidades del ejemplo son supuestas y no se estiman con una ronda.

### Evidencia (§IV)

- Fig. 2, MNIST con MLP y CNN, unos 50 % de profundidad media con lote de referencia. Se reporta una mejora superior al 20 % del MLP frente a SALF a 180 s. Fig. 3, CIFAR-10 con 30 clientes, Dirichlet 0,5, VGG11/VGG13 y profundidad de referencia cercana al 85 %. El texto destaca 66 % frente a 53 % de exactitud final frente a SALF. Los paneles c–d corresponden a VGG13 según sus rótulos, pese a la leyenda repetida.
- Comparadores: FedAvg con espera, FedAvg con descarte, SALF con plazo y lote fijos y HeteroFL con submodelos. Fig. 4 usa regularización, tasa constante y casos con 3 o 5 iteraciones locales. Constituye evidencia empírica fuera de la configuración principal de un paso.
- Tabla II, **IID**, CIFAR-10/VGG11. A 1.200 s, exactitud de test 61/36/14/30 % para ADEL-FL/SALF/Drop-Stragglers/FedAvg. A 2.400 s, 69/66/20/63 %. Es calidad a presupuesto fijo. Las curvas permiten aproximar cruces. Faltan trazas por semilla, cadencia, dispersión y conciliación de tiempo y rondas para el comparador que espera a todos.
- Se usó un servidor Linux con NVIDIA A30 y latencias de capa muestreadas para emular clientes. El reloj no acredita duración distribuida física extremo a extremo. Quedan pendientes los costes de pasada hacia delante, planificación, descarga, agregación y evaluación.

Para reproducir hay que definir redondeo, estimación de $p_t^l$, tratamiento de capas y temporización. Parece abordable ensayar el mecanismo con MLP o CNN pequeña y clientes secuenciales en Ryzen 3 3100 y 16 GB. Enmascarar gradientes después de retropropagar por completo solo comprueba agregación. Medir ahorro de cómputo requiere detener de hecho la retropropagación. La factibilidad CPU queda pendiente.

## 3. Comparación, relojes y controles

| Método | Unidad de trabajo y regla de aceptación o agregación |
|---|---|
| FedAvg | Trabajo local configurado y promedio de modelos por muestras. Los pasos desiguales pueden cambiar el desplazamiento que aporta cada cliente. |
| FedProx | Penalización respecto al modelo global y soluciones locales de precisión variable. Aceptar parciales y regularizar son mecanismos separables. |
| FedNova | Normalización de actualizaciones por trabajo efectivo del solver y escala global separada. |
| Zeng | Predicción por época, selección de épocas enteras dentro de una ventana y uso de FedNova. |
| FedaGrac | Calibración de direcciones durante los pasos, referencias auxiliares y media de modelos. |
| FedBalancer | Selección por pérdida, plazo adaptado según metadatos y modelos de clientes que entregan a tiempo, incluso con menos épocas. |
| ADEL-FL | Calendario inicial, lotes individuales y aceptación y agregación separadas por capa. |

| Reloj | Costes incluidos | Costes pendientes de acreditar | Calidad a presupuesto fijo y tiempo hasta calidad |
|---|---|---|---|
| Zeng, perfiles físicos y predicción | Entrenamiento por capa en GPU. Estimación compuesta por lote y época. | Error por época, transferencia a CPU, red y espera federadas. | RMSE y MAPE. Sin evaluación federada integral hasta calidad. |
| FedaGrac, pared física en MPI con heterogeneidad emulada | Código inspeccionado: cómputo, red, esperas, agregación y tests previos. | Desglose y correspondencia del código con las figuras. | Fig. 5, exactitud frente a segundos. Tabla VI, primer cruce en rondas. |
| FedBalancer FLASH, virtual con trazas | Selección y fase paralela de cómputo y comunicación acotada por plazo en la rama revisada. | Imputación de perfilado e inferencia inicial. Sin cargo independiente de agregación en esa rama. | Exactitud final a horizonte común y aceleración hasta un objetivo derivado de FedAvg. |
| FedBalancer Android, híbrido | Latencias físicas. Espera física hasta todas las respuestas y descarte de tardías. Reloj analítico que supone cierre al plazo. | Tiempo de pared íntegro hasta calidad, incluida la espera posterior al plazo. | Tabla 5 y §4.6, exactitud final y aceleración con cierre simulado. |
| ADEL-FL, modelado con latencias emuladas | Cómputo por capa muestreado, reserva de comunicación y presupuesto de plazos. | Coste extremo a extremo, planificación, pasada hacia delante, descarga, agregación y evaluación. | Tabla II, test a presupuesto fijo. Cruces aproximables en curvas. |

La espera real se mide mientras el servidor sigue bloqueado. La duración modelada depende de la política virtual de cierre. La latencia paralela sigue el camino crítico y el cómputo acumulado suma tiempos activos de clientes. El tiempo secuencial incluye toda la ejecución en nuestro PC. Si tres clientes computan 2, 4 y 7 s, suman 13 segundos-cliente y el cierre paralelo sin red tarda 7 s al esperar a todos. Una política virtual puede cerrar a los 5 s.

**Propuestas conceptuales.** Emparejar particiones, semillas, clientes, inicialización, redes y perfiles, y permutar capacidad respecto a distribución de datos. Para aislar la agregación, fijar asignación y política de aceptación. Para comparar políticas completas, registrar trabajo asignado, ejecutado, aprovechado y descartado, incluidos pasos, ejemplos procesados y bloques cuando corresponda. Registrar bytes intentados, enviados y aceptados y distinguir cancelación de descarte. Declarar reloj, carga de la espera y coste posterior al límite. Comparar calidad a presupuesto común y primer cruce de un umbral prefijado con igual cadencia. Informar fracción de cruces y censurar al horizonte los casos sin cruce. Emparejar el presupuesto de ajuste. El protocolo permanece pendiente.

## 4. Solucionario asistido

1. **¿Qué es un straggler?** Un cliente cuya finalización retrasa una ronda o supera su plazo por cómputo, disponibilidad o comunicación.
2. **¿Para qué sirve el plazo?** Limita cuánto espera el servidor y define las contribuciones elegibles. Puede afectar qué datos llegan al modelo.
3. **¿Cómo combina FedBalancer muestras y plazo?** Prioriza localmente ejemplos de pérdida alta cuando el conjunto completo no cabe y el servidor reajusta umbral y plazo usando metadatos y perfiles.
4. **¿Qué mide DDL-E?** El número previsto de clientes que completan dentro del plazo dividido por la duración candidata.
5. **¿Equivale a minimizar tiempo hasta calidad?** El número de clientes útiles por segundo no informa por sí solo de qué datos, trabajo ni calidad aportan.
6. **¿Qué constituye un parcial en ADEL-FL?** Los bloques completos del gradiente de un minibatch obtenidos al retropropagar desde la salida hasta el corte.
7. **¿Qué pasa con una capa vacía?** Conserva los parámetros de la ronda anterior.
8. **¿Qué corrige $1/(1-p_t^l)$?** La ausencia colectiva de la capa. Con llegadas no uniformes, queda por estudiar la ponderación de clientes.
9. **¿Por qué importa el suelo de B3?** Puede producir distintas tasas de finalización pese a la igualación continua, afectando la simetría usada en (A.7).
10. **¿Cómo se comparan los relojes?** Identificando qué eventos los hacen avanzar y qué costes incluyen, con el mismo horizonte y umbral dentro de cada comparación.

Son respuestas de referencia asistidas. La autoevaluación personal sigue sin realizarse y no hay calificación individual.

## 5. Continuidad

Quedan pendientes las decisiones de reproducción, la factibilidad, la contribución, el protocolo y la respuesta del tutor. Según la p. 10 del plan v2.1, el día 24 está dedicado a revisar variantes de normalización y buscar antecedentes de propuestas simples. Cualquier afirmación de originalidad requiere evidencia. Estas tareas quedan preparadas, sin iniciarse.
