# Inventario de código externo del piloto J31

## Cambios locales de J39

La tabla y la comparación inferior describen J31/J38. En [J39](../notes/semana8/semana_08_dia_04.md) el ejecutor convierte el caudal a bytes/s antes de entregarlo a Oort y al reloj común. Los 10 Mbit/s son la convención provisional de J39 ante la ambigüedad histórica del caudal. Limita la sustitución de `task_scheduler_util.default_rng` a cada simulación y restaura el estado de `random`. La entrada de `system_modeler_util` en `sys.modules` se sustituye solo durante la importación de Oort, que conserva las referencias a las funciones extraídas. La ruta del clon se añade a `sys.path` solo durante la carga. La inicialización exitosa se reutiliza para la misma pareja de rutas. Si se cambia de configuración o falla la carga, se necesita otro proceso. Las seis definiciones proceden del mismo commit de MetaCS-FL, sin cambios textuales. Se mantienen atribuciones y condiciones de redistribución descritas abajo.

## Referencia histórica

J38 incorpora al proyecto una copia operativa del ejecutor propio [piloto_j31.py](../../scripts/piloto_j31.py). Añade argumentos para rutas, comprobación del commit externo y escritura exclusiva de la traza. Los módulos de MetaCS-FL siguen en el clon externo y se mantienen los mismos estados y adaptaciones de la tabla.

`smoke.py` importa directamente `flwr.common` y utiliza Flower también mediante el agregador de MetaCS-FL.

En cada ejecución de `run`, `smoke.py` reasigna `default_rng` sin restaurar el valor original. Las llamadas afectadas comparten el generador y consumen su estado secuencialmente. Existe un riesgo aún no verificado de dependencia del orden y de reproducibilidad. J39 deberá comprobar el alcance del efecto, el aislamiento del RNG y la restauración del estado original.

J37, 16/12/2026. La licencia indicada para los archivos MetaCS-FL es la declarada en la raíz, sujeta a revisión de avisos y procedencia específica de cada archivo antes de redistribuir. Los módulos permanecen en el respaldo local, no se incorporan al proyecto versionado.

