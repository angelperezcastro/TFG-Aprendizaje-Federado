# J40 · Reproducción y casos límite del piloto base

Jornada 40 y semana 8 cerradas el 17/12/2026. Base bf453df30f5bfa0feb0a3613a31f9907ad8687bf. Se aplican minimal-code y experiment-audit.

## Criterios definidos antes de implementar las pruebas

- El piloto exige cuatro clientes con niveles 0–16. Listas vacías, capacidades negativas, nulas o insuficientes, dimensiones erróneas y velocidades no positivas o no finitas son entradas inválidas. Una selección vacía o con trabajo distinto de 32 debe fallar antes del ajuste. La disponibilidad dinámica queda fuera del ejecutor.
- La barrera local previa a Flower exige contribuciones con pesos enteros positivos que sumen 32. Se rechazan listas vacías, pesos inválidos, todas las contribuciones nulas y aportaciones incompletas. El ejecutor omite clientes inactivos. Se conserva la prueba del agregador externo con un peso cero junto a pesos positivos. La ponderación sigue siendo la suma de modelos multiplicados por sus ejemplos y dividida por 32.
- Oort debe emitir cuotas únicas por clase, disponibles y coherentes con el total. Un ajuste fallido o una actualización inválida interrumpe la simulación antes de registrar métricas. La recepción asíncrona, clientes ausentes, entregas tardías y rondas válidas sin actualización requieren definir el protocolo experimental con el tutor.
- Solo caben rondas completas, incluida la igualdad con el horizonte. Se conserva la exigencia histórica de al menos dos rondas del smoke test. Presupuesto insuficiente, tiempos no finitos o sin progreso y agotamiento del límite con presupuesto restante producen error. ECMTC debe rechazar una solución inviable antes de entrenar. Se prueban plazos y presupuestos sintéticos exclusivamente como casos de prueba.

## Reproducción desde la raíz

