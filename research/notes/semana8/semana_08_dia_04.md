# J39 · Validación técnica del piloto

17/12/2026. Jornada abierta. Base `210d366b60b0eccc4f1d9f86c8bd2a79b035ae81`. Se aplicaron las skills locales minimal-code y experiment-audit. La validación técnica inicial se limitó al piloto secuencial en Windows. Los escenarios definitivos, la sincronía y el horizonte científico siguen sujetos al tutor. FedNova y FedBalancer continúan como candidatos.

## Diagnóstico y contrato de unidades

Se conserva la [configuración J38](semana_08_dia_03.md), salvo las correcciones técnicas. Se comparan las ocho series completas en el orden original, sin exclusiones. Fashion-MNIST local, 512 ejemplos repartidos entre cuatro clientes de 128, prueba de 200. Permutación IID y ordenación estable por clase tras permutar para non-IID. Semillas 42 y 43, 32 ejemplos por ronda, capacidades 0–16, plazo ECMTC y umbral inicial Oort 2,1 s, horizonte acumulado 5 s. Los ejemplos contabilizados incluyen repeticiones. El perfil sintético usa lote 1 y una época para estimar trabajo. El clasificador realiza una llamada a partial_fit por cliente activo y ronda.

El [ejecutor](../../../scripts/piloto_j31.py) adopta provisionalmente 10 Mbit/s como convención técnica de J39. J31 describió una posible incoherencia de unidades y J38 conservó el valor numérico de net sin resolver su significado. El código histórico admite una interpretación coherente de 10 000 000 B/s, equivalentes a 80 Mbit/s. La intención histórica de usar 10 Mbit/s queda indeterminada.

El modelo contiene 10 × 784 coeficientes y 10 interceptos float64. Son 7850 parámetros de 8 B y ocupan 62 800 B en ambos sentidos. La auditoría midió 63 056 B para los tensores serializados por Flower. El reloj modela exclusivamente los 62 800 B numéricos. En la rama de atributos precalculados, fpp_m expresa bytes por parámetro.