Origen común de las primeras filas: [MetaCS-FL v0.2.0, commit ecab759c95549dac7ca767ee1bde3c3c223b7ebb](https://github.com/alan-lira/metacs-fl/tree/ecab759c95549dac7ca767ee1bde3c3c223b7ebb/metacs_fl). El clon local confirma origen, etiqueta, commit y árbol limpio. Licencia declarada [CeCILL-C 1.0](MetaCS-FL-LICENSE.txt).

| Ruta original bajo `metacs_fl/` y componente | Uso en J31 y estado | Modificaciones en el piloto |
|---|---|---|
| `task_scheduler/mec.py`, `mec` | Asignación MEC, reutilizado | Ninguna en archivo |
| `task_scheduler/ecmtc.py`, `ecmtc` | Asignación ECMTC, reutilizado | Ninguna en archivo |
| `client_selector/random.py`, `Random` | Selección para FedAvg, reutilizado | Ninguna en archivo |
| `client_selector/oort.py`, `Oort` | Selección y asignación Oort adaptado, reutilizado | Configuración y datos sintéticos externos al módulo |
| `model_aggregator/flower_fed_avg.py`, `aggregate_parameters_with_fed_avg` | Agregación común, reutilizado | Ninguna en archivo |
| `utils/system_modeler_util.py`, seis funciones `calculate_download_time`, `calculate_upload_time`, `calculate_computation_time`, `calculate_total_floating_point_operations_i_r`, `convert_duration`, `estimate_transfer_time` | Cálculos para Oort, adaptado en memoria | Extracción por AST y módulo sustituto para evitar instrumentación Linux |
| `utils/task_scheduler_util.py` | Reparto por clase, adaptado en memoria | Sustitución en memoria sin restauración al finalizar run de `default_rng` por generador con semilla 43 |
| `task_scheduler/random.py`, `utils/client_selector_util.py`, `utils/logger_util.py` | Auxiliares importados por selectores, reutilizados | Ninguna en archivo |

El [script preservado](../notes/semana7/piloto_viabilidad/smoke.py) recoge las adaptaciones. La discrepancia bits/s frente a bytes/s de Oort sigue pendiente en J39.

## Comparación acotada de adaptaciones

- En [`system_modeler_util.py`](https://github.com/alan-lira/metacs-fl/blob/ecab759c95549dac7ca767ee1bde3c3c223b7ebb/metacs_fl/utils/system_modeler_util.py#L1128) las seis funciones empiezan en las líneas 1128, 1285, 1356, 1456, 1531 y 1551. En `smoke.py`, líneas 16–23, `ast.get_source_segment` obtiene directamente el texto de cada definición seleccionada y `exec` concatena esos segmentos sin modificaciones textuales, precedidos por `from __future__ import annotations` y `from math import ceil`. El contexto del módulo sí cambia: se omiten las demás definiciones e importaciones y se registra el módulo creado en `sys.modules`. Se trata de extracción y adaptación en tiempo de ejecución, no de un parche al archivo fuente.
- En [`task_scheduler_util.py`](https://github.com/alan-lira/metacs-fl/blob/ecab759c95549dac7ca767ee1bde3c3c223b7ebb/metacs_fl/utils/task_scheduler_util.py#L172), línea 4 se importa `default_rng` y la función de reparto aleatorio lo invoca sin argumentos en la línea 174. En `smoke.py`, líneas 47–48, se crea `draws` con semilla 43 y se asigna `ts.default_rng=lambda: draws`. El cambio afecta al nombre global del módulo en memoria y, por tanto, también a otras llamadas a ese nombre, como las de las líneas 212 y 259 si se ejecutan. El texto y el algoritmo originales permanecen intactos.

Se revisaron las cabeceras y el texto de los diez archivos identificados en el inventario buscando avisos de licencia, copyright, SPDX, autores y NOTICE. No se encontraron avisos explícitos en ellos. El repositorio declara CeCILL-C en su `LICENSE` de raíz, conservado junto a este inventario. Esta inspección acotada no determina por sí sola el origen de todo fragmento de terceros. Actualmente se conserva el texto y la atribución para la copia local y se documentan las adaptaciones. Antes de distribuir código o funciones extraídas deben comprobarse en particular las condiciones de CeCILL-C, artículos 5.2 y 5.3, sobre identificación de modificaciones, copia del acuerdo, avisos y acceso al código fuente según la forma de distribución.

Flower 1.21.0 es dependencia instalada, no código copiado. Sus metadatos locales declaran Apache-2.0. El piloto utiliza `flwr.common` y `flwr.server.strategy.aggregate` a través del agregador de MetaCS-FL. [Fuente de Flower 1.21.0](https://github.com/adap/flower/tree/v1.21.0). La lista de archivos de la distribución instalada no contiene rutas con `NOTICE` ni un archivo `LICENSE` de paquete identificable por nombre. Esta comprobación se limita a la instalación local y no acredita el contenido de todas las distribuciones originales. El uso local de la dependencia no implica que se esté redistribuyendo con el proyecto. Antes de redistribuir Flower hay que obtener y conservar el texto Apache-2.0 y cotejar los avisos de la distribución concreta, incluido NOTICE si existe, además de señalar modificaciones y conservar los avisos aplicables.

NumPy 2.1.3, scikit-learn 1.7.2 y psutil 7.1.0 son dependencias instaladas, con licencia principal BSD-3-Clause documentada en J31 y posibles avisos adicionales de distribución pendientes de cotejo. El script de J31 está versionado como evidencia y extrae código externo en ejecución, sin incorporar sus funciones como archivos fuente. El texto CeCILL-C se conserva aquí sin modificaciones. FedNova y FedBalancer son candidatos pendientes, no integrados. Antes de incorporar o redistribuir código hay que verificar licencias por archivo, atribuciones, NOTICE y modificaciones, así como sus condiciones de distribución. Esta revisión no constituye una conclusión jurídica definitiva.
