# Semana 5, día 2 — Trabajo local desigual: asignar épocas o calibrar pasos

- **Jornada 22 del TFG.** Fecha planificada 22/12/2026. Fecha real 08/12/2026.
- **Objetivos del plan v2.1, p. 10.** Leer dos antecedentes, extraer fórmulas, garantías y resultados, y separar cómputo desigual de datos non-IID.
- **Estado.** Estudios técnicos asistidos revisados y aceptados para documentación. Auditoría final **APTO CON PENDIENTES DOCUMENTADOS** tras resolver una incidencia importante y tres menores. 22 de 121 jornadas cerradas documentalmente (18,18 %). Fecha real 08/12/2026, planificada 22/12/2026, con 14 días de adelanto. Autoevaluación personal sin realizar.
- **Trazabilidad.** La [selección del día 21](semana_05_dia_01.md) conserva la evidencia disponible entonces. Las claves de esta nota corresponden a la [biblioteca](../../../references/references.bib) y a la [matriz](../../papers/literature-matrix.csv). Los ejemplos son cálculos didácticos propios; los resultados empíricos citados son de los autores.

## 1. Zeng: predecir el coste y asignar épocas

Yan Zeng, Xin Wang, Junfeng Yuan, Jilin Zhang y Jian Wan (2022), *Local Epochs Inefficiency Caused by Device Heterogeneity in Federated Learning*, Wireless Communications and Mobile Computing, artículo 6887040. PDF editorial local verificado en Zotero. Clave `zengLocalEpochsInefficiency2022`. [Artículo y algoritmos](https://doi.org/10.1155/2022/6887040).

**Predictor.** Las ecs. (2)–(7) descomponen la duración en épocas × lotes por época × tiempo por lote. El coste del lote incluye propagación hacia delante de los ejemplos y propagación hacia atrás, desglosadas por capas. Es un modelo de coste; la concurrencia física dentro de una GPU exige calibración. El predictor neuronal toma características estandarizadas de capa, lote, optimizador y, en el conjunto apilado, hardware. Una capa de pesos dependientes de la entrada permite asociar pesos a características y predecir tiempo. Se entrena por error cuadrático (figs. 1–2, tabla 2). El modelo de pesos ordena las variables. Para evaluar la selección se reentrena el predictor base con las características reducidas (baseline_small). Se suman los costes estimados de las capas para obtener el coste de un lote y se acumulan los lotes para estimar la época. El RMSE en perfiles de capa no acredita el error de una época completa.

**Selección.** Las ecs. (8)–(11) resumen el rango por observación, su media y la variabilidad de rangos entre observaciones de cada conjunto. La ec. (11) conserva una característica con desviación media del rango superior a s **o** rango medio inferior a r. Umbrales empíricos (s,r): (1,55; 8) convolución y (2; 8) densa. El algoritmo 1, línea 9, imprime en cambio una conjunción entre rango medio > s y desviación media < r. Para *padding*, las tablas 8 y 10 dan 1,5686 y 13,9195 respectivamente: el primer umbral de la ec. (11) lo retendría, pero §4.3 lo descarta. El texto también enumera channels_in en grupos incompatibles. Una réplica debe identificar la regla realmente ejecutada.

**Una ronda del algoritmo 2 (§3.4), en notación del proyecto.**

1. El servidor selecciona aleatoriamente un subconjunto de clientes y distribuye el mismo modelo x. Sea W la ventana y sea T̂ᵢ el tiempo predicho para **una época**.
2. Cada participante extrae características y estima T̂ᵢ. **Línea 16:** Eᵢ = ⌊W/T̂ᵢ⌋. Ejecuta SGD local durante esas épocas y registra los pasos efectivos Kᵢ.
3. Para SGD simple con tasa η y Kᵢ > 0, la reconstrucción FedNova usa dᵢ = (x − xᵢ)/(ηKᵢ), la media de los gradientes de la trayectoria. El servidor aplica **ec. (12)**: x⁺ = x − ητ_eff Σᵢ pᵢdᵢ. La escala global y los pesos estadísticos son elecciones distintas. La referencia a la ec. (11) en la prosa sobre la escala remite a una ecuación de selección de variables.
4. En participación completa se puede usar pᵢ=nᵢ/Σⱼnⱼ y τ_eff=ΣᵢpᵢKᵢ. En participación parcial hay que especificar el denominador de nᵢ/n y la escala sobre participantes, así como el redondeo del número seleccionado. La línea 13 describe ambiguamente el número de lotes y la 20 deja ambigua la agrupación de 1/Eᵢ y Nᵢ. La reconstrucción anterior explicita convenciones coherentes para SGD; no acredita el código ejecutado por Zeng.

Con lote incompleto conservado, Kᵢ=Eᵢ⌈nᵢ/B⌉; descartado por época, Kᵢ=Eᵢ⌊nᵢ/B⌋. Redondear tras multiplicar por Eᵢ puede producir un tercer valor (n=25, B=10, E=2: 6, 4 y 5 pasos respectivamente). El artículo no resuelve Eᵢ=0 cuando la época predicha supera la ventana: no hay dirección normalizada para Kᵢ=0. Subestimar el tiempo puede prolongar la ronda; sobreestimarlo deja capacidad ociosa. Cruces de un umbral entero cambian la asignación de forma discontinua.

**Ejemplo manual.** Tres clientes, x=0, nᵢ=20, B=10, W=12 s, T̂=(2,4,6) s/época. Se asignan E=(6,3,2) y K=(12,6,4). Con gradientes constantes (1,−1,0) y η=0,1, los modelos devueltos son (−1,2; 0,6; 0). FedAvg da −0,2. Para FedNova, pᵢ=1/3 y τ_eff=22/3: la dirección media es cero, luego x⁺=0. El ejemplo aísla ponderación y escala en una ronda. Si T̂=3 s y el coste real es 4 s, las cuatro épocas asignadas tardan 16 s.

**Auditoría experimental (§4).** Los conjuntos son perfiles de capas densas/convolucionales en seis GPU, con estudios individuales de P100, V100 y K40. El predictor se entrena en un PC con CPU, 16 GB y TensorFlow 1.13.2; eso no valida predecir cargas FL en nuestro Ryzen. División 8:1:1, RMSE en ms y MAPE porcentual del predictor (ecs. 13–14).

| Evidencia | Resultado y límite |
|---|---|
| Tabla 6, RMSE convolución | Modelo de pesos frente a regresión lineal: P100 3,09/12,59 ms, V100 1,85/9,46 ms, K40 11,67/47,41 ms. Son cifras distintas de los errores de test de tabla 7. |
| Tabla 7, conjunto de test | P100_Conv: RMSE basal 2,962 → 2,894 ms, MAPE 14,36 → 15,24 %. All_Conv: 4,079 → 4,273 ms y 11,44 → 10,40 %. Las dos métricas pueden ordenar los modelos de modo distinto. |
| §4.2.3 frente a tabla 7 | El texto asigna reducciones de MAPE de 0,10, 0,19 y 0,46 a K40_Conv, K40_Dense y P100_Dense. La resta de las celdas da respectivamente **0,45, 0,46 y 0,10 puntos porcentuales**; 0,19 corresponde a V100_Dense. Para All_Conv sí resultan 1,04 puntos. |
| Tabla 12 | Tras reducción, P100_Conv baja de 2,962 a 2,838 ms en test mientras el MAPE sube de 14,36 a 15,27 %. Los porcentajes de reducción de características o datos de entrenamiento del predictor no miden ahorro federado. |

**Comprobación de las medias de la tabla 12.** Restando baseline a baseline_small y dando igual peso a los cuatro conjuntos de cada tipo, el RMSE convolucional cambia −0,104 ms en test y +0,27495 ms en validación. La prosa da −0,1385 y +0,3664 ms. En densas se obtienen −0,006 y −0,01125 ms, frente a −0,0078 y −0,015 ms indicados. Son recálculos de las celdas publicadas, sin acceso a registros brutos. En All_Dense el MAPE de test queda en 4,70 % y el de validación sube de 4,68 a 4,75 %. Las reducciones declaradas de características/datos son 30/25 % en convolución y 20/20 % en densas. En densas se conserva finalmente batchsize por criterio físico sobre transferencia, pese a la selección inicial.

La propuesta **ya combina asignación temporal y FedNova**. No aporta una garantía propia de convergencia para el sistema predictor–asignador ni una evaluación federada integral hasta un umbral de calidad. Faltan, entre otros, comportamiento con error de predicción, coste de red, espera, tratamiento de parciales y transferibilidad de los perfiles.

## 2. FedaGrac: calibrar la dirección durante el entrenamiento

Feijie Wu, Song Guo, Haozhao Wang, Haobo Zhang, Zhihao Qu, Jie Zhang y Ziming Liu (2023), *From Deterioration to Acceleration: A Calibration Approach to Rehabilitating Step Asynchronism in Federated Optimization*. La referencia `wuDeteriorationAccelerationCalibration2023` corresponde a TPDS 34(5), 1548–1559. El PDF local de 17 páginas identifica arXiv:2112.09355v2, 27/02/2023. [Preprint técnico v2](https://arxiv.org/html/2112.09355v2) · [Referencia editorial](https://doi.org/10.1109/TPDS.2023.3250513).

**Objetivo y ronda (§§III–V, alg. 1).** F(x)=ΣᵢpᵢFᵢ(x), Fᵢ es la pérdida esperada local, pᵢ la fracción de muestras y b=ΣᵢpᵢKᵢ. *Step asynchronism* significa que existen Kᵢ distintos entre dos sincronizaciones. Todos parten del mismo modelo de ronda; no se agregan modelos obsoletos fuera de orden.

1. Inicializar x y referencias. El texto de §IV usa νᵢ=∇Fᵢ(x) con el conjunto local y ν=Σpᵢνᵢ. El servidor envía x y ν.
2. Cada cliente fija cᵢ=ν−νᵢ. Para cada uno de sus Kᵢ pasos muestrea un lote, calcula el gradiente bruto gᵢₖ en el punto local y aplica xᵢ ← xᵢ−η(gᵢₖ+λcᵢ).
3. Línea 11: guardar mᵢ=Σₖgᵢₖ/Kᵢ como nueva referencia local. Enviar xᵢ,Kᵢ. El servidor promedia modelos con pᵢ y comunica b.
4. Enviar mᵢ si Kᵢ≤b o el primer gradiente gᵢ₀ si Kᵢ>b; el servidor forma ν⁺ promediando esos vectores con pᵢ. El primer gradiente se evaluó en el punto común; la media incorpora información de una trayectoria que puede haberse alejado.
5. Con las referencias de inicio de ronda, Δx=−ηΣᵢpᵢΣₖgᵢₖ−ηλ(bν−ΣᵢpᵢKᵢνᵢ). Con λ=0 se recupera FedAvg. La elección de referencia modifica los siguientes gradientes incluso cuando la corrección explícita se cancela al agregar.

**Tres especificaciones que conviene distinguir.** Para el cliente por encima del umbral, la ec. (4) define la referencia **local** como primer gradiente y la ec. (5) la usa después al entrenar. La línea 11 conserva la media para todos y la línea 14 cambia solo el envío. El apéndice C, ec. (35), incluye sumas sobre los pasos anteriores. En el código inspeccionado las referencias empiezan en cero; se conserva localmente la media bruta. El vector rápido de first_cache empieza como primer gradiente, pero al agotarse el iterador se puede sustituir por la media del tramo ya recorrido. La revisión independiente comunicada por el usuario identifica el commit 3a2f7196a2ca0446ce7ff7c8d15a0fa56a1d91d4; queda abierta su correspondencia con los experimentos publicados. [Inicialización, recorrido y cachés del cliente](https://github.com/HarliWu/FedaGrac/blob/3a2f7196a2ca0446ce7ff7c8d15a0fa56a1d91d4/federated_learning/FedaGrac/learner.py#L90-L156) · [Selección al transmitir](https://github.com/HarliWu/FedaGrac/blob/3a2f7196a2ca0446ce7ff7c8d15a0fa56a1d91d4/federated_learning/FedaGrac/learner.py#L19-L35).

**Límites.** Si todos realizan K pasos, todos envían medias; ello no obliga a que las trayectorias sean las de FedAvg. Con un paso, media y primer gradiente coinciden. Con cero pasos ambas referencias carecen de definición operativa. El algoritmo teórico agrega M clientes; el código ofrece participación parcial con reemplazo y referencias potencialmente antiguas. Los experimentos admiten K variable por ronda; no hay una extensión automática de los enunciados con Kᵢ fijo a cualquier secuencia.

**Garantías publicadas.** A1 exige suavidad local L; A2 se describe como fuerte convexidad μ local (la fórmula imprime el gradiente global); A3 acota la varianza estocástica por σ²; A4 limita la disimilitud por B²‖∇F‖² donde el gradiente global no es nulo. Se revisaron enunciados y pasos relevantes, sin verificación integral de las pruebas.

| Resultado | Hipótesis, cantidad acotada y cautela |
|---|---|
| T1, §III, ec. (3), FedAvg | Objetivos locales no negativos, A1–A4, η de orden 1/(μLTb) y ≤1/(Lb). Brecha esperada asintótica ≤ O(Σᵢpᵢ(Kᵢ/K_min−1)Fᵢ(x*)). Una cota superior positiva permite una brecha, pero no prueba que exista. |
| T2, §V-B, ec. (6) | No convexo, A1,A3,A4; η de orden √(M/(Tb)). Acota la media temporal de E‖∇F‖². Hay términos de ruido, dispersión (b−Kᵢ)²/(bKᵢ), inversos y momentos hasta Kᵢ⁴. Cor. 2.1: mejor iteración O(1/√(MTb)) con pesos uniformes y λ positivo de orden constante. La prueba precisa tasa pequeña y condiciones de descenso dependientes de B. |
| T3, §V-C, ecs. (8)–(9) | Fuertemente convexo, A1–A3, λ=1, condición sobre η de T1. Brecha esperada acotada, salvo logaritmos, por μ‖x₁−x*‖² exp(−μT/L)+H/(μT)+P/(μ²T²). P=(L²σ²/μ)(ΣpᵢKᵢ³)(Σpⱼ²/Kⱼ). Con pesos uniformes H=(σ²/M)(1/b+Σᵢ(1/Kᵢ)/M). El orden abreviado σ²/(μMTb) del cor. 3.1 no permite ignorar dispersión creciente ni el transitorio. |

Los comparadores teóricos incluyen trabajo uniforme limitado por K_min y, para FedNova, un factor bΣᵢ(1/Kᵢ)/M. Igual número de rondas no implica igual presupuesto. Estacionariedad, brecha en función objetivo y exactitud de prueba son magnitudes diferentes.

**Ejemplo cuadrático, dos rondas.** x=0, Fᵢ(x)=(x−aᵢ)²/2, a=(−1,0,2), veinte ejemplos idénticos dentro de cada cliente, B=10, K=(1,2,3), b=2, η=1/2, λ=1. Óptimo global 1/3. Inicialización de §IV: r=(1,0,−2), ν=−1/3. En ronda 1 los tres gradientes calibrados siguen x−1/3. Se obtienen modelos (1/6,1/4,7/24), medias brutas (1,1/12,−67/36) y referencia global nueva (1+1/12−2)/3=−11/36.

| Método | Global tras ronda 1 | Global tras ronda 2 |
|---|---:|---:|
| FedAvg | 5/12 | 155/288 |
| FedNova, misma trayectoria SGD y escala b | 1/18 | 11/162 |
| FedaGrac guardando medias (alg. 1) | 17/72 | 599/1728 |
| FedaGrac guardando primer gradiente rápido (ec. 4) | 17/72 | 529/1728 |

Para reproducir: con rᵢ fijo, xᵢ=2^(−Kᵢ)x+(1−2^(−Kᵢ))(aᵢ+rᵢ−ν). Para SGD ordinario se omite rᵢ−ν. En la segunda ronda el tercer modelo pasa de 241/576 a 171/576 según la lectura; la diferencia global es 35/864. Las trayectorias explican el efecto sin demostrar convergencia.

**Auditoría experimental y temporal.**

- Tabla I, Fashion-MNIST, diez clientes, FedAvg: rondas al 80 % (LR/CNN) 2/20 en homogéneo, 1/8 con solo pasos desiguales, 91/265 con solo non-IID y 1000+/339 con ambos. En el caso uniforme son 100 pasos y en el desigual al menos 100; no se fija el trabajo total.
- Tabla II, perfil Raspberry Pi 4 más GTX 3080 Ti: FedNova/FedaGrac alcanzan 60 % en 49/25 rondas y 66,18/72,07 % a 100 rondas, con niveles de utilización del 25/100 %, respectivamente. Los métodos se compararon con distinto trabajo local. «Utilización» es el mayor nivel ensayado compatible con el umbral en 50 rondas, no una medición de ocupación GPU. Para GTX 2080 Ti, 29/36 rondas favorecen a FedNova.
- Figs. 2–4: sensibilidad a λ y η y comparación entre primer gradiente, media, selección mixta e inversa. Fig. 2b: 77,37 ± 0,8 % para λ=0 y 79,21 ± 0,4 % con λ creciente. No asumir el significado de ± ni igual coste de ajuste.
- §VI: a9a/LR y CIFAR-10/AlexNet o VGG-19, lotes 20 y 25. DP1 Dirichlet 0,3; DP2 cinco clases e igual volumen, solo CIFAR-10. Tabla VI usa 500 pasos medios, varianzas 0/100/10000 y modos fijo/cambiante. AlexNet DP2 al 70 %, varianza 10000 cambiante: 118 rondas FedaGrac, FedAvg y FedNova sin cruce en 200, SCAFFOLD 123 y FedProx 152. VGG-19 DP2 al 80 %, varianza 10000 fija: respectivamente 77,73,70,72,77. La ventaja depende del escenario.
- Fig. 5: exactitud frente a segundos, 200 rondas, medias 500/1000 y varianza 10000, pasos fijos por cliente. Plataforma MPI de 25 núcleos, 100 GB y una P100, 20 núcleos cliente y uno servidor. Se emulan diferencias mediante pasos. En el código gaussiano se trunca el valor absoluto de una normal. El servidor mide tiempo de pared acumulado desde antes de distribuir el modelo hasta después de comunicación/agregación y antes del test actual; incorpora esperas y tests previos. Faltan trazas por figura, réplicas independientes y desglose de red/cómputo. [Generación de pasos](https://github.com/HarliWu/FedaGrac/blob/3a2f7196a2ca0446ce7ff7c8d15a0fa56a1d91d4/federated_learning/FedaGrac/learner.py#L53-L70) · [Reloj y participación](https://github.com/HarliWu/FedaGrac/blob/3a2f7196a2ca0446ce7ff7c8d15a0fa56a1d91d4/federated_learning/FedaGrac/param_server.py#L87-L129).
- Coste analítico para dimensión d: O(Kᵢ) operaciones vectoriales adicionales de dimensión d, equivalentes a O(Kᵢd) operaciones escalares, una referencia persistente por cliente y otra global, y dos vectores auxiliares por cliente/ronda entre subida y bajada (8d bytes adicionales en FP32 denso, excluidos escalares y cabeceras). §IV-B propone reconstruir algunas medias en servidor a cambio de estado. En simulación secuencial persiste O(Md). LR o CNN pequeña parecen abordables en Ryzen 3 3100 y 16 GB; las llamadas CUDA del código público y el despliegue MPI impiden asumir ejecución CPU directa. Sin mediciones propias.

## 3. Comparación de mecanismos y controles

| Método | Trabajo, actualización y estado | Garantía, evidencia y límite |
|---|---|---|
| FedAvg | Épocas y lotes determinan pasos; media por muestras de modelos finales. | Referencia empírica por rondas; peso por muestras fijo no neutraliza desplazamientos de distinta longitud. |
| FedProx | Admite solución parcial, añade μ‖x−x_global‖²/2 al objetivo local; requiere ancla global y ajuste de μ. | Descenso bajo precisión local y disimilitud acotadas. En experimentos importa distinguir aceptar parciales de regularizar; resultados por rondas. |
| FedNova | Recibe el trabajo efectivo; normaliza desplazamiento por coeficiente del solver y separa escala global. | Estacionariedad condicionada; persiste deriva local. Rondas y pasos no acreditan ahorro de segundos. |
| Zeng | Predictor, ventana y épocas enteras, seguidas de FedNova. El coste incluye perfilado y predicción. | Evidencia temporal del predictor sobre perfiles GPU. Sin evaluación federada hasta calidad ni garantía propia del pipeline. |
| FedaGrac | Kᵢ exógeno, calibración durante el recorrido, medias de modelos y referencias auxiliares. | Garantías y pruebas MPI de §2. Ambigüedad sobre el estado local y correspondencia del código con figuras. |

Las [fichas previas de FedAvg, FedProx y FedNova](../semana4/semana_04_dia_05.md) detallan fuentes y condiciones. La comparación anterior no selecciona baselines definitivos.

**Variables separables.** Capacidad es velocidad para una carga fijada; tiempo por minibatch depende también del lote y del modelo. El tiempo por época depende de nᵢ, B y la convención del último lote. Trabajo es Kᵢ efectivamente ejecutado. Disponibilidad determina quién puede entrenar y durante cuánto tiempo; comunicación y espera afectan al plazo útil. La heterogeneidad estadística reside en las distribuciones locales. Muestreo IID de una población común puede producir objetivos empíricos distintos; replicar el mismo conjunto produciría objetivos iguales, pero muestras dependientes.

**Diseño conceptual, pendiente de aprobación.** A: IID, pasos iguales, referencia. B: IID, pasos desiguales; B−A mide redistribución si se conserva el total y la partición. C: non-IID, pasos iguales; C−A explora el cambio de partición con tamaños iguales. D: non-IID, pasos desiguales; D−C mide redistribución en esa partición. (D−C)−(B−A) estima interacción en una métrica y escala comunes. Permutar qué cliente recibe más trabajo o tiene mayor velocidad evita confundir capacidad con etiquetas. Emparejar semillas, lotes, selección, modelo inicial y tasa o regla de ajuste. Ningún contraste es un resultado propio.

**Presupuestos.** Igualar rondas controla sincronizaciones; igualar pasos totales controla actualizaciones, aunque cambie su reparto; fijar Kᵢ por cliente/ronda aísla mejor la regla de optimización. Igualar tiempo exige reloj, red y política de espera explícitos. Igualar calidad exige umbral y frecuencia prefijados, horizonte común, fracción de cruces y censura de ejecuciones sin cruce. Igualar presupuesto de ajuste requiere misma regla de validación y recursos comparables. Con n=(100,100), B=10, K=(4,4) y costes (1,2) s/paso, el cómputo secuencial ideal suma 12 s y el paralelo ideal dura 8 s. Una ventana de 4 s asignaría (4,2) pasos. Un reloj virtual calcula estos valores bajo supuestos; el cronómetro del PC mide la ejecución secuencial real y el de un sistema paralelo incluye sincronización y comunicación reales.

## 4. Solucionario asistido de autoevaluación

Respuestas de referencia. La autoevaluación personal sigue sin realizarse; no hay calificación ni dominio individual acreditado.

1. **¿Qué problema resuelve Zeng y cómo asigna épocas?** Busca reducir espera ociosa asignando el número entero de épocas que predice que caben en la ventana de cada cliente.
2. **¿Por qué emplea FedNova?** Para corregir bajo sus supuestos la ponderación inducida por distinto trabajo y separar dirección normalizada de escala global.
3. **¿Qué ocurre con 3 s predichos, 4 s reales y 12 s disponibles?** Asigna cuatro épocas. Si el servidor espera, terminan a los 16 s y exceden la ventana en 4 s.
4. **¿Por qué step asynchronism sigue siendo síncrono?** Cambian los pasos entre sincronizaciones. Los clientes parten del mismo modelo y contribuyen a la misma ronda.
5. **¿Qué separa FedNova de FedaGrac?** El primero normaliza al agregar; el segundo modifica la dirección de cada paso y con ello la trayectoria.
6. **¿Qué añade FedaGrac?** Memoria persistente y comunicación de referencias, operaciones vectoriales y ajuste de λ.
7. **¿Son equivalentes capacidad y trabajo?** La capacidad influye en el coste por paso. La política y las condiciones de ejecución determinan cuánto trabajo se realiza.
8. **¿Cómo aislar pasos desiguales de datos heterogéneos?** Comparar A y B con las mismas particiones IID, inicialización, participación y minibatches, conservando trabajo total y emparejando repeticiones.
9. **¿Por qué Zeng no demuestra menor tiempo hasta precisión?** RMSE y MAPE evalúan el predictor. Falta medir primeras llegadas a calidad global en un entrenamiento federado completo.
10. **¿Cómo comparar FedNova y FedaGrac?** Compartir particiones, participantes, Kᵢ individuales, inicio y perfiles; igualar presupuesto de ajuste y registrar costes y tiempo hasta calidad, incluidos los umbrales no alcanzados.

## 5. Preguntas abiertas y continuidad

Posibilidades por contrastar: evaluación integral de asignación temporal y normalización; cruce de asignación fija/adaptativa con FedAvg/FedNova; sensibilidad de la asignación a errores de predicción; comparación emparejada de normalización y calibración; compromiso entre calidad, convergencia, comunicación y tiempo. Quedan abiertos el tratamiento del plazo agotado y de Kᵢ=0, la selección de variante FedaGrac, la factibilidad CPU y la disponibilidad de trazas. Contribución sin definir, protocolo sin aprobar y respuesta del tutor pendiente de confirmar.

**Semana 5, día 3 (23/12 planificado).** Según la p. 10 del plan v2.1, leer dos trabajos sobre stragglers/deadlines, comparar trabajo local y regla de agregación, y precisar la naturaleza del tiempo reportado. Buscar en esas lecturas qué se acepta al vencer el plazo, quién espera, cómo se pondera el trabajo parcial y si el reloj representa una ejecución física o un modelo. Selección y lectura pendientes.
