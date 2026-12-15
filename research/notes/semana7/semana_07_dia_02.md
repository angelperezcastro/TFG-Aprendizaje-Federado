# J32 · MEC y ECMTC · Ficha de MEC y contexto común

Ángel comunica que completó el estudio conceptual y matemático y el ejercicio manual. El contraste siguiente ejecutó únicamente los dos planificadores con datos sintéticos. La [ficha de ECMTC](ecmtc.md) completa el ejercicio.

Ángel realizó el estudio conceptual y matemático de MEC y ECMTC y resolvió el ejercicio manual. Codex contrastó las implementaciones originales y redactó directamente los borradores iniciales de ambas secciones por petición expresa de Ángel. Quedan pendientes la revisión y validación personal de los borradores y el cotejo del artículo íntegro. Ángel conserva la responsabilidad científica y deberá declarar el uso de IA conforme a las normas aplicables y las indicaciones del tutor. No consta que el tutor haya autorizado este procedimiento.

## Fuente y alcance de la verificación

Alan L. Nunes, Cristina Boeres, Lúcia M. A. Drummond y Laércio L. Pilla (2024), *Optimal Time and Energy-Aware Client Selection Algorithms for Federated Learning on Heterogeneous Resources*, IEEE SBAC-PAD. El resumen editorial identifica ambos métodos. El resumen SC24 de los autores, p. 1, describe capacidades, costes, prioridades y programación dinámica. Las recurrencias que siguen se deducen del código. Quedan pendientes el cotejo con las ecuaciones numeradas, el pseudocódigo y las demostraciones del artículo íntegro. [Artículo y DOI](https://doi.org/10.1109/SBAC-PAD63648.2024.00021) · [Resumen de los autores](https://sc24.supercomputing.org/proceedings/poster/poster_files/post232s2-file3.pdf)

## Contrato común y papel en el TFG

Fuentes locales: módulos `meta/metacs_fl/task_scheduler/{mec,ecmtc}.py` del piloto preservado en `results/raw/pilotos/tfg-fl-c4c73fa9fabe4c08aec0b0888715a884/`, MetaCS-FL v0.2.0, commit `ecab759c95549dac7ca767ee1bde3c3c223b7ebb`. [Llamadas y configuración de J31](piloto_viabilidad/smoke.py).

| Símbolo | Argumento | Significado |
|---|---|---|
| $n,Q$ | `num_resources, num_tasks` | Clientes y total exacto de tareas en la ronda. |
| $A_i,x_i$ | `assignment_capacities[i]`, componente del vector devuelto | Cargas admisibles enteras no negativas y carga elegida. Se exige $x_i\in A_i$ y $\sum_i x_i=Q$. El cero permite omitir un cliente si está en su fila. |
| $P_i(j),E_i(j)$ | `time_costs[i][k], energy_costs[i][k]` | Tiempo y energía de la carga $j$, donde $k$ es la **posición** de $j$ en la fila de capacidades. Con cargas dispersas, $k$ y $j$ pueden diferir. Usar capacidades distintas, filas alineadas y costes finitos. |
| $D$ | `time_limit` | Plazo inclusivo de una ronda. En MEC se calcula internamente y en ECMTC es una entrada. |

El modelo acepta perfiles por carga. Los autores describen una evaluación con perfilado de clientes y medición de energía. En J31, en cambio, los cuatro perfiles son sintéticos: $P_i(j)=j/v_i+\mathbf{1}_{j>0}\,c$, $E_i(j)=jW_i/v_i$, con $c=2\cdot7850\cdot8/10^7$. La energía representa solo cómputo. El piloto pide 32 ejemplos con capacidades de 0 a 16, toma únicamente el vector del retorno y calcula la duración como el máximo de los tiempos asignados. El límite global de 5 s se aplica después, fuera de ambas funciones. Así se estudia la asignación del trabajo manteniendo común la agregación. Reproducir la campaña del artículo y validar el reloj son cuestiones abiertas.

## MEC · Minimal Makespan and Energy Consumption FL Schedule

Minimiza lexicográficamente $(\max_i P_i(x_i),\sum_i E_i(x_i))$. En `mec.py:4–56`, `min_max_time` calcula $M_i(t)$, el mínimo tiempo máximo para asignar exactamente $t$ tareas a los primeros $i$ clientes. Para el primero, $M_1(j)=P_1(j)$ en cargas admisibles hasta $Q$. El resto se inicializa a infinito. Para $i>1$:

$$M_i(t)=\min_{j\in A_i,\ j\le t}\max\{M_{i-1}(t-j),P_i(j)\}.$$

Con $D^*=M_n(Q)$, `min_sum_energy` (líneas 59–126) filtra $A'_i=\{j\in A_i:j\le Q,\ P_i(j)\le D^*\}$. Inicializa $S_1(j)=E_1(j)$ sobre ese conjunto, e infinito fuera. Para los demás clientes calcula

$$S_i(t)=\min_{j\in A'_i,\ j\le t}\{S_{i-1}(t-j)+E_i(j)\}.$$

En cada mejora estricta se guarda $j$. Para reconstruir, partir de $(n,Q)$, leer $x_i=j$ y retroceder a $(i-1,t-j)$. El primer pase también reserva una tabla de elecciones, aunque solo devuelve $D^*$. El envoltorio `mec` (líneas 129–167) devuelve **(asignación, tiempo, energía)**. Si el total es inalcanzable, se propagan infinitos y la reconstrucción sigue leyendo la tabla inicializada a cero. La ruta inviable de MEC se inspeccionó en código, sin ensayo separado.

**Coste de ambos métodos.** Para $a_i=|A_i|$, cada recorrido de estados cuesta a lo sumo $O(Q\sum_i a_i)$. Las búsquedas repetidas mediante `list(...).index(j)` añaden $O(\sum_i a_i^2)$. Con cargas únicas entre 0 y $Q$, el peor caso es $O(nQ^2)$ y el espacio auxiliar $O(nQ)$ para $Q\ge1$. Los dos pases sucesivos de MEC mantienen ese orden. Con filas generales, incluir además $O(\sum_i a_i)$ como cota para las listas auxiliares.

**Ejercicio comprobado.** Con $Q=8$, ambas filas de capacidades de 0 a 8 y $k=x_2$, el tiempo es $\max(8-k,3k)$ y la energía $40-3k$. El mínimo tiempo es 6 s, alcanzado en $k=2$. La llamada original devolvió **([6, 2], 6.0, 34.0)**. Se usó el entorno existente del piloto, CPython 3.12.0 y NumPy 2.1.3, con escritura de bytecode deshabilitada.

## Cierre formal · 15/12/2026

Semana 7, día 2. Fecha nominal: 05/01/2027. Dedicación nominal: tres horas. Duración real no documentada.

Se actualizó el contexto persistente a V3.1 tras la respuesta del tutor: aval al enfoque experimental, próximos escenarios y autorización para estudiar y comenzar la descripción de los algoritmos; índice pendiente de reestructuración. El [análisis de la plantilla](plantilla_latex_e_indice_provisional.md) orientó la creación de la infraestructura LaTeX. Esta ficha y la de ECMTC registran el estudio, el ejercicio manual y su contraste con las funciones originales. La autoría de los dos borradores iniciales y su revisión personal pendiente constan al inicio de esta nota.

La primera auditoría detectó carencias en la trazabilidad de la redacción asistida por IA y la documentación bibliográfica. Tras corregirlas, la reauditoría emitió APTO PARA CIERRE.

Además de la revisión personal, quedan pendientes el cotejo del artículo íntegro, la consolidación en Zotero, la compilación y revisión visual, y las comprobaciones de factibilidad, orden de retorno y sensibilidad de los desempates en coma flotante durante la integración. El tutor aún debe concretar los escenarios y confirmar la sincronía, el horizonte global y la selección definitiva de métodos.
