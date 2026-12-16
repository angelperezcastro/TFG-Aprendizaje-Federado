# J35 · FedBalancer · estudio de viabilidad

Jornada cerrada. Shin, Li, Liu y Lee (2022), *FedBalancer: Data and Pace Control for Efficient Federated Learning on Heterogeneous Clients*, MobiSys, [DOI](https://doi.org/10.1145/3498361.3538917). La [ficha de semana 5](../semana5/semana_05_dia_03.md) localiza los algoritmos 1–3 en §§3.1–3.2 y el 4 en §3.3.

El algoritmo 1 utiliza el conjunto entero si cabe. En otro caso estima la capacidad $S_i$ en ejemplos y solicita $L_i=\max(S_i,|OT_i|)$, con cuota $p$ del estrato de pérdida alta OT. El algoritmo 2 interpola entre el mínimo de los mínimos y la media de los percentiles 80 comunicados con ruido. El algoritmo 3 compara dos ventanas de pérdida media por segundo de plazo para ajustar los ratios de umbral y plazo. El algoritmo 4 maximiza las finalizaciones estimadas por segundo para una y para todas las épocas, e interpola los dos plazos. Pueden aceptarse modelos con menos épocas completadas.

## Contraste estático

El [módulo del simulador](https://github.com/jaemin-shin/FedBalancer/blob/1d187c88de9b5b43e28c988b2423e9f616c80610/models/fedbalancer.py) coincide con la copia local normalizando fines de línea. [Licencia BSD-2-Clause](https://github.com/jaemin-shin/FedBalancer/blob/1d187c88de9b5b43e28c988b2423e9f616c80610/LICENSE.md).

- En fb_sample_selection, las pérdidas iguales al umbral son OT. Para un total $L$, se piden primero $\lfloor L\,\mathrm{fb\_p}\rfloor$ ejemplos **UT** y el resto OT. Si falta disponibilidad se transfiere la cuota sobrante al otro estrato. El sorteo usa random.sample sin reemplazo. Traducir la intención mediante fb_p = 1 − p exige comprobar los conteos después del redondeo. Si ninguna pérdida alcanza el umbral y la lista tiene elementos, el índice queda en el último elemento y el código lo cuenta como OT. El conjunto vacío también requiere tratamiento explícito.
- Las ramas de entrenamiento completo y capacidad intermedia exigen historial de latencia y plazo **estrictamente mayor** que el tiempo estimado de cómputo en lotes completos. En igualdad se pasa a la rama siguiente. En cambio, findPeakDDLE cuenta una llegada en el segundo límite con **menor o igual** y conserva el primer máximo en caso de empate.
- loss_threshold_selection conserva cero cuando umbral y ratio valen cero. ratio_control requiere dos ventanas completas y el índice de ronda previsto; compara sus medias, trata el empate como ausencia de caída y solo aplica cada paso si cabe en $[0,1]$. Si sobrepasa el intervalo, omite ese paso. deadline_selection exige tiempos conocidos para más de la mitad de clientes o más de 200. La predicción incluye descarga, subida, entrenamiento basado en cargas recientes, margen y, según el modo, inferencia.

## Ejercicio y alcance de la comprobación

**Ejercicio 1 (datos originales).** Ambos clientes tienen 10 muestras, con velocidades de 5 y 2 muestras/s, dos épocas, plazo de 4 s y sin comunicación. Las capacidades son $S_A=5·4/2=10$ y $S_B=2·4/2=4$. A completa matemáticamente las dos épocas en exactamente 4 s. Cuando el tiempo estimado coincide con el plazo, la comparación estricta (> en el simulador) impide entrar en la primera rama de entrenamiento completo. Las pérdidas de B son 0,1; 0,2; …; 1,0. Con umbral 0,5 hay seis OT (incluida la igualdad) y cuatro UT. Por tanto, $L_B=\max(4,6)=6$ y $p=2/3$ solicita cuatro OT y dos UT. La cuota equivalente en el simulador usa fb_p = 1/3.

**Ejercicio 2 (datos originales).** Los mínimos son (0,1; 0,2; 0,3) y los percentiles 80 son (0,8; 1,0; 1,2). Sus resúmenes son el mínimo 0,1 y la media 1,0. Con ltr = 0,4, el umbral es $0{,}1+(1-0{,}1)·0{,}4=0{,}46$. Los tiempos de una época son (2, 3, 5, 8) s y los de todas las épocas son (3, 5, 9, 15) s. Los máximos de DDL-E son 2/3 y 2/5 clientes/s, a 3 y 5 s respectivamente. Con ddlr = 0,5, el plazo interpolado es 4 s.

Se comprobaron las ecuaciones con aritmética racional en Python, incluido el barrido de segundos. No se ejecutó el simulador ni sus funciones.

## Viabilidad y trazabilidad

J59 dispone inicialmente de tres horas. La admisión depende de preservar la semántica y los costes de los módulos reutilizados en Windows/CPU. El piloto J31 registra pérdida media local y usa SGDClassifier; FedBalancer necesita pérdidas individuales vinculadas a índices, perfiles de minibatch, inferencia y entregas temporizadas. El entorno de referencia es Ubuntu, Python 3.9.12 y PyTorch 1.10.1+cu111. La ejecución CPU está contemplada por los autores; la integración queda sin validar. La puerta de decisión 1 continúa condicionada a la confirmación del tutor sobre escenarios, sincronía, horizonte global $T$ y selección definitiva.

Codex redactó el borrador inicial de la sección LaTeX por petición expresa de Ángel. Quedan pendientes su revisión personal y validación definitiva.

## Cierre documental de J35 y de la semana 7

Fecha real: 16/12/2026. Fecha nominal: 08/01/2027. Dedicación nominal: tres horas; duración real sin registrar. Veredicto de la reauditoría: APTO PARA CIERRE. Se sustituyeron los datos reconstruidos por las entradas originales de ambos ejercicios en la ficha y en LaTeX. Se confirmaron los resultados y se documentó por qué la igualdad exacta del plazo de A impide entrar en la primera rama del simulador.

Finaliza la semana 7. La puerta de decisión 1 continúa pendiente de confirmación del tutor. FedNova (J54) y FedBalancer (J59) conservan su admisión condicionada y tres horas iniciales de integración por candidato. Los criterios de fidelidad, los pendientes científicos y técnicos y la revisión personal de los borradores siguen abiertos.
