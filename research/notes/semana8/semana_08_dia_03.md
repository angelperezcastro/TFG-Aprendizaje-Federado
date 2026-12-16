# Jornada 38 · Traslado y reproducción del piloto J31 (cerrada)

Fecha real 16/12/2026. HEAD de partida `f81e3979b17a43512c486da365a7078dd824dc8d`. Se aplicó `minimal-code`.

## Cierre documental

Auditoría independiente **APTO**, sin hallazgos críticos, mayores ni menores. Las ocho combinaciones reprodujeron exactamente las trazas de J31 en la configuración probada, con SHA-256 `e51750248c1f2a08fef45a72368f21c8e3fba9d50e3fb2df7916e0fe6e77dfec`. La coincidencia no establece validación científica definitiva. Fecha nominal 13/01/2027 y cierre real 16/12/2026. Duración real no documentada. Se conservan los pendientes de J39 y la diferencia de grpcio descritos abajo.

El [ejecutor operativo](../../../scripts/piloto_j31.py) traslada el [script original](../semana7/piloto_viabilidad/smoke.py). El diff entre ambos se limita a atribución, argumentos, verificación del commit de MetaCS-FL y escritura exclusiva en la ruta indicada. El clon local de MetaCS-FL v0.2.0 se usa en `ecab759c95549dac7ca767ee1bde3c3c223b7ebb`, con archivos rastreados sin cambios. Las funciones externas se reutilizan desde el clon conforme al [inventario de terceros](../../third-party/inventario.md).

La configuración de referencia está en el script original. Se leen 512 ejemplos de entrenamiento y 200 de prueba, normalizados por 255. Se mantienen cuatro clientes de 128 ejemplos cada uno, con permutación IID y ordenación estable por clase después de permutar para non-IID. El piloto pide 32 ejemplos por ronda, con capacidades 0–16 por cliente, horizonte virtual de 5 s y hasta 31 intentos de ronda. Las velocidades son 32, 16, 8 y 12 ejemplos/s, potencias 9, 2, 0,5 y 1 W, ancho de banda numérico 1e7 y 7850 parámetros. Se mantienen los perfiles de Oort, el umbral inicial de Oort y plazo de ECMTC de 2,1 s, la fracción FedAvg de 0,5 y el agregador ponderado por ejemplos. El modelo es SGDClassifier con pérdida logística, tasa constante 0,01 y sin barajado interno. Se usa semilla 42 para particiones, muestreo, selectores y clasificador según el original, y 43 para el reparto por clases.

Desde la raíz, con el entorno de J36 ya sincronizado. Utilizar un directorio de salida nuevo para cada reproducción.

```powershell
$backup = 'results/raw/pilotos/tfg-fl-c4c73fa9fabe4c08aec0b0888715a884'
$salida = 'results/raw/j38-reproduccion'
New-Item -ItemType Directory -Path $salida -ErrorAction Stop | Out-Null
$env:OPENBLAS_NUM_THREADS = '1'
uv --no-cache lock --check --offline --python .venv/Scripts/python.exe
uv --no-cache run --no-sync --offline python -B scripts/piloto_j31.py --data-dir $backup --metacs-dir "$backup/meta" --trace "$salida/trace.json" 1> "$salida/stdout.txt" 2> "$salida/stderr.txt"
$LASTEXITCODE
Get-FileHash research/notes/semana7/piloto_viabilidad/trace.json,"$salida/trace.json" -Algorithm SHA256
```

La ejecución registrada utilizó `results/pilotos/j38/` y guardó [trace.json](../../../results/pilotos/j38/trace.json), [stdout.txt](../../../results/pilotos/j38/stdout.txt) y [stderr.txt](../../../results/pilotos/j38/stderr.txt). Código de salida 0 y stderr vacío. La traza original no registra errores ni advertencias y no hay transcript original para comparar los canales de consola.

Primero se compararon los SHA-256 íntegros de ambas trazas. Los dos son `e51750248c1f2a08fef45a72368f21c8e3fba9d50e3fb2df7916e0fe6e77dfec`. Los bytes y el orden coinciden. Al comparar además cada ronda, coinciden el vector de asignación, la participación derivada, los ejemplos procesados, el tiempo virtual, accuracy y loss. Los valores siguientes son exactos y comunes a J31 y J38. Los ejemplos cuentan procesamientos, incluidos posibles repetidos.

| Combinación en orden | Rondas J31/J38 | Clientes activos por ronda | Ejemplos | Tiempo virtual final (s) | Accuracy final | Loss final |
|---|---:|---|---:|---:|---:|---:|
| IID/FedAvg | 3/3 | 2, 2, 2 | 96 | 4.371013333333333 | 0.435 | 1.77716863900904 |
| IID/MEC | 9/9 | 4 en cada ronda | 288 | 4.61304 | 0.63 | 1.4705336214310836 |
| IID/ECMTC | 2/2 | 2, 2 | 64 | 4.02512 | 0.135 | 2.0920406194143752 |
| IID/Oort | 4/4 | 4, 2, 2, 2 | 128 | 3.883573333333333 | 0.48 | 1.7581732829743189 |
| nonIID/FedAvg | 3/3 | 2, 2, 2 | 96 | 4.371013333333333 | 0.34 | 1.9672087148023496 |
| nonIID/MEC | 9/9 | 4 en cada ronda | 288 | 4.61304 | 0.4 | 1.7393374556460934 |
| nonIID/ECMTC | 2/2 | 2, 2 | 64 | 4.02512 | 0.33 | 2.47662004593215 |
| nonIID/Oort | 4/4 | 4, 2, 2, 2 | 128 | 3.883573333333333 | 0.26 | 1.9418217024800515 |

El tiempo físico por combinación y el pico de memoria de 138.20703125 MiB se registraron solo en stdout. Son mediciones variables y quedan fuera de la igualdad de las trazas. No se midió tiempo de CPU. Se usaron Windows x86-64, CPython 3.12.0, uv 0.12.15, NumPy 2.1.3, scikit-learn 1.7.2, Flower 1.21.0 y psutil 7.1.0. grpcio fue 1.86.1 frente a 1.86.0 documentado en J31. La ejecución coincide pese a la diferencia observada de versión. No se aisló su efecto. La coincidencia se limita a esta reproducción y su orden.

J39 conserva cuatro pendientes. Verificar la compatibilidad POSIX, incluido el acceso a `peak_wset`. Comprobar el alcance de la sustitución en memoria de `default_rng` que persiste al finalizar `run`, el aislamiento del generador y la restauración del valor original. Evaluar la posible dependencia del orden de ejecución. Cotejar bits/s frente a bytes/s en Oort. FedNova y FedBalancer permanecen como candidatos sin integrar.

Validaciones de J38. El lock de uv y el seguimiento son coherentes. Se comprobó el diff y se revisaron los archivos nuevos. Los SHA-256 originales coinciden con `SHA256SUMS` antes y después de ejecutar. El atributo Git de la traza nueva conserva sus bytes.
