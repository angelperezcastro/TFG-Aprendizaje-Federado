# Jornada 37 · Procedencia y licencias (cerrada)

## Cierre documental

La última reauditoría independiente emitió NO APTO porque la tabla del inventario describía como temporal la sustitución de `default_rng`. La comprobación focalizada confirmó la ambigüedad y su corrección a sustitución en memoria sin restauración al finalizar run. El inventario y esta nota describen el mismo comportamiento. Se conserva el riesgo pendiente de J39 y la importación directa de Flower. El cierre se realiza por resolución documental del hallazgo residual, sin nuevo veredicto del auditor independiente. Fecha nominal 12/01/2027, fecha real 16/12/2026. Duración real no documentada.

`smoke.py` importa directamente `flwr.common`, además de usar Flower mediante el agregador de MetaCS-FL. En cada `run` reasigna `default_rng` sin restaurarlo. Las llamadas afectadas comparten el generador y consumen su estado secuencialmente. El posible efecto sobre el orden de ejecución y la reproducibilidad sigue sin verificarse. J39 comprobará su alcance, el aislamiento del RNG y la restauración del estado original.

Fecha real 16/12/2026. La revisión usa la evidencia de J31, el clon local y los metadatos de Flower instalados. HEAD inicial `26527b40e0262d95f2898387ea21f25de98a0fe5`. Se aplica `minimal-code`.

El [inventario central](../../third-party/inventario.md) registra origen, versión, rutas, uso, adaptaciones, licencias y obligaciones pendientes. El clon de MetaCS-FL confirma `v0.2.0`, commit `ecab759c95549dac7ca767ee1bde3c3c223b7ebb`, origen GitHub y árbol limpio. Se conserva el [texto original de CeCILL-C](../../third-party/MetaCS-FL-LICENSE.txt). El piloto sustituye un módulo en memoria y fija el generador de reparto, sin modificar los archivos originales. Flower se usa como dependencia instalada Apache-2.0. El cotejo de avisos específicos y NOTICE queda pendiente antes de redistribuir.

Los SHA-256 de `smoke.py` y `trace.json` coinciden con `SHA256SUMS`. `actualizar.py --check` pasó. Se mantienen pendientes la comparación de unidades de Oort en J39, la diferencia de grpcio documentada en J36 y la decisión condicional sobre FedNova y FedBalancer.

La revisión acotada de los diez archivos identificados no encontró avisos explícitos de licencia o copyright. La lista de archivos de Flower instalado no contiene `NOTICE`. El inventario concreta las diferencias verificables de la extracción y del generador, así como las condiciones a comprobar antes de redistribuir. La ausencia de avisos locales no acredita la procedencia completa de cada fragmento ni el contenido de otras distribuciones de Flower.