Windows 10 x64, Git, PowerShell, uv 0.12.15 y CPython 3.12.0. El repositorio incluye ejecutor, pruebas, configuración, uv.lock y trazas de referencia. El [inventario](../../third-party/inventario.md) identifica las funciones externas y sus avisos. Se necesita un clon local de confianza de [MetaCS-FL](https://github.com/alan-lira/metacs-fl) y cuatro IDX gzip de [Fashion-MNIST](https://github.com/zalandoresearch/fashion-mnist/tree/master/data/fashion). Para obtener el código externo en otro equipo se puede usar `git clone --depth 1 --branch v0.2.0 https://github.com/alan-lira/metacs-fl.git meta` y comprobar el commit. Obtener por separado los cuatro archivos originales de data/fashion, conservar sus nombres y cotejarlos antes de usarlos. En J40 se reutilizaron los archivos locales. Los MD5 coinciden con la [referencia usada en J31](../semana7/semana_07_dia_01.md). Los SHA-256 se calcularon en J40.

| Archivo | MD5 | SHA-256 |
|---|---|---|
| t10k-images-idx3-ubyte.gz | bef4ecab320f06d8554ea6380940ec79 | 346e55b948d973a97e58d2351dde16a484bd415d4595297633bb08f03db6a073 |
| t10k-labels-idx1-ubyte.gz | bb300cfdad3c16e7a12a480ee83cd310 | 67da17c76eaffca5446c3361aaab5c3cd6d1c2608764d35dfb1850b086bf8dd5 |
| train-images-idx3-ubyte.gz | 8d4fb7e6c68d591d4c3dfef9ec88bf0d | 3aede38d61863908ad78613f6a32ed271626dd12800ba2636569512369268a84 |
| train-labels-idx1-ubyte.gz | 25c81989df183df01b3e8a0aad5dffbe | a04f17134ac03560a47e3764e11b92fc97de4d1bfaf8ba1a3aa29af54cc90845 |

Desde el repositorio local, sustituir las dos rutas de recursos cuando proceda. El directorio temporal debe estar libre. Se usó el siguiente procedimiento, con los comandos externos a través de rtk proxy. Para probar los cambios de J40 desde la raíz actual se omite la extracción y el cambio de directorio y se usa el intérprete nuevo de la copia temporal.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:PYTHONDONTWRITEBYTECODE='1'
$env:PILOT_DATA=(Resolve-Path results/raw/pilotos/tfg-fl-c4c73fa9fabe4c08aec0b0888715a884).Path
$env:PILOT_META="$env:PILOT_DATA/meta"
git -C $env:PILOT_META rev-parse HEAD
git -C $env:PILOT_META status --short
Get-FileHash "$env:PILOT_META/LICENSE",research/third-party/MetaCS-FL-LICENSE.txt
Get-FileHash "$env:PILOT_DATA/*.gz"
$w="$env:TEMP/j40-bf453df"
New-Item -ItemType Directory -Path $w -ErrorAction Stop
git archive --format=zip -o "$w/src.zip" bf453df
python -B -m zipfile -e "$w/src.zip" "$w/src"
Set-Location "$w/src"
uv sync --locked --python 3.12.0 --link-mode copy
uv --no-cache lock --check --offline --python .venv/Scripts/python.exe
uv --no-cache run --no-sync --offline python -B -c "import sys,flwr,sklearn,numpy,psutil,platform;print(sys.executable,sys.version,platform.platform(),psutil.cpu_count(False),psutil.cpu_count(),psutil.virtual_memory())"
uv --no-cache run --no-sync --offline python -B -m pytest -q --tb=short
uv --no-cache run --no-sync --offline ruff check .
uv --no-cache run --no-sync --offline ruff format --check .
.venv/Scripts/python.exe -B scripts/piloto_j31.py --data-dir $env:PILOT_DATA --metacs-dir $env:PILOT_META --trace "$w/clean.json"
Get-FileHash "$w/clean.json"
```

La primera sincronización encontró la caché predeterminada inaccesible en el entorno restringido. Con acceso autorizado a la caché estándar, uv preparó 23 paquetes e instaló 39 en una nueva .venv en 18,4652077 s de pared, incluidas descargas de paquetes Python. Como alternativa se puede fijar `$env:UV_CACHE_DIR = Join-Path $w 'cache'` antes de sincronizar. El intérprete efectivo fue `%TEMP%/j40-bf453df/src/.venv/Scripts/python.exe`. Las [39 distribuciones](../../../results/pilotos/j40/packages.txt) coinciden con el lock tras normalizar guiones y subrayados. El clon limpio dio ecab759c95549dac7ca767ee1bde3c3c223b7ebb, etiqueta v0.2.0 y licencia CeCILL-C idéntica (SHA-256 f085ff7851470f371dabb1ecf13f88c33830f76f275d2a0042ef4f6430a50d53).

El código limpio superó 40 pruebas y 11 subpruebas, imports y Ruff. El ejecutor histórico en la copia y el de J40 anterior a las correcciones en el árbol de trabajo terminaron con código 0 y nueve líneas de salida cada uno. Las dos trazas y las tres repeticiones medidas coincidieron byte por byte con J39, SHA-256 `910a6d3261754ee76bee9669c4caa9dd15712e8df39584eea845cbcaab4742b4`. Usar un nombre nuevo si la traza ya existe. Si falla la importación, comprobar rutas y commit y abrir un proceso nuevo. Git avisó de permisos del ignore global. Se ocultó el perfil personal en los registros de stderr. La extracción ZIP emitió un aviso de runpy. Las pruebas y la reproducción verificaron el contenido utilizado.

## Mediciones y coste

Equipo AMD Ryzen 3 3100, 4 núcleos físicos y 8 lógicos, Windows 10 19045, 15,93 GiB visibles, unos 5,66 GiB disponibles en la comprobación previa. Ejecución CPU, un hilo de OpenBLAS, carga de fondo sin controlar. Las mediciones corresponden al ejecutor de bf453df en la copia limpia. Se inyectó [medir_piloto.py](../../../scripts/medir_piloto.py) por entrada estándar en tres procesos independientes desde la raíz extraída. El siguiente comando equivalente desde esa raíz toma el instrumento del árbol J40. Definir $instrumento con la ruta absoluta al archivo y elegir nombres nuevos.

```powershell
foreach ($i in 1..3) {
    $reloj = [Diagnostics.Stopwatch]::StartNew()
    Get-Content -Raw -Encoding utf8 $instrumento | .venv/Scripts/python.exe -B - --data-dir $env:PILOT_DATA --metacs-dir $env:PILOT_META --trace "$w/medida$i.json"
    $reloj.Elapsed.TotalSeconds
    Get-FileHash "$w/medida$i.json"
}
```

[Valores completos y salidas por repetición](../../../results/pilotos/j40/). El proceso padre midió con perf_counter desde antes de subprocess.run hasta la salida, incluida la lectura del instrumento. Dentro del proceso se midió desde main del instrumento hasta completar initialize, incluidas las importaciones del piloto. La ejecución comprende las ocho series y la escritura de la traza. psutil obtuvo los tiempos acumulados del proceso Python y el máximo de conjunto residente comunicado por Windows (peak_wset) al acabar el piloto. Una lectura final, sin muestreo periódico. Se excluyen procesos hijos de los contadores de CPU y RAM. Los valores de memoria corresponden al proceso completo.

| Magnitud | 1 | 2 | 3 | Mediana | Mínimo | Máximo |
|---|---:|---:|---:|---:|---:|---:|
| Pared completa (s) | 5,9233 | 5,7464 | 5,7701 | 5,7701 | 5,7464 | 5,9233 |
| Inicialización (s) | 4,8863 | 4,7102 | 4,7435 | 4,7435 | 4,7102 | 4,8863 |
| Ejecución (s) | 0,7760 | 0,7806 | 0,7735 | 0,7760 | 0,7735 | 0,7806 |
| CPU usuario (s) | 4,546875 | 4,09375 | 4,625 | 4,546875 | 4,09375 | 4,625 |
| CPU sistema (s) | 0,890625 | 1,09375 | 0,59375 | 0,890625 | 0,59375 | 1,09375 |
| Pico residente (MiB) | 138,883 | 139,469 | 139,199 | 139,199 | 138,883 | 139,469 |

Mediana de CPU total 5,21875 s. Dividir la mediana de ejecución por ocho da 0,097 s por combinación en promedio, excluido el arranque. Diez procesos secuenciales similares costarían unos 57,7 s de pared y 52,2 s de CPU con el entorno ya instalado. El pico observado orienta el dimensionamiento, sujeto al margen del sistema y la carga. No se midieron energía ni coste monetario. El tiempo virtual por serie es independiente del tiempo físico y coincide con [J39](semana_08_dia_04.md) en ambas particiones, con 4,634773 s en FedAvg, 4,80384 en MEC, 3,95096 en ECMTC y 4,235253 en Oort (valores abreviados).

## Auditoría técnica interna

Valoración interna previa a la auditoría independiente, **APTO CON LIMITACIONES** para el piloto secuencial Windows/CPU. Las 25 pruebas añadidas cubren las entradas y estados descritos arriba, incluido el rechazo anterior a Flower y el corte exacto o inmediatamente anterior a una frontera. Pasaron 65 pruebas y 11 subpruebas con el nuevo intérprete. Se conservan las comprobaciones anteriores bajo -O y de cuotas reales. Los controles locales se limitan al ejecutor propio. Se reutilizan las mismas fuentes externas y licencias.

El entorno y el código se reconstruyeron desde el lock y Git. Se reutilizaron datos y clon locales ya disponibles. La obtención autónoma en otra máquina queda por verificar. Linux y concurrencia siguen fuera de la validación. Se mantienen los perfiles sintéticos, la única configuración de semillas 42/43, cuatro clientes de 128 ejemplos, 200 ejemplos de prueba, 32 ejemplos por ronda y horizonte virtual de 5 s. Se mantienen los 10 Mbit/s provisionales ante la ambigüedad histórica del caudal y los 62.800 B de carga numérica. grpcio 1.86.1 difiere del 1.86.0 de J31. Persisten los dos avisos de protobuf sobre Python 3.14. FedNova y FedBalancer siguen condicionados. Los escenarios, la sincronía y el presupuesto definitivo requieren confirmación del tutor. Las estimaciones se limitan a esta escala y configuración.

### Contraste final

Para reproducir el lanzamiento exacto desde un proceso Python del entorno nuevo en src, con PROBE apuntando al instrumento y OUT a una carpeta vacía, se utilizó esta secuencia de medición. La captura guardó por separado stdout, stderr anonimizado y las métricas individuales.

```python
import os, subprocess, sys, time, json
from pathlib import Path
out = Path(os.environ["OUT"])
reference = Path("results/pilotos/j39/trace.json").read_bytes()
for i in range(1, 4):
    trace = out / f"trace{i}.json"
    args = [sys.executable, "-B", "-", "--data-dir", os.environ["PILOT_DATA"],
            "--metacs-dir", os.environ["PILOT_META"], "--trace", str(trace)]
    start = time.perf_counter()
    r = subprocess.run(args, input=Path(os.environ["PROBE"]).read_bytes(),
                       capture_output=True, check=True)
    wall = time.perf_counter() - start
    assert trace.read_bytes() == reference
    print(json.loads(r.stdout.splitlines()[-1]), wall)
```

Desde la raíz del árbol de trabajo J40, conservando las variables anteriores, usar el mismo entorno nuevo y una salida libre.

```powershell
$py="$w/src/.venv/Scripts/python.exe"
$ruff="$w/src/.venv/Scripts/ruff.exe"
& $py -B -m pytest -q --tb=short
& $ruff check .
& $ruff format --check .
uv --no-cache lock --check --offline --python $py
& $py -B scripts/piloto_j31.py --data-dir $env:PILOT_DATA --metacs-dir $env:PILOT_META --trace "$w/final.json"
Get-FileHash "$w/final.json"
python -B research/seguimiento/actualizar.py --check
git diff --check
```

Ruff, lock, seguimiento y diff pasaron. Los 39 registros coinciden con HEAD y sus fuentes existen. El cronograma original conserva su SHA-256 fijado y MetaCS-FL sigue limpio. J31 y J38 mantienen el SHA-256 e51750248c1f2a08fef45a72368f21c8e3fba9d50e3fb2df7916e0fe6e77dfec.

## Auditoría independiente y correcciones del 17/12/2026

El veredicto independiente fue **NO APTO PARA CIERRE**, con 0 críticos, 1 mayor y 3 menores. Se acreditaron seis reproducciones exactas previas, incluidas las cinco descritas arriba, la reconstrucción con los 39 paquetes coincidentes, la procedencia de MetaCS-FL y Fashion-MNIST y las mediciones y estadísticas. En la auditoría se observaron un hilo de OpenBLAS y ocho disponibles de OpenMP. Las mediciones corresponden exclusivamente a bf453df instrumentado. Se conservan sin repetirlas. La validación añadida lee los tensores antes de la agregación y su coste adicional no se ha cuantificado.

### H1 · Límite artificial de rondas (mayor)

Con FedAvg IID, semilla 42 y costes sintéticos por cliente de [2, 1, 1, 1] s, las primeras 31 rondas consumen 51 s. La 31 selecciona [0, 1] y cuesta 2 s. La siguiente selección de referencia [2, 1] costaría 1 s y cabría exactamente en 52 s. El ejecutor anterior utilizaba los 2 s ya consumidos para justificar la parada. Antes del cambio fallaron la regresión de 52 s y su comprobación bajo Python -O por faltar la excepción. Pasaron el caso de 51 s y la prueba de disponibilidad de H3.

El bucle usa `for ... else`. Al agotarse las 31 iteraciones con presupuesto restante lanza un error explícito. La igualdad con el horizonte es válida incluso en la ronda 31. Al alcanzar el horizonte se evita otra selección y si la siguiente ronda lo supera se descarta antes de entrenar. Las dos rondas mínimas son una condición exclusiva del smoke test. `test_variable_round_limit` compara con un generador independiente y verifica en ambos casos 31 selecciones, 62 ajustes locales de 16 ejemplos y restauración del estado de random. Se mantienen los casos de frontera, presupuesto insuficiente y exceso ordinario.

### H2 · Contribuciones (menor)

Antes del cambio se comprobaron directamente cinco aceptaciones indebidas, por duplicado, broadcasting, tensor extra, estado fallido y valor infinito. Las pruebas nuevas de H2 se ejecutaron después del cambio. El bucle local recorre una vez los clientes activos y ahora pasa sus índices. `aggregate_round` exige esos índices en orden, pesos enteros positivos iguales a los asignados y suma 32, estado OK, dos tensores finitos y formas exactas de coeficientes e intercepto según el modelo global. La comprobación de índices locales no autentica remitentes ni detecta una respuesta etiquetada fraudulentamente. Se admiten modelos idénticos de clientes distintos. En una futura parametrización convendrá centralizar el presupuesto de 32 ejemplos en una única fuente.

`test_reject_before_flower` sustituye el agregador por una función que hace fallar la prueba si se invoca. Cubre nueve defectos, incluidos cliente inactivo, tensor ausente, forma de intercepto, NaN e infinito. `test_weighted_round` verifica la media de [1, 7], [5, 3], [2, 6] con pesos 4, 12, 16 e interceptos 1, 3, 4. Se obtienen [3, 5] y 3,25 sin alterar índices, pesos ni tensores serializados.

### H3 · Disponibilidad por clase (menor)

`test_quota_exceeds_availability` fija 15 etiquetas de clase 0 en cada partición local y pide 16 de esa clase por cliente activo, exactamente su trabajo. La validación original rechaza las cuotas. Al sustituir solo en memoria `int(n) <= available[c]` por `int(n) <= 32` en simulate, la prueba falló porque el error procedía del muestreo sin reemplazo en lugar del control de cuotas. El proceso terminó sin guardar la mutación.

### H4 · Progreso (menor)

El README remite al [registro canónico](../../seguimiento/jornadas.csv). Sus 39 cierres coinciden con HEAD, con 117 horas nominales y 32,23 % de cobertura. La duración real acumulada sigue sin acreditarse.

### Comprobación local posterior

Pasaron 79 pruebas y 11 subpruebas, con dos avisos conocidos de protobuf. La selección focalizada pasó 26 casos con `pytest -q tests/test_piloto.py -k "variable_round_limit or boundary or horizon_failure or operational_checks or quota_exceeds or weighted_round or equal_models or reject_before_flower or invalid_replies"`. Pasaron Ruff check y format --check, uv lock --check, actualizar.py --check y git diff --check.

Con el intérprete reconstruido y el ejecutor corregido del árbol de trabajo, una ejecución adicional en un directorio temporal produjo las ocho combinaciones oficiales, 34 rondas en total (3, 8, 2 y 4 por partición en el orden FedAvg, MEC, ECMTC y Oort). La comparación directa de los 6.893 bytes con J39 dio igualdad, SHA-256 `910a6d3261754ee76bee9669c4caa9dd15712e8df39584eea845cbcaab4742b4`. Las tres trazas preservadas de J40 mantienen ese hash. Se verificaron también J31, J38, uv.lock, cronograma original y commit y estado limpio de MetaCS-FL.

La reauditoría independiente posterior concluyó APTO PARA CIERRE. La equivalencia se limita a la configuración probada. Sigue pendiente la reproducción autónoma en otro equipo. El tutor debe confirmar los escenarios y las reglas de sincronización, disponibilidad, entregas tardías y rondas sin contribuciones.

## Cierre definitivo · 17/12/2026

La auditoría inicial concluyó NO APTO PARA CIERRE, con 0 críticos, 1 mayor y 3 menores. La reauditoría independiente confirmó H1–H4 resueltos y emitió APTO PARA CIERRE con 0 críticos, 0 mayores y 0 menores. H1 corrigió el agotamiento de rondas, H2 validó las contribuciones, H3 detectó cuotas superiores a la disponibilidad y H4 actualizó el progreso.

Pasaron 79 pruebas, incluidas 68 del piloto, y 11 subpruebas. La reproducción independiente final coincidió byte por byte con J39 en ocho series y 34 rondas, con 6.893 bytes. Se acreditan ocho reproducciones exactas acumuladas en J40. Pasaron Ruff, lock, seguimiento y diff. Se verificaron los hashes históricos y los 39 cierres anteriores.

El hito técnico de la semana 8, «Piloto de cuatro métodos recuperado en un entorno fijado, con procedencia y tests», está alcanzado. La reproducción autónoma en otro equipo y la validación científica definitiva siguen pendientes. Se mantienen los perfiles sintéticos, una configuración de semillas, 10 Mbit/s provisionales, carga numérica, 32 ejemplos fijos, máximo de 31 rondas y mínimo de dos específicos del smoke test, ejecución secuencial sin protocolo distribuido, Linux sin acreditar, diferencia histórica de grpcio, avisos de protobuf y métodos FedNova y FedBalancer condicionales. Las decisiones científicas corresponden al tutor. Las mediciones pertenecen a bf453df instrumentado y el coste adicional de las validaciones sigue sin cuantificarse.
