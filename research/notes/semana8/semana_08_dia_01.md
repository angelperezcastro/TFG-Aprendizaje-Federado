# Jornada 36 · Entorno reproducible (cerrada)

Fecha real: 16/12/2026. Se consulta la [evidencia de J31](../semana7/semana_07_dia_01.md), su script y `SHA256SUMS`, y los módulos usados del respaldo. HEAD inicial: `309599de7a7b6df2067887de817a721705bb2355`.

## Entorno y dependencias

Windows x86-64, CPython 3.12.0 y uv 0.12.15. El proyecto fija Python 3.12 y las dependencias directas registradas en J31: NumPy 2.1.3 (vectores y planificadores), scikit-learn 1.7.2 (clasificador y métricas), Flower 1.21.0 (estructuras y agregación) y psutil 7.1.0 (medición de memoria del script). Psutil solo es necesario para reproducir esa medición, no para el cálculo de las políticas. La biblioteca estándar cubre el resto de importaciones directas. No se requiere PyTorch, TensorFlow, CUDA ni Ray para este piloto. MetaCS-FL v0.2.0, commit `ecab759c95549dac7ca767ee1bde3c3c223b7ebb`, es código externo requerido para los adaptadores, no una dependencia incluida en el lock; debe conservarse su procedencia y licencia CeCILL-C antes de redistribuirlo.

`uv.lock` fija también las transitivas; entre las instaladas: SciPy 1.18.1, joblib 1.6.0, threadpoolctl 3.8.0, grpcio 1.86.1 y protobuf 4.25.9. El grpcio observado en J31 era 1.86.0: este entorno no demuestra equivalencia exacta con aquel. Se instalaron 34 paquetes. pytest y Ruff son herramientas de desarrollo, no requisitos de ejecución del piloto; no están instaladas ni fijadas. No se añaden extras opcionales. Se aplicó la skill local `minimal-code`.

## Instalación y comprobaciones

Desde la raíz, con Python 3.12 y uv disponibles:

```powershell
$env:UV_CACHE_DIR = Join-Path (Get-Location) '.uv-j36-cache'
uv sync --locked --python 3.12
uv lock --check
uv run --locked python -c "import numpy, sklearn, flwr, psutil"
```

Se utilizó una caché local alternativa porque la caché predeterminada no era accesible. `uv lock --check --offline` pasó; `uv sync --locked` terminó correctamente y se verificaron las importaciones principales y las de MEC, ECMTC, selector aleatorio, agregador y Oort, este último con la sustitución en memoria de J31. No se ejecutó el script del piloto. `pytest` y `ruff` no pudieron ejecutarse porque no están instalados. `git diff --check` pasó; los archivos nuevos se revisan adicionalmente como no versionados.

## Respaldo y compatibilidad

Existe `results/raw/pilotos/tfg-fl-c4c73fa9fabe4c08aec0b0888715a884/`, con `meta`, `.venv`, script, traza y los cuatro archivos IDX. No se ha recorrido ni copiado su contenido completo. Los SHA-256 de las copias versionadas de `smoke.py` y `trace.json` coinciden con `SHA256SUMS`; esto no verifica la integridad completa del respaldo. No se ha alterado el respaldo.

El perfilador original usa `sched_setaffinity` y rutas `/proc` y `/sys` de Linux. J31 extrae seis funciones puras por AST y sustituye el módulo en memoria antes de importar Oort; la importación así aislada pasó, pero el perfilador completo y la ejecución distribuida en Windows no están validados. `peak_wset` es una medición específica de Windows. El script espera `meta` y los IDX junto a sí y escribe `trace.json` allí: para una reproducción futura debe usarse una carpeta de trabajo separada, nunca el respaldo. Los datos no se han descargado.

Pendientes: comprobar equivalencia del entorno y reproducción en una jornada autorizada; revisar unidades de ancho de banda bits/s y bytes/s de Oort en J39, sin modificar ahora el algoritmo; validar el reloj, las licencias y el protocolo científico. El lock garantiza la resolución fijada, no resultados idénticos entre plataformas ni reproduce por sí solo el código externo o los datos.

## Cierre documental

Auditoría **APTO PARA CIERRE**, sin hallazgos críticos ni mayores. Se resolvió el hallazgo leve incorporando la selección de caché al bloque de reproducción. Fecha nominal 11/01/2027 y cierre real 16/12/2026. Duración real no documentada. Se mantienen los pendientes técnicos anteriores.
