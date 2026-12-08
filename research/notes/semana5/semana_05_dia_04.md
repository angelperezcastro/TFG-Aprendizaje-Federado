# Semana 5, día 4 — Normalización, muestreo y contribuciones incompletas

- **Jornada 24 del TFG.** Fecha real 08/12/2026. Fecha planificada 24/12/2026. Adelanto de 16 días.
- **Objetivos.** Revisar variantes de normalización y contrastar ideas simples con antecedentes verificables.
- **Estado.** Estudios asistidos con auditoría **APTO CON PENDIENTES DOCUMENTADOS** tras corregir tres incidencias menores. 24 de 121 jornadas cerradas documentalmente (19,83 %). Día 24 realizado el 08/12/2026, planificado para el 24/12/2026, con 16 días de adelanto. Protocolo y contribución pendientes. Autoevaluación personal sin realizar.
- **Continuidad.** [FedNova](../semana4/semana_04_dia_04.md), [cribado del día 21](semana_05_dia_01.md), [Zeng y FedaGrac](semana_05_dia_02.md), [FedBalancer y ADEL-FL](semana_05_dia_03.md). Claves en la [matriz](../../papers/literature-matrix.csv) y el [BibTeX](../../../references/references.bib). Los ejemplos y las equivalencias de A–D son deducciones didácticas propias.

## 1. FedACS: muestrear para corregir la influencia esperada

