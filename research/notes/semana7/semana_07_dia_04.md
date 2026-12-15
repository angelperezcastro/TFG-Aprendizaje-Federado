# J34 · FedNova · estudio de viabilidad

Jornada cerrada. Candidato condicionado para J54, con un máximo inicial de tres horas. Wang, Liu, Liang, Joshi y Poor (NeurIPS 2020), *Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization*. La [ficha de semana 4](../semana4/semana_04_dia_04.md) documenta la lectura del artículo, el suplemento y las limitaciones de participación parcial. [Artículo](https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf).

## Formulación y contraste estático

Sea $p_i$ la fracción de datos del cliente en el objetivo, $\Delta_i=x_i-x$ su desplazamiento y $s_i=\|a_i\|_1$ el factor de acumulación del solver. Con participación completa, FedNova actualiza $x+\tau_{eff}\sum_i p_i\Delta_i/s_i$. Para SGD a tasa constante y sin momentum ni término proximal, $s_i=\tau_i$, el número de pasos, y $\tau_{eff}=\sum_i p_i\tau_i$. FedAvg promedia directamente los desplazamientos. Un normalizador positivo es condición de la división.

- **Autores.** En el [commit 47b4e09](https://github.com/JYWa/FedNova/tree/47b4e096dfb19dc43c728896fff335a5befb645d), `train_LocalSGD.py` pasa `DataRatios[rank]` al optimizador. En [distoptim/FedNova.py](https://github.com/JYWa/FedNova/blob/47b4e096dfb19dc43c728896fff335a5befb645d/distoptim/FedNova.py), cada `step` acumula la dirección con la tasa local, incrementa `local_steps` y actualiza `local_normalizing_vec` según el solver. En SGD simple ambos contadores coinciden. En `average`, el peso por defecto es `ratio`; la escala global por defecto se suma entre procesos a partir de ratio por normalizador (por pasos con término proximal). Cada dirección acumulada se multiplica por peso por escala global dividido por normalizador. El servidor resta esa dirección en el caso sin momentum global. El cálculo distribuido por defecto usa CUDA. En el árbol del commit no figura fichero de licencia ni se identifica permiso de reutilización en el README o el módulo examinado. Permiso para redistribuir este código pendiente de acreditar.
- **Flower Baselines.** Revisión consultada [ed0992e](https://github.com/flwrlabs/flower/tree/ed0992e44340ce3406156968d82c745f03bed202/baselines/fednova), versión del baseline 1.0.0. El LICENSE específico y el manifiesto indican Apache-2.0. En `fednova/models.py`, `ProxSGD.get_gradient_scaling` suministra peso, tau y normalizador. `fednova/client.py` comunica esos factores y devuelve también la longitud del cargador; esta longitud cuenta lotes. `fednova/strategy.py` suma las tau y escala por el normalizador de cada respuesta. Verificar los avisos y la procedencia de los fragmentos concretos antes de incorporarlos. El manifiesto fija Python 3.10, Flower Simulation 1.9.0, Hydra 1.3.2, NumPy 1.22 y ruedas Linux x86-64 CUDA 11.7 de PyTorch 2.0.1 y torchvision 0.15.2. El entorno declarado no es instalable tal cual en Windows/CPU. Reutilización selectiva de la estrategia y su contrato de métricas plausible, pendiente de adaptación y prueba.

## Comprobación mínima de las ecuaciones

Script en memoria con Python estándar y fracciones exactas. Para cada cliente activo se iteró $z\leftarrow z-0.1g_i(z)$ desde $x$, y se agregaron los desplazamientos finales con ambas fórmulas. No se ejecutaron los repositorios publicados.

| Caso | Desplazamientos locales | Pasos efectivos globales | FedAvg | FedNova |
|---|---|---:|---:|---:|
| $x=10$, pesos (0.6,0.4), pasos (2,5), gradientes (2,−2) | (−0.4,1) | 3.2 | 10.16 | 9.872 |
| $x=5$, pesos iguales, pasos (1,3), $g_1(z)=z-2$, $g_2(z)=z-8$ | (−0.3,0.813) | 2 | 5.2565 | 4.971 |

Con tres pasos para ambos clientes se comprobó igualdad exacta: el factor común se cancela cuando se usan los mismos pesos y actualizaciones. Para el test de cero pasos se eligió excluir al inactivo y renormalizar los pesos entre activos. Con pasos (0,2) en el primer problema ambos métodos dieron 10.4; con (0,0) se omitió la actualización. Es una convención de la comprobación, no una garantía de cobertura del objetivo poblacional ni una ejecución de la rama distribuida.

## Encaje con J31 y comparación candidata

**Diferencia de agregación en Flower.** Para los mismos desplazamientos $\Delta_i=x_i-x$, pesos $p_i$ de suma uno, normalizadores positivos $s_i$ y sin momentum de servidor, la [estrategia del baseline](https://github.com/flwrlabs/flower/blob/ed0992e44340ce3406156968d82c745f03bed202/baselines/fednova/fednova/strategy.py#L69) pasa a cada respuesta el coeficiente $c_i=\tau_{\rm eff}p_i/s_i$. La función [aggregate de Flower 1.9.0](https://github.com/flwrlabs/flower/blob/d917bd41b2a0db927745a19bf0154c32ba5fdd07/src/py/flwr/server/strategy/aggregate.py) calcula una media ponderada. Por tanto, con $\tau_{\rm eff}>0$,

$$
x^+_{\rm Flower}=x+\frac{\sum_i c_i\Delta_i}{\sum_i c_i}
=x+\frac{\sum_i p_i\Delta_i/s_i}{\sum_i p_i/s_i}.
$$

La división cancela la escala común $\tau_{\rm eff}$. La ecuación original de FedNova conserva esa escala y da $x+\sum_i c_i\Delta_i$. En los dos ejercicios anteriores:

| Ejercicio | Incremento original $\sum_i c_i\Delta_i$ | Divisor $\sum_i c_i$ | Modelo resultante con la media de Flower |
|---|---:|---:|---:|
| 1 | $-0.128$ | $1.216$ | $10-0.128/1.216=188/19\approx9.894737$ |
| 2 | $-0.029$ | $4/3$ | $5-0.029/(4/3)=4.97825$ |

Son deducciones algebraicas del código comprobadas con fracciones exactas en Python. El baseline no se ejecutó. La admisión en J54 sigue condicionada a reproducir la ecuación original con pasos desiguales dentro del límite inicial de tres horas.

En [smoke.py](piloto_viabilidad/smoke.py#L74) la política solicita $q_i$ ejemplos, el muestreo comprueba que obtiene $q_i$, y una llamada local a `SGDClassifier.partial_fit` recorre una época sobre esos datos. La tasa es constante, `eta0=0.01`, con `shuffle=False`. Una llamada no equivale a un paso de minibatch: el SGD actualiza por muestra y la clasificación multiclase utiliza uno contra el resto. El ajuste inicial con peso cero prepara el modelo; hay que separar su contador de los pasos locales de ronda. Registrar ejemplos procesados y verificar el cómputo de pasos por clasificador, la regularización y el tratamiento del intercepto antes de equiparar este solver al SGD de referencia. El piloto pasa $q_i$ como peso de Flower; la fracción de datos locales del objetivo es 1/4 por cliente antes de seleccionar activos. La carga planificada puede cambiar sin cambiar esa fracción.

**Experimento propuesto, pendiente de admisión.** MEC+FedAvg frente a MEC+FedNova con el mismo plan MEC por ronda, participantes, ejemplos e índices en el mismo orden, inicialización, tasa, pesos estadísticos, particiones, semillas y reloj. Registrar $q_i$, ejemplos realmente procesados, pasos, $s_i$, pesos efectivos y escala global. Mantener el presupuesto común y variar solo la agregación. Documentar la diferencia respecto al FedAvg del piloto si se adoptan pesos por tamaño de partición. La utilidad de la normalización bajo estas condiciones es una pregunta experimental.

## Trazabilidad del borrador LaTeX

Por petición expresa de Ángel, Codex redactó el borrador inicial de la sección FedNova. Quedan pendientes la revisión personal de Ángel y la validación definitiva.

## Cierre documental · semana 7, día 4

Finalización real: 15/12/2026. Fecha nominal V3.1: 07/01/2027. Dedicación nominal: tres horas. Duración real sin registrar. La auditoría detectó que faltaba el divisor adicional de Flower. Se documentó la cancelación de la escala global, se comprobaron algebraicamente los dos ejemplos y se añadió la prueba obligatoria con pasos desiguales como criterio de admisión en J54. La reauditoría emitió APTO PARA CIERRE. FedNova sigue condicionado, con tres horas iniciales de integración. Siguen pendientes la revisión personal y validación del borrador, la licencia de reutilización, la compatibilidad Windows/CPU y las comprobaciones del solver, pesos y participación parcial descritas arriba.
