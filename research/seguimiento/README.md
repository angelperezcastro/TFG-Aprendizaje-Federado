# Cronogramas del TFG

El libro del tutor, `Cronograma_AngelPerez.xlsx`, se conserva tal como se recibió. SHA-256: `63225d89bc88ebe70e5f7512089e09f0ea61fb6f06521f556f2499507cb44780`. El atributo local de solo lectura protege frente a ediciones accidentales en este equipo. Git no transporta ese atributo en todas las plataformas. La comprobación de la huella se aplica en cada actualización.

El libro para consulta es `Cronograma_seguimiento.xlsx`. **Hoja1** conserva las celdas, fórmulas, estilos originales, comentarios y parámetros de impresión del tutor. **Fases** lee sus marcas semanales y muestra la primera y última semana de cada tarea. Los intervalos pueden contener pausas o solapamientos, visibles en Hoja1. La desviación se expresa en semanas entre el lunes de la última semana marcada y la semana de fin efectivo, cuando este consta. La fecha del hito acredita un avance concreto y puede conocerse aunque se desconozcan los límites efectivos de la fase.

**Jornadas** y **Resumen** siguen la planificación interna V2.1 hasta la jornada 30 , V3.0 para la 31 y V3.1 desde la 32, con 121 jornadas de lunes a viernes desde el 23/11/2026. La desviación diaria es efectiva menos prevista, en días naturales. Las horas equivalentes proceden del calendario. La evaluación científica de las seis fases usa estados documentales cualitativos.

## Actualización por cierre

Editar `jornadas.csv` por número de jornada, en orden continuo, con título o actividad, fechas ISO y ruta de la evidencia en el repositorio. La nota diaria acredita el cierre y el registro tabular alimenta el Excel. Una fecha efectiva vacía se muestra como «No documentada». Los registros antiguos se reconstruyeron desde las notas, el índice de la primera semana y las entradas de cierre de la memoria del proyecto. Las fechas nominales de fichero, de commit o de planificación por sí solas no acreditan ejecución. Para las fases, editar `fases.csv` por fila del cronograma original y enlazar el hito con una jornada cerrada. Registrar el inicio o fin efectivo solo con evidencia explícita.

Desde la raíz, ejecutar:

```text
python research/seguimiento/actualizar.py
python research/seguimiento/actualizar.py --check
```

El generador utiliza Python 3 y su biblioteca estándar. Lee únicamente los dos registros pequeños y la plantilla verificada. Añade tres hojas al paquete de Excel sin reexportar la hoja original. Valida fuentes, fechas previstas, duplicados, huecos y referencias de hitos antes de escribir. Si las partes del libro coinciden, omite la escritura. Cuando cambian datos, sustituye el ZIP de forma atómica. Cerrar el libro en Excel antes de actualizarlo en Windows. Las ediciones manuales del libro derivado se perderían al regenerarlo. Ante un cambio aprobado de calendario o de plantilla, revisar explícitamente el generador y conservar la versión original.

## Validación de datos y recuperación ante errores

Cada campo de los CSV debe contener texto válido en XML 1.0. Se conservan Unicode, tabuladores, retornos de carro y saltos de línea permitidos. Si un carácter está prohibido, el mensaje indica el CSV, el número de registro de datos (desde 1), el campo y el código Unicode. Corregir el dato en la fuente y repetir la operación.

En `fases.csv` se admite uno de estos estados literales por fila:

- `Con revisión pendiente`, `Formulada para revisión`, `Pendiente de respuesta` y `Borradores parciales` describen avances documentados y su situación.
- `Sin iniciar`, `En curso` y `Completada` describen la ejecución de la fase. Una fase sin iniciar admite un hito de preparación, con inicio y fin efectivos vacíos.
- `No documentado` indica explícitamente que se desconoce el estado. En ese caso pueden dejarse vacíos a la vez el hito y su jornada. Cuando se declara un hito, debe constar su jornada cerrada. Los demás estados requieren ambos campos.

La actualización y `--check` comprueban los datos, los CRC de las partes ZIP, el parseo de XML, VML y relaciones, los identificadores de relación y sus destinos internos. Un error produce una salida distinta de cero. El libro temporal se escribe en la carpeta de destino, se cierra, se relee y se contrasta con las partes esperadas antes de la sustitución atómica. Si falla la escritura, validación o sustitución se conserva el archivo anterior y se limpia el temporal. Si el libro existente está dañado, conservarlo para revisión antes de restaurar una copia válida. Estas comprobaciones son estructurales y de coherencia con el registro.

Para ejecutar las regresiones desde la raíz:

```text
python -B -m unittest discover -s research/seguimiento -p test_actualizar.py -v
```

Los ensayos usan directorios temporales para los CSV, la plantilla y el XLSX de salida. Incluyen errores inducidos de escritura y sustitución, y comprueban el contenido anterior y la ausencia de temporales residuales.

## Reauditoría de integración — 09/12/2026

**APTO CON PENDIENTES DOCUMENTADOS.** En copias temporales independientes de la suite, U+000B en la actividad de la jornada 30 y el estado vacío de la fase 5 produjeron código 1 tanto al actualizar como con `--check`. Los mensajes identificaron el dato afectado y ambos libros conservaron sus bytes en las cuatro ejecuciones. Pasaron las 11 pruebas automatizadas, incluidas las de validez XML, evidencia de fase, idempotencia y conservación ante errores de escritura o sustitución.

Se contrastó directamente el original con el archivo de Materiales_Tutor y con su SHA-256. La lectura independiente del XLSX confirmó las cuatro hojas y el estado de 30/121 jornadas cerradas, seis semanas completas, 90 horas equivalentes planificadas y jornada 31 abierta. La propuesta sigue pendiente de respuesta y la implementación científica figura sin iniciar. La apertura en Microsoft Excel queda como comprobación manual pendiente.