En MetaCS-FL v0.2.0, commit `ecab759c95549dac7ca767ee1bde3c3c223b7ebb`, [Oort](https://github.com/alan-lira/metacs-fl/blob/ecab759c95549dac7ca767ee1bde3c3c223b7ebb/metacs_fl/client_selector/oort.py#L97) copia los caudales a bw_down_i y bw_up_i. El [perfilador](https://github.com/alan-lira/metacs-fl/blob/ecab759c95549dac7ca767ee1bde3c3c223b7ebb/metacs_fl/utils/system_modeler_util.py#L1285) multiplica np_m por fpp_m en descarga y subida de entrenamiento. Divide bytes por bytes/s y suma ACK × RTT en segundos. RTT, ACK y cargas auxiliares son cero. El perfil de 16 ejemplos escala por FLOPs a k/v segundos.

J38 calculaba 2 × 7850 × 8 / 10⁷ = 0,01256 s. Oort recibía 10⁷ B/s y obtenía el mismo coste de comunicación. La auditoría confirmó la coincidencia numérica histórica para las cargas positivas del piloto. J39 convierte una sola vez de 10 Mbit/s a 1 250 000 B/s. El caudal efectivo se reduce a un octavo del utilizado al interpretar J38 en B/s. Cada sentido requiere 62 800 / 1 250 000 = 0,05024 s. El intercambio suma 0,10048 s, un aumento de 0,08792 s. Para un ejemplo a 32 ejemplos/s, el total pasa de 0,04381 a 0,13173 s, con 0,03125 s de cómputo. El factor ocho corresponde solo al intercambio. El reloj contabiliza el máximo de k/v + 0,10048 entre activos y cero para inactivos. La matriz interna de Oort incluye comunicación incluso en la columna cero. Se cotejaron las cargas positivas y se conserva la semántica interna del selector. Solo se acumulan rondas completas que caben en el horizonte.

## Aislamiento y pruebas

Antes de corregir, se separaron inicialización, run y CLI para probar la lógica de J38. Con `uv --no-cache run --offline --no-sync python -B -m pytest -q tests --tb=short` fallaron 3 de 14 casos. test_units observó 0,04381 frente a 0,13173 s. test_restore falló tanto en salida normal como con interrupción inducida. La permutación inversa pasó ya entonces. El auditor reconstruyó los tres comportamientos desde el código histórico. La instantánea intermedia de los tests y su salida íntegra no forman parte de la evidencia revisada, por lo que la ejecución literal de los 14 casos iniciales queda sin certificar.

El nombre global de [task_scheduler_util](https://github.com/alan-lira/metacs-fl/blob/ecab759c95549dac7ca767ee1bde3c3c223b7ebb/metacs_fl/utils/task_scheduler_util.py#L174) persistía tras run. Las funciones distribute_tasks_with_random_approach, distribute_tasks_with_locally_balanced_approach y distribute_tasks_with_globally_balanced_approach resuelven ese nombre en líneas 174, 212 y 259. Si se invocan, consumen secuencialmente el mismo generador. El piloto utiliza el reparto aleatorio. Cada run ya reiniciaba la semilla 43. El auxiliar externo carece de parámetro de inyección, por lo que patch.object limita el cambio a la simulación y finally restaura el estado de random de Python. El generador local de muestreo sigue con 42. El orden normal e inverso dieron igualdad exacta de objetos y Oort non-IID coincidió además en proceso independiente. La sustitución global sigue siendo inadecuada para ejecuciones concurrentes.

Se cotejó el AST de las seis definiciones extraídas con el original, sin diferencias. Se conservan las anotaciones diferidas y ceil. Las pruebas ejercitan conversión de duración, transferencia, FLOPs, descarga, subida y cómputo en las ramas del piloto. Se restaura la entrada del perfilador en sys.modules tras importar Oort. Oort conserva referencias a las funciones extraídas. La extracción por exec evita cargar instrumentación Linux y justifica la excepción local S102. Se verifica el commit y el diff de fuentes rastreadas del clon de confianza. Otras ramas del perfilador pueden requerir símbolos adicionales. Si falta peak_wset se informa de indisponibilidad. Linux y el perfilador completo siguen sin probar.

Las [pruebas](../../../tests/test_piloto.py) comprueban tipos, dimensiones, velocidades, capacidades, cuotas por clase, clientes efectivos mediante sus imágenes, conservación del trabajo y makespan. Para agregación con pesos 1 y 3, ([1,7] + 3[5,3])/4 = [4,4]. Un peso cero no altera el resultado. Se verifica la conservación de entradas y el ejecutor omite clientes inactivos. Se enumeran las asignaciones factibles con costes calculados independientemente para minimizar lexicográficamente tiempo y energía en MEC, y energía y tiempo bajo plazo en ECMTC. Se usa tolerancia absoluta 1e-14 s en las matrices por el orden de las sumas flotantes. Las comparaciones de trazas usan igualdad exacta.

## Resultados J38 → J39

Cada celda muestra el cambio o el valor común. Activos por ronda. Métricas finales sin redondear.

| Serie | Rondas | Activos | Ejemplos | Tiempo virtual (s) | Accuracy | Loss |
|---|---|---|---|---|---|---|
| IID FedAvg | 3 | 2 | 96 | 4.371013333333333 → 4.634773333333333 | 0.435 | 1.77716863900904 |
| IID MEC | 9 → 8 | 4 | 288 → 256 | 4.61304 → 4.80384 | 0.63 → 0.55 | 1.4705336214310836 → 1.5705009044480431 |
| IID ECMTC | 2 | 2 → 3 | 64 | 4.02512 → 3.95096 | 0.135 → 0.27 | 2.0920406194143752 → 2.1066271812507233 |
| IID Oort | 4 | 4,2,2,2 | 128 | 3.883573333333333 → 4.235253333333333 | 0.48 | 1.7581732829743189 |
| non-IID FedAvg | 3 | 2 | 96 | 4.371013333333333 → 4.634773333333333 | 0.34 | 1.9672087148023496 |
| non-IID MEC | 9 → 8 | 4 | 288 → 256 | 4.61304 → 4.80384 | 0.4 → 0.35 | 1.7393374556460934 → 1.867812000591071 |
| non-IID ECMTC | 2 | 2 → 3 | 64 | 4.02512 → 3.95096 | 0.33 → 0.27 | 2.47662004593215 → 2.507285240805536 |
| non-IID Oort | 4 | 4,2,2,2 | 128 | 3.883573333333333 → 4.235253333333333 | 0.26 | 1.9418217024800515 |

En ambas particiones FedAvg y Oort conservan todas las asignaciones y métricas salvo tiempo. MEC conserva [14,8,4,6] y las métricas de las ocho rondas comunes. Nueve rondas a 0,60048 s supondrían 5,40432 s. En ECMTC [0,0,16,16] exigiría 2,10048 s al cliente de 8 ejemplos/s. En ambas rondas cambia a [0,1,15,16]. El control test_historical_clock restituye únicamente la matriz temporal y los caudales históricos con el aislamiento actual y reproduce los ocho JSON deserializados de J38. Esto respalda la atribución al reloj en este escenario. El trabajo acumulado difiere entre políticas. Una semilla y este presupuesto no permiten concluir superioridad.

SHA-256 [J38](../../../results/pilotos/j38/trace.json) `e51750248c1f2a08fef45a72368f21c8e3fba9d50e3fb2df7916e0fe6e77dfec`. [J39](../../../results/pilotos/j39/trace.json) `910a6d3261754ee76bee9669c4caa9dd15712e8df39584eea845cbcaab4742b4`. Los bytes difieren. Ambas ejecuciones terminaron con código 0. J38 tuvo stderr vacío. J39 registró una advertencia de permisos del ignore global de Git al verificar el clon. El [stderr publicado localmente](../../../results/pilotos/j39/stderr.txt) oculta la ruta personal y el original se conserva en results/raw/j39/stderr.txt. [stdout](../../../results/pilotos/j39/stdout.txt) registra tiempo físico por combinación y pico de 140,078125 MiB. No se midió tiempo de CPU.

## Auditoría independiente y resolución de los hallazgos

Veredicto recibido **APTO CON CORRECCIONES MENORES**. La auditoría registró 0 críticos, 0 mayores y 4 menores. La resolución se verificó localmente y queda pendiente su comprobación independiente. J39 sigue abierta.

| Hallazgo | Resolución |
|---|---|
| M1. Unidad histórica ambigua | Se documentan el caudal efectivo histórico, la convención provisional y los tamaños numérico y serializado. |
| M2. Estado residual al importar | Se restaura sys.path incluso si la importación falla. La misma pareja de rutas resueltas reutiliza una inicialización exitosa y conserva las referencias de Oort. Una configuración distinta o un fallo durante la carga requiere un proceso nuevo. |
| M3. Cuotas entrenadas | En IID y non-IID se comparan las cuotas emitidas con un recuento independiente de las etiquetas recibidas por partial_fit, por cliente y ronda. |
| M4. Invariantes operativas | Se comprueban mediante excepciones la asignación, el muestreo, los parámetros agregados y el horizonte. Se inyectan fallos en un proceso con Python -O. |

Una inicialización nueva requiere que MetaCS-FL aún no esté importado. Las importaciones correctas quedan en la caché estándar de Python y la carga secuencial usa una configuración por proceso. Las pruebas cubren inicialización normal, repetición, rechazo de rutas incompatibles, excepción inducida, restauración de rutas y coherencia de las referencias. El piloto ejecuta Oort con la ruta ya restaurada.

La auditoría enumeró las 3.281 asignaciones que conservan 32 ejemplos con capacidades de 0 a 16 mediante aritmética racional. El óptimo lexicográfico de MEC es [14,8,4,6] en ambos contratos. En ECMTC son admisibles las 3.281 asignaciones históricas y 3.128 con el contrato nuevo. Los óptimos únicos son [0,0,16,16] y [0,1,15,16], respectivamente.

| Ejecutor auditado | Contrato histórico | Contrato de J39 |
|---|---|---|
| Histórico | Ocho series iguales a J38 | Ocho series iguales a J39 |
| J39 previo a la resolución | Ocho series iguales a J38 | Ocho series iguales a J39 |

En el control cruzado, el auditor sustituyó únicamente la matriz temporal y los caudales. La igualdad corresponde a los objetos deserializados. La comparación atribuye las diferencias observadas al cambio de contrato temporal dentro del escenario ensayado.

## Reproducción desde la raíz

Windows 10 x64, Ryzen 3 3100, CPython 3.12.0, uv 0.12.15. Se añadieron pytest 9.2.0 y Ruff 0.17.7 mediante `uv add --dev pytest ruff --python .venv/Scripts/python.exe`. Únicas altas transitivas iniconfig 2.3.1, packaging 26.4 y pluggy 1.7.0. Se conservan todas las versiones previas, incluido grpcio 1.86.1 frente a 1.86.0 en J31. SHA-256 local de uv.lock `f6b4e94d2e0a31caac137fdd24fd8df1618dcb76b877289db575fc27e245965c`.

Con el entorno sincronizado, datos y clon locales, utilizar una carpeta de salida nueva. El directorio registrado fue results/pilotos/j39.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$backup='results/raw/pilotos/tfg-fl-c4c73fa9fabe4c08aec0b0888715a884'
$out='results/raw/j39-repeticion'
New-Item -ItemType Directory -Path $out -ErrorAction Stop | Out-Null
uv --no-cache run --no-sync --offline python -B -m pytest -q --tb=short
uv --no-cache run --no-sync --offline ruff check .
uv --no-cache run --no-sync --offline ruff format --check .
uv --no-cache lock --check --offline --python .venv/Scripts/python.exe
uv --no-cache run --offline --no-sync python -B scripts/piloto_j31.py --data-dir $backup --metacs-dir "$backup/meta" --trace "$out/trace.json" 1> "$out/stdout.txt" 2> "$out/stderr.txt"
$LASTEXITCODE
python -B research/seguimiento/actualizar.py --check
git diff --check
```

La validación inicial superó 37 pruebas. Tras resolver los hallazgos pasaron 40 pruebas (29 del piloto y 11 de seguimiento) y 11 subpruebas. Pasaron Ruff check, Ruff format --check, uv lock --check, actualizar.py --check y git diff --check. En un control en memoria, cambiar todas las etiquetas de entrenamiento conservando el número de ejemplos hizo fallar la comparación de cuotas para ambas particiones. La repetición de las ocho combinaciones en un directorio temporal produjo una traza idéntica byte por byte a la existente de J39. Los SHA-256 originales de J31 y J38 coincidieron con los registrados. Pytest registró dos DeprecationWarning de protobuf sobre MessageMapContainer y ScalarMapContainer en Python 3.14. Ruff comprueba scripts y tests del piloto, fuera de las evidencias históricas y del seguimiento preexistente. Se conserva la auditoría de entorno limpio para J40.

### SHA-256 de los archivos actualizados

| Archivo | SHA-256 local |
|---|---|
| `scripts/piloto_j31.py` | `8305be6fcda05da7c3cdf94a572d7e8763b11f7de2708dbb184bbaa6de3938e1` |
| `tests/test_piloto.py` | `f13e5c03858b38f0c32b2367b001ba7f89fc9c47d6e060c61c7d9cdc524d0701` |
| `research/third-party/inventario.md` | `46d3ead787d3a0474b463dd6068a54546cbc8fbedc70dcd1104a4e76c4d561aa` |


## Cierre definitivo · 2026-12-17

Auditoría original APTO CON CORRECCIONES MENORES, con 0 críticos, 0 mayores y 4 menores. La reauditoría independiente definitiva concluyó APTO PARA CIERRE, con 0 críticos, 0 mayores y 0 menores. M1–M4 quedaron resueltos y verificados.

Se superaron 40 pruebas y 11 subpruebas. La reproducción independiente de las ocho combinaciones coincidió byte por byte con J39. La auditoría enumeró 3.281 asignaciones mediante aritmética racional y contrastó los ejecutores históricos y actuales con ambos contratos temporales. La ejecución literal de los 14 tests iniciales carece de una transcripción íntegra verificable.

Se mantienen los 10 Mbit/s como convención provisional ante la ambigüedad histórica del ancho de banda. La comunicación modela la carga numérica. Linux sigue sin verificar. La ejecución es secuencial y un fallo de inicialización requiere un proceso nuevo. Persiste la diferencia histórica de grpcio y se conocen dos avisos de protobuf. Los escenarios definitivos dependen del tutor. FedNova y FedBalancer siguen siendo condicionales. La auditoría de entorno limpio corresponde a J40.

J39 cerrada. Duración nominal de 3 horas. Duración real sin documentar.