Shudi Weng, Chao Ren, Ming Xiao y Mikael Skoglund. PDF local de 26 páginas, arXiv:2505.11304v4, 09/10/2026. Título de portada *Heterogeneity-aware Client Sampling: A Unified Solution for Consistent Federated Learning*. La clave **wengHeterogeneityAwareClientSampling2026** sigue el título de la ficha. [PDF v4](https://arxiv.org/pdf/2505.11304v4).

**Sistema (§II y §IV-A, ecs. 1–8).** El objetivo es $F(x)=\sum_i\omega_i F_i(x)$, con pesos por muestras normalmente. Sea $a_i$ el vector de acumulación del solver, $s_i=\|a_i\|_1$ y $d_i=G_i a_i/s_i$ la dirección normalizada de su trayectoria. El desplazamiento es $-\eta s_i d_i$. En SGD simple con tasa constante, $s_i$ es el número de pasos. Los $K$ sorteos son independientes con reemplazo, $p_i$ es la probabilidad por sorteo, $1-(1-p_i)^K$ la probabilidad de inclusión y $Kp_i$ la multiplicidad esperada. Con probabilidad de entrega $e_i=1-q_i$ y denominador fijo $K$, se obtiene

$$
\mathbb E[\Delta x]=-\eta\sum_i p_i e_i s_i\mathbb E[d_i],
\quad \Omega_i=\frac{p_i e_i s_i}{\sum_jp_je_js_j},
\quad \text{escala}=\eta\sum_jp_je_js_j.
$$

La factorización requiere que la entrega no cambie la dirección media condicionada y que los factores usados sean válidos para la ronda. Los $F_i$ modelan heterogeneidad de datos, $s_i$ trabajo del solver y $e_i$ comunicación. Igualar los pesos de las trayectorias no elimina la deriva local.

**Regla (§VI, ecs. 25–27).** Sea $c_i=e_is_i$. Imponer $\Omega_i=\omega_i$ da $p_i c_i=\omega_i H$, $H=\sum_jp_jc_j$. Al normalizar,

$$
p_i=\frac{\omega_i/c_i}{\sum_j\omega_j/c_j},\qquad H=\left(\sum_j\omega_j/c_j\right)^{-1}.
$$

La ec. (26) recupera la condición reconstruida desde (7). La ec. (25) impresa no sitúa $\omega_i$ fuera de la suma común. La escala $\eta H$ de (27) es armónica ponderada. La expresión aritmética de la observación 4 corresponde a $p=\omega$. El artículo supone conocido el solver y propone obtener $q_i$ con un modelo de comunicación o Monte Carlo. No demuestra calibración de esas probabilidades bajo un plazo que determina también el trabajo. En ese caso importa $\mathbb E[Z_i s_i d_i]$.

Contar una sola vez cada identidad seleccionada cambia los pesos esperados. Reutilizar un desplazamiento con su multiplicidad puede conservar la media y cambiar la varianza. Sin reemplazo, usar marginales $\pi_i$ exige $\pi_i\le1$ y $\sum_i\pi_i=K$. Si $\omega_i>0$ y $e_i s_i=0$, ningún sorteo recupera esa contribución en la ronda. Una ronda sin entregas conserva el modelo con el denominador fijo de (3).

**Ejemplo.** Con $\omega=(1/2,1/3,1/6)$, pasos $(1,2,4)$, entregas $(1,1/2,1/2)$ y direcciones $(1,-1,-1)$, la media objetivo es 0. FedAvg con $p=\omega$ induce pesos relativos $(3/7,2/7,2/7)$ y desplazamiento $+\eta/6$. Aplicar solo normalización por pasos con ese muestreo y fallos induce $(2/3,2/9,1/9)$ y desplazamiento $-\eta\tau_{\rm eff}/4$. FedACS elige $(6/11,4/11,1/11)$, recupera $\omega$, escala $12\eta/11$ y desplazamiento cero. FedNova con todas las entregas también da cero. La coincidencia general en esperanza requiere igualar dirección, pesos y escala, además de los supuestos de entrega.

**Garantías.** T1–T2 distinguen estacionariedad del sustituto y error respecto a $F$, con un término de divergencia entre $\omega$ y $\Omega$. T4, ec. (28), acota la media de $\mathbb E\|\nabla F\|^2$ con términos de orden $1/(R\eta)$ y $\eta$. Con $\eta\propto R^{-1/2}$ y constantes controladas se obtiene el orden anunciado. Supone gradientes insesgados, varianza acotada, suavidad, pérdida inferiormente acotada y disimilitud $(\beta,\kappa)$. En el apéndice K queda por justificar el telescopado de (60) con escalas variables y la desaparición de $T_{\rm eff}^{(r)}$ al definir $C_r$ en (61). Alcance de estacionariedad no convexa. Se contrastaron enunciados y pasos concretos, sin verificación íntegra de las pruebas.

**Evidencia (§VII, fig. 5, tablas I–IV).** CNN, 20 clientes y fracción nominal 0,3. Grupos de 1–10 y 20–30 pasos, con fallos 0,4–0,5 y 0–0,1. MNIST con una clase por cliente y CIFAR-10/CINIC-10 con Dirichlet 0,1 en el caso principal. Comparadores FedAvg, c-a-FedAvg, FedVarp, FedNova, FedAU, OS y FOCUS. §VII-C declara igualar la escala efectiva salvo FOCUS, ajustado aparte. Tablas III–IV varían particiones y fracciones.

| Tabla II, umbrales MNIST/CIFAR-10/CINIC-10 | Rondas a 70/40/35 % | Segundos de cómputo acumulado |
|---|---|---|
| FedACS | 68/100/55 | 3548,6/6928,9/11452,3 |
| FedNova | 99/161/100 | 6043,4/13314,8/21802,2 |
| OS | 72/80/65 | 4391,9/5095,3/14248,9 |

OS supera a FedACS en ambos indicadores de CIFAR-10. Los guiones de FedAU y FOCUS representan falta de cruce dentro del horizonte. En MNIST los absolutos de FedAvg y c-a-FedAvg dan razones aproximadas 1,54× y 1,38×, distintas de las impresas. La fórmula publicada de reducción usa FedACS de denominador y expresa el exceso del comparador. El reloj declarado es cómputo acumulado. Quedan abiertas la contabilización de fallos, red y espera, y la trazabilidad por semilla. No equivale al tiempo de pared de la federación.

## 2. FedLGA: reconstrucción del desplazamiento incompleto

Xingyu Li, Zhe Qu, Bo Tang y Zhuo Lu. PDF local de 25 páginas, arXiv:2112.11989v2, 28/03/2022, con *Towards* en portada. La clave **liFedLGASystemHeterogeneityFederated2024** corresponde al artículo IEEE con *Toward*. [Preprint v2](https://arxiv.org/pdf/2112.11989v2) · [DOI editorial](https://doi.org/10.1109/TCYB.2023.3247365).

**Objetivo y unidades (§II).** $f(w)=N^{-1}\sum_iF_i(w)$, con pesos uniformes y objetivos no convexos. La meta común es $E$ y el trabajo de cada cliente $E_i$. Aunque el texto usa épocas, el algoritmo 1 y la ec. (2) suman un gradiente de minibatch por índice. Se adopta el signo del algoritmo 1, $\Delta_i=w_{i,E_i}-w_t$, porque (7) suma el desplazamiento. La tabla I y §II-B imprimen el signo contrario.

**Dos aproximaciones (§III, ecs. 4–7).** Taylor motiva una corrección de curvatura por la distancia entre el modelo parcial y el modelo contrafactual completo. Se sustituye este último por $\widehat w_E=w_t+|\mathcal K_2|^{-1}\sum_{j\in\mathcal K_2}\Delta_j$, media de quienes completan. El Hessiano local se sustituye por $g_ig_i^\top$, con $g_i=\nabla F_i(w_{i,E_i})$, motivado por Fisher. Un producto exterior de rango uno y semidefinido positivo puede diferir en signo y rango del Hessiano real. El servidor aplica

$$
\widehat\Delta_i=\Delta_i+g_i[g_i^\top(\widehat w_E-w_{i,E_i})],
\qquad
w_{t+1}=w_t+\frac{\eta_g}{K}
\left(\sum_{i\in\mathcal K_1}\widehat\Delta_i+\sum_{j\in\mathcal K_2}\Delta_j\right).
$$

**Algoritmos 1–2.** El cliente ejecuta $E_i$ pasos y devuelve $(\Delta_i,\tau_i)$, con $\tau_i=E-E_i+1$. El servidor separa completos ($\tau_i=1$) e incompletos, calcula la referencia, corrige los parciales y agrega. Puede reconstruir $w_{i,E_i}$ desde el desplazamiento. El mensaje escrito carece del gradiente local que pide la ec. (6). Calcularlo al final, enviar el último gradiente o sustituirlo por una función de $\Delta_i$ serían decisiones distintas. Aplicar el producto exterior implícito cuesta $O(d)$ por cliente corregido con gradiente disponible. Materializarlo cuesta $O(d^2)$. Enviar ese vector añadiría $d$ componentes además del escalar. La corrección puede cambiar dirección y magnitud.

Cliente completo entrega sin corrección y contribuye a la referencia. Incompleto válido aporta su aproximación. Cero pasos queda fuera del supuesto operativo, y un cliente ausente carece de actualización para corregir. Sin completos la referencia divide por cero, incluso si un comentario de tasas considera $\rho=1$. La teoría parcial usa sorteos independientes con reemplazo. Duplicados y fallos requieren una convención. Con todos completos y $\eta_g=1$ se recupera el promedio uniforme.

**Ejemplo.** $F_i(w)=(w-a_i)^2/2$, $a=(-1,2,1)$, inicio 0, $\eta_l=1/2$, pasos $(2,2,1)$, $E=2$ y pesos $1/3$. Se observan $(-3/4,3/2,1/2)$. FedAvg da $5/12$. FedNova promedia $(-3/8,3/4,1/2)$ y escala por $5/3$, dando $35/72$. Con acceso didáctico a $g_3=-1/2$, FedLGA usa referencia $3/8$, resta $1/32$ al tercer desplazamiento y da $13/32$ con $\eta_g=1$. La media con trabajo completo sería $1/2$. En este caso la corrección del tercero va en sentido contrario al paso faltante.

**Garantías (§IV).** T1–T2 acotan la mejor norma cuadrática esperada del gradiente, bajo ruido insesgado, varianzas cotadas, resto de Taylor acotado, límites sobre $\tau_i$ y tasas. Los corolarios publican $O((1+\rho)/\sqrt{ENT}+1/T)$ en completa y $O((1+\rho)\sqrt E/\sqrt{TK}+1/T)$ en parcial. La ec. (8) escribe $\nabla F_i(v)-\nabla f(u)$ donde la prosa describe suavidad local. Con $u=v$, la expresión literal exige coincidencia de gradientes. Queda por resolver al aplicar las garantías. La lectura no verifica las pruebas completas.

**Evidencia (§V, figs. 2–8, tablas III–V).** Fashion-MNIST/MLP de 400 unidades, CIFAR-10 y CIFAR-100/ResNet. Particiones non-IID de 2/2/20 clases por cliente. Por defecto $N=50$, $K=10$, $E=5$, lote 10, $\rho=0{,}5$ y $\tau_{\max}=E-1$. El rango de generación descrito incluye $\tau_i=1$, que significa completo. Falta precisar cómo se mantiene la fracción de incompletos. Comparadores FedAvg, FedProx, FedNova, SCAFFOLD y FedDyn. Fig. 4b reporta 64,44 % de mejor exactitud en CIFAR-10. Fig. 5 informa 52 frente a 104 rondas de FedAvg en Fashion-MNIST con $E=8$. Tabla V, CIFAR-10, 220 frente a 109 rondas con $\tau_{\max}=0{,}8E$ y $0{,}2E$. El comentario sobre mayor varianza para un $\tau_{\max}$ menor no explica directamente esa tendencia.

| Tabla IV, umbrales 65/55/40 % | Tiempo total en s | Segundos por ronda |
|---|---|---|
| FedLGA | 565,8/2668,6/1711,0 | 9,4/12,1/11,8 |
| FedNova | 910,0/3640,6/3120,4 | 9,1/10,9/11,6 |

Reloj físico del programa que simula federación en una sola GTX 1080 Ti con PyTorch. El menor total coexiste con mayor coste por ronda frente a FedNova. Quedan sin acreditar latencia distribuida con red y espera reales, semillas y desglose temporal.

## 3. FedShuffleGen y formulaciones A–F

FedShuffle, Horváth, Sanjabi, Xiao, Richtárik y Rabbat, arXiv:2204.13169v3, PDF marcado TMLR 09/2022. [PDF, §§4.2–4.3, algoritmo 4, apéndices E y F.1](https://arxiv.org/pdf/2204.13169v3).

En el algoritmo 4, $s_i=E_i|D_i|$, tasa local $\eta_l/c_i$, reordenación por época y peso de servidor $\widetilde w_i/q_i^S$ con escala $\eta_g$. Se usa el desplazamiento firmado y se suma al modelo. Las líneas 14 y 17 imprimen incompatible el signo de la resta. La ec. (31) induce

$$
b_i=\mathbb E_S[\mathbf 1\{i\in S\}/q_i^S],
\quad
\widehat w_i=\frac{\widetilde w_i b_i s_i/c_i}{\sum_j\widetilde w_j b_j s_j/c_j}.
$$

Con $c_i=C$ común, FedAvg usa peso por muestras normalizado entre participantes y FedNova normaliza por trabajo y aplica su escala. FedShuffle conserva el objetivo mediante $c_i=s_i$ e inclusión compensada con $q_i^S=\pi_i$ y $\widetilde w_i=\omega_i$. Cambiar $c_i$ modifica la trayectoria. El teorema E.1 trata $\widehat f$ bajo supuestos 3.2–3.4, reordenación, $c_i\ge E_i|D_i|$ y restricciones de tasas constantes. Representar una actualización no extiende por sí solo esa cota a SGD con reemplazo ni a objetivos por ronda cambiantes.

**Parametrización propia de A y B.** Mantener $c_i=C\ge\max_i s_i$, la tasa efectiva, orden local y punto inicial por ronda. Con participación completa, $s_i>0$ y $\widetilde w_i=\omega_i$:

- **A:** $\Delta_\lambda=(1-\lambda)\Delta_{\rm Avg}+\lambda\Delta_{\rm Nova}$. Elegir $\eta_g=1$ y $q_i^S=[(1-\lambda)+\lambda\tau_{\rm eff}/s_i]^{-1}$, con $\tau_{\rm eff}=\sum_i\omega_i s_i$ para SGD simple.
- **B:** $\Delta_\alpha=\gamma\sum_i\omega_i\delta_i/s_i^\alpha$. Elegir $q_i^S=s_i^\alpha$ y $\eta_g=\gamma$ independiente. No es en general la misma familia que A.
- Con participación completa, trabajo positivo y trayectorias locales fijadas, la ec. (31) da pesos del objetivo sustituto proporcionales a $\omega_i[(1-\lambda)s_i+\lambda\tau_{\rm eff}]$ y $\omega_i s_i^{1-\alpha}$, respectivamente. Con pasos desiguales las variantes intermedias pueden cambiar el objetivo. La varianza depende también de covarianzas, escala y selección.

**Evidencia publicada.** §4.3 y figura 4, apéndice F.1, evalúan tasa local FedShuffle y ponderación tipo FedNova frente a FedShuffle y FedNovaRR. Participación completa, cuadrática (36), una época prevista y distancia al óptimo por rondas. F.1 afirma que cada cliente omite la última iteración, pero la partición tiene un cliente con un solo ejemplo. Queda por aclarar el cero pasos. El artículo formula ese híbrido, no un barrido de A, B o C ni un factorial temporal F. Las parametrizaciones de A y B son expresables, no pruebas empíricas publicadas. Una parametrización fija puede analizarse con E.1 si cumple sus hipótesis.

| Idea | Antecedentes, alcance y prioridad provisional |
|---|---|
| A, mezcla lineal | Extremos FedAvg/FedNova en FedShuffleGen. Mantener como comparador de sensibilidad. |
| B, potencia | FedNova es extremo normalizado. FedLin ajusta tasa local inversa al trabajo, con otra trayectoria. Mantener como familia de sensibilidad. |
| C, adaptación | $\alpha_r=h(\mathrm{CV}(s_r))$ es escribible por ronda con el divisor de B. El objetivo sustituto puede variar y la garantía fija no justifica la regla. FedCompass adapta asignación, no acredita esa regla. Priorizar contrastes. |
| D, normalización parcial y muestreo | $p_i\propto\omega_i/[e_i s_i^{1-\alpha}]$ cancela el factor esperado bajo el modelo FedACS. $\alpha=0$ coincide con (26). Usar multiplicidades y denominador fijo. Una ley de entrega dependiente del trabajo exige análisis adicional. Alternativa. |
| E, robustez temporal | Deducción propia con separabilidad y soporte positivo. Si la selección usa $\widehat e_i,\widehat s_i$ y el agregado normaliza con el trabajo observado $s_i$, el factor residual es $r_i=(e_i/\widehat e_i)(s_i/\widehat s_i)^{1-\alpha}$. Si también se normaliza con $\widehat s_i$, resulta $r_i=(e_i/\widehat e_i)(s_i/\widehat s_i)$. En ambos casos los pesos relativos finales son $\omega_i r_i/\sum_j\omega_j r_j$. Zeng mide error del predictor, FedAU estima participación y Luo optimiza muestreo con costes estimados. Falta aislar sensibilidad conjunta. Priorizar. |
| F, factorial | Contrastar asignación fija/adaptativa × agregación convencional/normalizada con trazas emparejadas. La interacción es diferencia de diferencias a escala y métrica fijadas. Zeng publica la combinación, y FedShuffle compara variantes con igual trabajo total en FedAvgMean. Fig. 4 no cruza políticas temporales. Priorizar. |

**Por qué el CV no basta.** Dos clientes con pesos iguales y $s=(1,3)$ tienen media 2 y CV poblacional 0,5 en los dos casos siguientes. Para comparar direcciones a igual escala, dividir el promedio ponderado por su masa total. Con $d=(1,1)$, tanto la media por trabajo como la normalizada valen 1. Con $d=(1,-1)$, la primera vale $(1-3)/4=-1/2$ y la segunda vale 0. En B la dirección del segundo caso es $(1-3^{1-\alpha})/(1+3^{1-\alpha})$. Igual dispersión de pasos admite cambios de dirección muy distintos. Conviene estudiar desacuerdo, correlación trabajo–datos, sesgo y varianza en lugar de tratar el CV como justificación suficiente.

## 4. Comparación de mecanismos

| Trabajo técnico o marco | Variable modificada y regla de agregado |
|---|---|
| FedAvg | Trabajo local configurado, promedio de desplazamientos por muestras. Los pasos pueden inducir pesos efectivos distintos. |
| FedProx | Penalización respecto al modelo común y admisión de soluciones parciales. La proximalidad cambia trayectorias. |
| FedNova | Normalización por coeficiente del solver, pesos estadísticos y escala global separados. |
| Zeng | Ventana y predictor por época para asignar épocas enteras, con FedNova en servidor. |
| FedaGrac | Calibra cada paso con referencias auxiliares y promedia modelos. |
| FedBalancer | Filtra muestras, adapta plazos y agrega modelos entregados, incluso tras menos épocas. |
| ADEL-FL | Planifica plazos y lotes. Agrega bloques de gradiente a tiempo con corrección por capa vacía. |
| FedACS | Ajusta el muestreo según peso objetivo, entrega y trabajo efectivo. |
| FedLGA | Aproxima la contribución incompleta en servidor mediante una referencia y curvatura de rango uno. |
| FedShuffleGen | Marco de tasas locales y globales, pesos, divisores y muestreo con reordenación local. |

## 5. Trazabilidad de búsqueda y biblioteca

Búsqueda del **08/12/2026**. OpenAlex consultó título, resumen y palabras clave por relevancia. Para arXiv MCP se solicitaron las categorías cs.LG, stat.ML y cs.DC, orden por relevancia y hasta ocho resultados. En OpenAlex también se solicitaron hasta ocho resultados. Sin filtro temporal ni de acceso abierto. Citas ordenadas por número de citas. La ronda inicial tuvo 12 consultas:

1. OpenAlex: “FedAvg FedNova interpolation aggregation”.
2. OpenAlex: “federated learning partial normalization heterogeneous local steps power normalization model updates”.
3. OpenAlex: “adaptive normalization local computation heterogeneity objective inconsistency bias variance federated optimization”.
4. OpenAlex: “solver-dependent client sampling normalized aggregation deadline-dependent participation correction”.
5. OpenAlex: “robust deadline prediction federated learning time allocation normalization”.
6. arXiv: abs:"federated learning" AND (abs:FedNova OR abs:"objective inconsistency") AND (abs:interpolation OR abs:normalization OR abs:normalisation).
7. arXiv: abs:"federated learning" AND (abs:"local steps" OR abs:"local computation") AND (abs:"power normalization" OR abs:"adaptive aggregation" OR abs:"heterogeneous local steps").
8. arXiv: abs:"federated learning" AND (abs:"client availability" OR abs:"client sampling") AND (abs:"unbiased" OR abs:"deadline").
9. OpenAlex: citantes de FedNova, 2007.07481, W3194243671.
10. OpenAlex: referencias de FedACS, 2505.11304, W4417094049.
11. OpenAlex: citantes de FedLGA, DOI 10.1109/TCYB.2023.3247365, W4323644292.
12. OpenAlex: citantes de 2204.13170, W4312680444, que resolvió AdaBest por error. Se corrigió consultando citantes de FedShuffle **2204.13169**, W4225164702.

Las consultas 1–5 devolvieron cero. Las tres consultas de arXiv quedaron sin resultados verificables: la 6 produjo HTTP 429 y las 7–8 agotaron la espera. Se ampliaron A–D con “federated learning "FedNova" interpolation "local steps" normalization power exponent aggregation objective inconsistency”, “federated learning "FedNova" "normalization" adaptive aggregation heterogeneous local steps partial normalization coefficient” y “federated learning biased participation availability importance weighting solver dependent client sampling FedAU FedAWE FedACS joint optimization”. Dos búsquedas de verificación usaron “"Tackling System and Statistical Heterogeneity" "Adaptive Client Sampling" Luo algorithm arxiv” y “federated learning unknown participation probabilities FedAU arxiv Wang Ji availability algorithm”. Las ausencias y fallos no acreditan originalidad.

| Entrada exportada | Adjunto local y observación |
|---|---|
| **horvathFedShuffleRecipesBetter2022** | 44 páginas, 2204.13169v3, 27/09/2022, marcado TMLR. BibTeX registra arXiv sin sufijo. |
| **luoTacklingSystemStatistical2022** | 10 páginas, 2112.11256v1, 21/12/2021. BibTeX corresponde a INFOCOM 2022, DOI 10.1109/INFOCOM48880.2022.9796935. Algoritmos 1–2 y P3–P4 combinan estimaciones de tiempo y varianza para muestrear. [PDF editorial consultado en la búsqueda](https://shiqiang.wang/papers/BL_INFOCOM2022.pdf). |
| **wangLightweightMethodTackling2024** | 40 páginas, 2306.03401v3, 15/04/2024, marcado ICLR 2024. BibTeX registra arXiv sin sufijo. §3 estima pesos de participación por historial. [Código](https://github.com/IBM/fedau). |
| **mitraLinearConvergenceFederated2021** | 14 páginas, PDF NeurIPS 2021. BibTeX corresponde a actas. La revisión web usó arXiv:2102.07053v2. Algoritmo 1 y §4.2 ajustan tasa inversa a pasos y corrigen gradientes. |

FedCompass permanece como antecedente secundario fuera de la matriz. Ficha 2309.14675v2 y repositorio identificados. La búsqueda no pudo abrir el texto para verificar la regla del planificador.

## 6. Continuidad y factibilidad

Tres líneas candidatas, sin selección definitiva: **normalización adaptativa** con control por desacuerdo y dispersión, **corrección conjunta mediante muestreo** como alternativa con soporte positivo, y **robustez temporal con evaluación factorial** frente a errores de predicción y entrega. A y B son comparadores de sensibilidad. Primero cabe comprobar álgebra y casos límite con cuadráticas y después estimar costes con un modelo pequeño en el Ryzen 3 3100 y 16 GB. El coste de perfiles, gradientes auxiliares, red, simulación y ejecución secuencial debe registrarse por separado. La factibilidad y reproducción experimentales siguen pendientes.

El plan v2.1, p. 10, reserva el día 25 para cerrar la matriz con referencias verificadas, redactar dos a tres páginas de estado del arte y elaborar preguntas para el tutor. Se registran las tareas previstas. Continúan pendientes la respuesta del tutor, la autoevaluación personal, el protocolo, la contribución y las comprobaciones científicas descritas.
