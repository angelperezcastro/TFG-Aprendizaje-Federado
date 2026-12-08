# Semana 6, día 2 — Modelo computacional preliminar

- **Jornada 27/121.** Fecha prevista según el plan V2.1, p. 11: **29/12/2026**. Fecha efectiva: **08/12/2026**.
- **Objetivos.** Definir recursos, velocidades, pasos y tamaños locales. Formular la duración de una ronda síncrona. Distinguir tiempos físicos y virtuales.
- **Estado.** Jornada cerrada documentalmente con veredicto **APTO CON PENDIENTES DOCUMENTADOS**. El modelo sigue siendo preliminar y los ejemplos son cálculos idealizados. Quedan pendientes la calibración y el protocolo experimental.

## 1. Clientes, recursos y trabajo local

Se conserva la notación de los [fundamentos de la semana 2](../semana2/semana_02_dia_05.md), §§3–4, y del [modelo de la semana 3](../semana3/semana_03_dia_05.md), §§2–3, con las precisiones siguientes.

| Símbolo | Definición y unidad |
|---|---|
| $\mathcal C=\{1,\ldots,N\}$, $t$ | Conjunto de $N$ clientes e índice de ronda global. |
| $D_i$, $n_i=|D_i|>0$ | Dataset local y número de ejemplos distintos en él. |
| $p_i=n_i/\sum_j n_j$ | Peso estadístico global por muestras, llamado $\omega_i$ en E. Si se usa ponderación por muestras entre agregados, $p_i^t=n_i/\sum_{j\in S_t}n_j$ para $i\in S_t$ y $S_t\ne\varnothing$. Los pesos son adimensionales y la normalización sobre participantes no garantiza representar el objetivo global en esperanza. El $p_i$ de la nota de E denota allí una probabilidad de selección por extracción. |
| $B_i^{\mathrm{batch}}$, $E_i^t$ | Tamaño nominal del minibatch, en ejemplos, y número nominal de épocas completas. El superíndice distingue el lote del divisor $B_i$ de E. |
| $v_i^t$, $\widehat v_i^t$ | Velocidad efectiva real y estimada para la ronda, en pasos/s de entrenamiento. En el modelo, «real» es el valor que gobierna la ejecución del cliente, medido o simulado según el escenario. Se comparan bajo modelo, solver, tamaño de lote, forma de los datos y condiciones de carga comparables. Los recursos físicos, por ejemplo núcleos, acelerador, memoria y disponibilidad, condicionan la velocidad efectiva. La red se modela aparte. |
| $\widehat\tau_i^t$, $\tau_{i,\mathrm{asig}}^t$ | Trabajo previsto por el estimador y trabajo finalmente asignado por la política, ambos en pasos. Pueden diferir por límites o por decisiones de reparto. |
| $\tau_i^t$, $\tau_{i,\mathrm{agg}}^t$ | Pasos ejecutados y pasos representados por el desplazamiento incorporado al agregado. En este modelo de actualizaciones de modelo, $0\le\tau_{i,\mathrm{agg}}^t\le\tau_i^t$. Un fallo puede consumir pasos sin aportar un desplazamiento, y un envío parcial puede representar solo un prefijo. |
| $L_t$, $H_t$, $S_t$, $W_t$ | Clientes seleccionados, clientes que completan el trabajo asignado, clientes incorporados al agregado y clientes cuyas respuestas o vencimientos determinan la espera. Con parciales aceptados, $S_t\subseteq L_t$ puede incluir clientes fuera de $H_t$. |
| $Z_i^t$ | Indicador de que el cliente seleccionado entrega una actualización válida dentro de la regla de recepción que se adopte. Un mensaje válido puede quedar fuera de $S_t$ por una decisión de aceptación o agregación. |

Con minibatch nominal $B=B_i^{\mathrm{batch}}>0$, una actualización por minibatch y $E=E_i^t$ épocas completas, se recorre el dataset una vez por época y se aplica la regla indicada al último lote:

| Último lote incompleto | Pasos | Ejemplos procesados, contando repeticiones entre épocas |
|---|---:|---:|
| Se conserva | $E\lceil n_i/B\rceil$ | $En_i$ |
| Se descarta | $E\lfloor n_i/B\rfloor$ | $EB\lfloor n_i/B\rfloor$ |

