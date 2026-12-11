# Jornada 31 · Bloque 2 · Evidencia del piloto

Fecha real 11/12/2026 y nominal 04/01/2027. Jornada cerrada documentalmente. Esta revisión es documental y no incluye una repetición del piloto.

## Evidencias y procedencia

Las copias de [smoke.py](piloto_viabilidad/smoke.py) y [trace.json](piloto_viabilidad/trace.json) proceden de `%TEMP%/tfg-fl-c4c73fa9fabe4c08aec0b0888715a884/`. Sus bytes coinciden con los originales y sus hashes figuran en [SHA256SUMS](piloto_viabilidad/SHA256SUMS). Git conserva los finales de línea originales mediante `.gitattributes`. La revisión de ambos archivos no detectó secretos, rutas personales ni datos personales. El respaldo íntegro permanece en `results/raw/pilotos/tfg-fl-c4c73fa9fabe4c08aec0b0888715a884/`, excluido por Git.

El clon local de [MetaCS-FL](https://github.com/alan-lira/metacs-fl) apunta a la etiqueta `v0.2.0`, commit `ecab759c95549dac7ca767ee1bde3c3c223b7ebb`, con árbol de trabajo limpio. El piloto importa MEC y ECMTC de `metacs_fl/task_scheduler/`, Oort y el selector aleatorio de `metacs_fl/client_selector/` y el agregador ponderado de `metacs_fl/model_aggregator/flower_fed_avg.py` para las cuatro políticas. El script extrae seis funciones del módulo de perfilado de MetaCS-FL mediante AST y sustituye ese módulo en memoria. También fija el generador del reparto por clase en memoria. El clon externo y las funciones auxiliares permanecen fuera del conjunto versionable.

Licencias verificadas en los materiales consultados. MetaCS-FL declara CeCILL-C 1.0 en su archivo `LICENSE`. Flower 1.21.0 declara Apache-2.0. NumPy, scikit-learn y psutil tienen licencia principal BSD de tres cláusulas en sus distribuciones. El repositorio de Fashion-MNIST declara MIT y el de Oort original Apache-2.0. Antes de redistribuir código externo o sus modificaciones habrá que cotejar los avisos y las condiciones de la licencia aplicable. [CeCILL-C](https://spdx.org/licenses/CECILL-C.html) · [Fashion-MNIST](https://github.com/zalandoresearch/fashion-mnist/blob/master/LICENSE) · [Oort original](https://github.com/SymbioticLab/Oort)

## Entorno y reproducción preliminar

**Comprobado en los archivos locales.** `pyvenv.cfg` registra CPython 3.12.0 y uv 0.12.15. Los metadatos de instalación registran NumPy 2.1.3, scikit-learn 1.7.2, Flower 1.21.0 y psutil 7.1.0. Entre las transitivas observadas figuran SciPy 1.18.1, joblib 1.6.0, threadpoolctl 3.8.0, grpcio 1.86.0 y protobuf 4.25.9. Los cuatro archivos IDX comprimidos coinciden por MD5 con la lista de Fashion-MNIST de torchvision. [Lista de referencia](https://github.com/pytorch/vision/blob/main/torchvision/datasets/mnist.py#L1625)

**Comandos reportados, pendientes de cotejo con una transcripción de terminal.** La p. 38 de la planificación V3.0 recoge los siguientes comandos. La instalación se presenta en una sola línea, uniendo las líneas del texto maquetado. La presencia del clon, el entorno y la traza respalda sus artefactos, pero no verifica la invocación exacta ni el valor efectivo de la variable de entorno.

```powershell
git clone --depth 1 --branch v0.2.0 https://github.com/alan-lira/metacs-fl meta
uv venv --python 3.12 .venv
uv pip install --only-binary :all: --python .venv/Scripts/python.exe numpy==2.1.3 scikit-learn==1.7.2 flwr==1.21.0 psutil==7.1.0
$env:OPENBLAS_NUM_THREADS='1'
.venv/Scripts/python -B smoke.py
```

**Reproducción futura, procedimiento reconstruido.** Preparar una carpeta de trabajo separada con una copia de `smoke.py`, el clon `meta/` en el commit indicado y los cuatro archivos IDX de Fashion-MNIST. Verificar CPython y las dependencias, fijar también las transitivas y guardar stdout, stderr y código de salida. Usar la carpeta separada porque el script escribe `trace.json` junto a sí mismo. Comparar después las asignaciones y métricas por ronda con la traza archivada. El procedimiento, las versiones efectivamente cargadas en el proceso original y la equivalencia de un entorno nuevo siguen pendientes de verificación.

## Configuración y resultados extraídos

Cuatro clientes con 128 ejemplos cada uno, formados a partir de los primeros 512 ejemplos de entrenamiento y evaluados sobre los primeros 200 de prueba. IID es una partición por permutación y non-IID ordena por clase antes de dividir. Se usa `SGDClassifier` con pérdida logística, tasa constante 0,01 y agregación ponderada por ejemplos. Cada ronda asigna 32 ejemplos en total, con un máximo de 16 por cliente. Las velocidades simuladas son 32, 16, 8 y 12 ejemplos/s, con potencias de cómputo de 9, 2, 0,5 y 1 W. El coste virtual de ronda es el máximo de los tiempos por cliente, que incluyen cómputo y un término fijo de comunicación para clientes activos. El presupuesto global es de **5 s virtuales**. El parámetro de **2,1 s** actúa como plazo de ECMTC y umbral inicial del *pacer* de Oort, que puede cambiar.

Cada fila toma `time`, `accuracy` y `loss` de la última ronda registrada. El número de clientes se deduce de la longitud de `work` y los activos de sus entradas positivas. El JSON carece de campos de errores o advertencias en las ocho series.

| Política | Partición | Rondas | Tiempo virtual (s) | Accuracy | Loss | Clientes / activos por ronda |
|---|---|---:|---:|---:|---:|---:|
| FedAvg | IID | 3 | 4,371013 | 0,435 | 1,777169 | 4 / 2 |
| MEC | IID | 9 | 4,613040 | 0,630 | 1,470534 | 4 / 4 |
| ECMTC | IID | 2 | 4,025120 | 0,135 | 2,092041 | 4 / 2 |
| Oort adaptado | IID | 4 | 3,883573 | 0,480 | 1,758173 | 4 / 2–4 |
| FedAvg | non-IID | 3 | 4,371013 | 0,340 | 1,967209 | 4 / 2 |
| MEC | non-IID | 9 | 4,613040 | 0,400 | 1,739337 | 4 / 4 |
| ECMTC | non-IID | 2 | 4,025120 | 0,330 | 2,476620 | 4 / 2 |
| Oort adaptado | non-IID | 4 | 3,883573 | 0,260 | 1,941822 | 4 / 2–4 |

## Límites

- El reloj virtual omite el coste del selector, la agregación, la evaluación y la orquestación, además de la latencia y la contención reales de red. La energía modelada cubre cómputo. El tiempo físico de pared se enviaba a stdout con `perf_counter` y no se conserva en el JSON. No se midió tiempo de CPU en el código inspeccionado.
- Oort usa la adaptación `binary` de MetaCS-FL. Conserva una estrategia de exploración y explotación con *pacer*, añade asignación por programación dinámica y muestreo local según cuotas por clase. El piloto usa pérdida previa al entrenamiento en su realimentación. Falta validar la comparabilidad entre el coste interno de Oort y el reloj común, en particular las unidades de ancho de banda. [Oort original, §4 y algoritmo 1](https://www.usenix.org/system/files/osdi21-lai.pdf)
- El perfilador original usa `sched_setaffinity` y rutas Linux `/proc` y `/sys`. La sustitución en memoria permitió aislar cálculos del perfilado, pero la ejecución distribuida y el perfilado completo en Windows siguen sin validar.
- El código fija la semilla 42 para las particiones, los selectores y el clasificador, y la 43 para el reparto por clases. El consumo del generador de muestreo local cambia según la política. Se conserva una sola traza por combinación, sin índices de partición, réplicas ni conjunto de validación separado. Las diferencias de exactitud y pérdida son descriptivas de este piloto.

## Comprobaciones de Git

`git check-ignore` dejó visibles las cinco altas. La comparación de `git hash-object` con y sin filtros dio el mismo identificador para cada original copiado. `git diff --check` pasó para los cambios versionados existentes. Los nuevos archivos quedaron sin añadir al índice. El único cambio previo en un archivo versionado es el registro del bloque 1 en `research/decisions.md`.

## Cierre documental

La auditoría independiente fue **APTO**, sin hallazgos críticos. El cierre se registra con fecha real 11/12/2026 y nominal 04/01/2027. Cobertura de 31/121 jornadas (25,62 %). La duración real de la jornada no se midió.

Durante la integración y validación se cotejará la posible inconsistencia de unidades de Oort. El reloj común calcula la comunicación dividiendo una cantidad en bits por `net`, mientras el perfil de Oort recibe el mismo valor numérico en campos de bytes/s. El hallazgo queda abierto y la traza preservada conserva su carácter descriptivo.
