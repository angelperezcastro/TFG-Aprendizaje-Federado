# J32 · ECMTC · Minimal Energy Consumption and Makespan FL Schedule under Time Constraint

**Fuente.** Nunes, Boeres, Drummond y Pilla (2024), *Optimal Time and Energy-Aware Client Selection Algorithms for Federated Learning on Heterogeneous Resources*. [DOI](https://doi.org/10.1109/SBAC-PAD63648.2024.00021) · [Resumen primario SC24, p. 1](https://sc24.supercomputing.org/proceedings/poster/poster_files/post232s2-file3.pdf). Véase la [ficha común](semana_07_dia_02.md) para el commit, la ruta, los argumentos, la complejidad y la diferencia entre perfilado y simulación. La prioridad de objetivos concuerda con el resumen primario. La siguiente recurrencia se verificó en el módulo de MetaCS-FL; la numeración y la prueba del artículo íntegro quedan pendientes.

**Problema.** Dadas $Q$ tareas, elegir $x_i\in A_i$ con $\sum_i x_i=Q$ y $\max_i P_i(x_i)\le D$. Minimizar primero la energía total y, a igual energía, el tiempo máximo. En J31, $D=2{,}1$ s y el presupuesto global de la ejecución es distinto.

**Estado y recurrencia.** En `ecmtc.py:33–67` se filtran las cargas admisibles hasta $Q$ con tiempo como máximo $D$. El estado $(U_i(t),V_i(t))$ es el mejor par (energía, tiempo) para exactamente $t$ tareas con los primeros $i$ clientes. Para el primero se escribe $(E_1(j),P_1(j))$ en cada columna admisible y se deja $(\infty,\infty)$ en las restantes. Para cada carga filtrada $j\le t$ se considera

$$\big(U_{i-1}(t-j)+E_i(j),\ \max(V_{i-1}(t-j),P_i(j))\big).$$

Se conserva el mínimo lexicográfico. La igualdad de energías se comprueba mediante `==` entre valores de coma flotante. En empate completo permanece la primera elección recorrida. En las líneas 68–79 se retrocede desde $t=Q$, restando la carga guardada en cada fila. El retorno es **(asignación, energía, tiempo)**. En el caso denso el tiempo es $O(nQ^2)$ y el espacio auxiliar $O(nQ)$.

**Contraste manual con la función original.** Para el ejercicio común, $x_2=k$ y $x_1=8-k$. Son admisibles los enteros $0\le k\le8$ con $8-k\le D$ y $3k\le D$. Como $40-3k$ decrece, se elige el mayor $k$ factible.

| Plazo (s) | Deducción manual | Retorno observado |
|---:|---|---|
| 9 | $k=3$ | ([5, 3], 31.0, 9.0) |
| 6 | $k=2$ | ([6, 2], 34.0, 6.0) |
| 5 | Se necesitarían simultáneamente $k\ge3$ y $k\le1$. | ([0, 0], inf, inf) |
| 24 | $k=8$ | ([0, 8], 16.0, 24.0) |

**Riesgo para la integración.** La función reconstruye incluso cuando el estado terminal conserva costes infinitos. Para $D=5$ termina sin excepción y las cargas devueltas suman cero. El vector es un efecto de la tabla de elecciones inicializada a cero. No hay garantía de que toda instancia inviable devuelva exactamente ese vector. El piloto descarta los dos costes al tomar el elemento [0] y comprueba después la suma. En la integración quedan por validar finitud, pertenencia a cada fila, suma y plazo antes de usar cualquier asignación, y la sensibilidad de los desempates a la precisión de los perfiles. El ejemplo verifica el contrato en estas entradas, sin validar rendimiento federado ni una prueba general de optimalidad.