Si la ejecución termina a mitad de época, se cuentan las actualizaciones completadas y la suma de tamaños de los lotes efectivamente procesados. Multiplicar los pasos por el tamaño nominal sobredimensiona el número de ejemplos si hubo lotes incompletos. Con $B>n_i$ y descarte del último lote, el recorrido nominal produce cero pasos.

Para SGD simple de tasa constante, un desplazamiento de $m>0$ pasos acumula $m$ gradientes con el mismo coeficiente y su normalizador de trabajo en E puede ser $s_i=m$. Para una contribución parcial se usa el solver del desplazamiento transmitido, que puede representar menos pasos que los ejecutados. En solvers generales, $s_i=\|a_i\|_1$ en la formulación de FedNova, con $a_i$ el vector de coeficientes del solver. La igualdad entre normalizador y número de pasos requiere comprobar esos coeficientes. Aquí $v_i^t$ es una velocidad y $s_i$ y $B_i$ quedan reservados a la formulación de E. [FedNova, §§3 y 5](https://arxiv.org/abs/2007.07481)

## 2. Duración de la ronda

**Simplificación candidata.** Velocidad constante dentro de la ronda, que puede cambiar entre rondas. Para $v_i^t>0$, $T_{i,\mathrm{train}}^t=\tau_i^t/v_i^t$. El cociente representa el tiempo de los pasos completados en el modelo idealizado. Una actualización interrumpida puede consumir tiempo sin completar un paso. Los costes de preparación, pausas, intentos fallidos y cómputo truncado requieren contabilización explícita si se incluyen.

En una ruta completada, $\Lambda_i^t=d_i^t+T_{i,\mathrm{train}}^t+u_i^t$, con descarga $d_i^t$ y subida $u_i^t$ en segundos. Con barrera completa sobre $L_t$ no vacío:

$$
T_{\mathrm{ronda}}^t=\max_{i\in L_t}\Lambda_i^t+T_{\mathrm{srv}}^t.
$$

Se supone un origen común de despacho, etapas secuenciales por cliente, rutas concurrentes entre clientes y un tiempo de agregación del servidor $T_{\mathrm{srv}}^t$ posterior y no solapado. Los retardos de red compartidos o despachos escalonados deben entrar en los tiempos de finalización si se modelan. Con fallos y vencimientos, sea $R_t$ el tiempo desde el inicio de la ronda hasta el cierre de recepción. Entonces $T_{\mathrm{ronda}}^t=R_t+T_{\mathrm{srv}}^t$. $R_t$ depende de la regla y de los eventos asociados a $W_t$, incluido un timeout de un cliente excluido de $S_t$.

**Asignación por plazo.** Sea $P_t$ el plazo de recepción en segundos desde el despacho, sin incluir la agregación posterior. Si el plazo incluye descarga y subida y ambas se estiman antes de asignar, una propuesta de máximo trabajo planificado es

$$
\widehat\tau_i^t=
\left\lfloor\widehat v_i^t\,[P_t-\widehat d_i^t-\widehat u_i^t]_+\right\rfloor,
\qquad [x]_+=\max(0,x).
$$

Si se prescribe directamente una ventana exclusiva de entrenamiento, se usa su duración como factor temporal. Una política puede usar $\widehat\tau_i^t$ como asignación o limitarla. El suelo produce pasos enteros y el resultado es una previsión, dado que velocidad y comunicaciones realizadas pueden diferir. El trabajo nulo por falta de ventana tampoco garantiza que quepa un mensaje sin entrenamiento. Zeng et al. publican la idea de presupuestar **épocas** con tiempo previsto y FedNova. La expresión en pasos y el descuento explícito de comunicaciones son formulaciones de esta nota. [Zeng et al., §3.4](https://doi.org/10.1155/2022/6887040)

Con cierre a **plazo fijo**, $R_t=P_t$ aunque todos respondan antes. Con **cierre anticipado**, $R_t\le P_t$ y la recepción termina cuando se cumple una condición explícita, por ejemplo cuando todos los requeridos han respondido. La regla de aceptación distinguirá entrega completa, entrega parcial de un desplazamiento disponible, fallo o vencimiento y mensaje con cero pasos. La aceptación de parciales requiere reservar tiempo de subida y disponer del estado que se enviará. El tratamiento de mensajes con cero pasos, la validez de un parcial y el criterio de cierre quedan abiertos.

**Extensión a velocidad variable.** Para tiempo de reloj virtual $x$, velocidad no negativa y localmente integrable $v_i(x)$ e intervalo de entrenamiento continuo $[a,b]$, la capacidad ideal es $\int_a^b v_i(x)\,dx$, en pasos. Si se parte sin avance parcial y el trabajo es divisible durante un paso, el máximo de pasos completos es el suelo de esa capacidad. La duración mínima para completar $m$ pasos es

$$
\inf\left\{h\ge0:\int_a^{a+h}v_i(x)\,dx\ge m\right\},
$$

con valor infinito cuando nunca se alcanza $m$. Pausas o capacidad no disponible se pueden representar con velocidad cero. La extensión no decide si las trazas experimentales se indexarán por tiempo absoluto o por ronda.

## 3. Ejemplo idealizado y límites

Velocidades $(100,50,20)$ pasos/s. Todos entrenan y entregan en paralelo, con comunicaciones y agregación despreciables y sin errores de estimación.

| Política | Pasos por cliente | Total | Duración ideal |
|---|---:|---:|---:|
| 100 pasos cada uno | $(100,100,100)$ | 300 | $\max(1,2,5)=5$ s |
| Reparto a igual trabajo total | $(177,88,35)$ | 300 | $\max(1{,}77,1{,}76,1{,}75)=1{,}77$ s |
| Ventana de entrenamiento de 2 s | $(200,100,40)$ | 340 | 2 s |

Para igual trabajo, el reparto continuo toma $300/(100+50+20)\approx1{,}7647$ s. Aplicar el suelo por cliente al reparto continuo da $(176,88,35)$, que suma 299. El paso restante se asigna al cliente rápido y termina a $1{,}77$ s. En $[1{,}76,1{,}77)$ caben como máximo 299 pasos enteros entre los tres, y en $1{,}77$ caben 300. Igual trabajo muestra cuánto tiempo requiere ejecutar el mismo total de pasos bajo dos repartos. Igual tiempo muestra cuánto trabajo o calidad se obtiene con un presupuesto de reloj común. Con el mismo número positivo de pasos y una actualización por minibatch, la igualdad de ejemplos depende de que coincida el tamaño efectivo medio del lote. El ejemplo temporal no permite inferir diferencias de calidad.

| Caso límite | Consecuencia en el modelo |
|---|---|
| Velocidad homogénea | Con igual trabajo y comunicación coinciden los tiempos. Una ventana igual da el mismo presupuesto de pasos si las velocidades estimadas y los descuentos coinciden. Tamaños locales distintos pueden seguir produciendo pasos distintos bajo épocas fijas. |
| Velocidad nula | Con trabajo positivo no hay finalización por entrenamiento a velocidad constante cero. Una barrera completa requiere un mecanismo de vencimiento para cerrar en tiempo finito. Si también se asigna cero trabajo, puede quedar coste de comunicación. |
| Cero pasos | El tiempo ideal de pasos completados es cero, incluso si $v_i^t=0$, por definición del caso vacío y sin evaluar $0/0$. Un normalizador por pasos cero carece de dominio para dividir. La aceptación queda pendiente. |
| Ausencia de entregas | $S_t$ es vacío y la ponderación por muestras entre recibidos queda indefinida. El reloj puede consumir todo el plazo. Queda por definir la acción del servidor. |
| Error de predicción | Sobreestimar capacidad puede causar truncamiento o fallo. Subestimarla puede dejar tiempo sin aprovechar. El redondeo puede absorber errores pequeños o cambiar un paso en el umbral. |
| Comunicación no despreciable | Puede determinar el cliente crítico, reducir la capacidad de entrenamiento o consumir todo el plazo. Los tiempos del ejemplo no se trasladan directamente. |

## 4. Relojes y métricas

| Magnitud | Definición operativa preliminar |
|---|---|
| Tiempo físico de pared | Tiempo transcurrido medido desde el inicio hasta el fin de la ejecución del simulador. Incluye la ejecución local, esperas y sobrecostes físicos que caigan dentro del intervalo cronometado. |
| Tiempo de CPU | Tiempo de procesador consumido por el proceso o conjunto de procesos instrumentados. Debe declararse el alcance de la medición. La suma entre procesos o hilos puede exceder el tiempo de pared si trabajan en paralelo. |
| Tiempo virtual acumulado | $V(r)=\sum_{t=1}^r T_{\mathrm{ronda}}^t$, con $V(0)=0$, según el modelo síncrono. |
| Cómputo acumulado | Suma de tiempos de entrenamiento de todos los intentos incluidos, en segundos-cliente, incluso si sus resultados se descartan. Si se aplica el tiempo ideal del §2 y la convención para cero pasos del §3, mide únicamente el cómputo ideal de pasos completados. El trabajo acumulado se reporta aparte en pasos o ejemplos. |
| Espera acumulada | Para quienes permanecen esperando hasta el cierre tras terminar su ruta o tras un evento terminal previo al cierre, sumar $R_t-f_i^t$, donde $f_i^t\le R_t$ es el instante de ese evento desde el inicio de ronda. En barrera completa $f_i^t=\Lambda_i^t$. La definición mide espera posterior a la ruta hasta el cierre de recepción. Los abandonos y la espera dentro de la ruta requieren reglas separadas. |
| Utilización temporal | Indicador candidato $U^t=\sum_{i\in L_t}T_{i,\mathrm{activo}}^t/(|L_t|R_t)$ para $R_t>0$ y $L_t\ne\varnothing$. El numerador cuenta solo entrenamiento activo dentro de $[0,R_t]$. Mide ocupación de los clientes seleccionados durante la fase de recepción bajo disponibilidad nominal todo el intervalo y con igual peso temporal por cliente. Queda entre 0 y 1 con esos supuestos. |
| Tiempo hasta calidad objetivo | Primer $V(r)$ de un punto de evaluación cuyo accuracy alcance un umbral prefijado o cuya loss quede por debajo del suyo, según la métrica elegida. Registrar el presupuesto y si se observó el cruce. |

Una ejecución secuencial del simulador puede sumar físicamente el entrenamiento de varios clientes en la misma máquina. En el modelo virtual, las rutas de clientes concurrentes se solapan y el cierre depende de la barrera o del plazo. Se reportarán accuracy y loss frente a rondas, pasos o ejemplos acumulados y tiempo virtual. Si se evalúa dentro del cronometraje físico, se declara su coste. Su inclusión en el reloj virtual debe definirse expresamente. Quedan abiertas la cadencia, la métrica primaria, las trazas y el tratamiento inferencial de ejecuciones sin cruce. [Fundamentos temporales de la semana 2](../semana2/semana_02_dia_05.md) · [Modelo de la semana 3](../semana3/semana_03_dia_05.md)

## 5. Conexión con E y F y cumplimiento

- **E, principal.** El error de $\widehat v_i^t$ o de la comunicación prevista puede cambiar tanto los pasos como la entrega. Conviene registrar por separado trabajo previsto, asignado, ejecutado e incorporado y distinguir el divisor estimado del observado sobre el desplazamiento válido recibido. La entrega puede depender del trabajo y de la trayectoria, como advierte la formulación de E.
- **F, segunda.** El modelo permite comparar asignación fija heterogénea y adaptativa bajo una regla común de medición del tiempo. Cada bloque puede compartir la realización exógena de la traza, con resultados endógenos propios de cada política. Igual tiempo e igual trabajo corresponden a contrastes separados.
- **Cumplimiento.** Los tres objetivos V2.1 quedan formulados en los §§1–4. La prioridad de E y F es provisional y puede desarrollarse una sola oportunidad. Pendientes: calibración, paralelismo efectivo, aceptación y cierre, indexación de trazas, métrica primaria, ejecuciones sin cruce y validación del tutor. [Cribado del día 26](semana_06_dia_01.md)

**Auditoría de cierre frente a `1013e5a`.** Se verificaron unidades, redondeos, dominios de las fórmulas, separación de costes, relojes y cumplimiento del plan. Los tres ejemplos dan 300 pasos en 5 s, 300 en 1,77 s y 340 en 2 s. Se aclararon tres detalles menores: integrabilidad local de la velocidad variable, uso del tamaño efectivo medio del lote al comparar ejemplos y referencia explícita al dominio del tiempo ideal al acumular cómputo. Sin hallazgos críticos, altos o medios que afecten a la validez matemática. Cobertura acumulada de **27/121 jornadas (22,31 %)**.
