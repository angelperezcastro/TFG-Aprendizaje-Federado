# Plantilla LaTeX del tutor e índice provisional del TFG

**15/12/2026 · Semana 7 · V3.1.** La copia facilitada contiene un PDF compilado, pero sus fuentes conservan un título y un autor genéricos, epígrafes de ejemplo y párrafos de relleno. Permite estudiar la arquitectura de la memoria. Su extensión, contenido y maquetación no acreditan el formato oficial ni la distribución de páginas esperada de un TFG terminado.

## Índice original y función de sus partes

Orden y páginas iniciales de `memoria.toc`, contrastados con las inclusiones de `memoria.tex` y los encabezados de los capítulos. La portada precede al resumen y el índice general se imprime entre el abstract y el índice de figuras. Ninguno de los dos figura como entrada de sí mismo en el índice general.

| Entrada del índice | Página | Función |
|---|---:|---|
| Resumen | III | Síntesis en español y palabras clave. |
| Abstract | V | Síntesis y palabras clave en inglés. |
| Índice de figuras | IX | Localizador de ilustraciones. |
| Índice de tablas | XI | Localizador de tablas. |
| 1 Introducción | 1 | Situar el trabajo y orientar la lectura. |
| 2 Estado del arte | 3 | Organizar los antecedentes. Es el capítulo que ilustra más niveles de jerarquía. |
| 2.1 Primera sección | 4 | Primera división temática de ejemplo. |
| 2.2 Segunda sección | 4 | Segunda división al mismo nivel. |
| 2.3 Tercera sección | 5 | Tercera división, con un nivel subordinado. |
| 2.3.1 Incluso subsección dentro de la tercera | 5 | Ejemplo de subsección. Los títulos genéricos no permiten asignar un tema científico a estas divisiones. |
| 3 Nombre de la propuesta | 7 | Reservar espacio a la aportación del trabajo. |
| 4 Estudio experimental | 9 | Reunir diseño y evaluación. |
| 4.1 Configuración de los experimentos | 9 | Exponer las condiciones del estudio. |
| 4.2 Análisis de resultados | 10 | Interpretar las observaciones obtenidas. |
| 5 Conclusiones y trabajo futuro | 11 | Cerrar el argumento y delimitar su continuidad. |
| 5.1 Conclusiones | 11 | Recoger las respuestas a los objetivos. |
| 5.2 Trabajo futuro | 12 | Identificar cuestiones abiertas. |
| Bibliografía | 13 | Identificar las fuentes citadas. |

Los preliminares usan romanos y el cuerpo reinicia la numeración en 1. Los cinco capítulos comienzan en páginas impares. El bloque de antecedentes ocupa el mayor intervalo entre comienzos de capítulo (pp. 3–6, incluidas posibles páginas de respeto). El ejemplo dedica un capítulo conjunto a configuración y análisis. No contiene anexos activos ni índice de listados activo.

## Organización técnica y reutilización

- **Fuentes.** En la carpeta facilitada `Plantilla TFM-TFG/`, la entrada es `memoria.tex`, clase `book` con `a4paper,11pt`. Carga `definl.tex` mediante `\input` y ensambla mediante `\include` la portada (`titulo/titulo.tex`), los resúmenes (`resumen/resumen_abstract.tex`) y cinco archivos `capituloN/capN.tex`. La portada referencia un recurso de `figuras/titulo/`. La base bibliográfica está en `bibliography/bibliography.bib`.
- **Formato.** `babel`, `inputenc[utf8x]`, `fontenc[T1]`, `ClearSans` y `cmtt` configuran idioma y tipografía. `fancyhdr` y `titlesec` controlan cabeceras y capítulos. El preámbulo adapta `\cleardoublepage`, los nombres de índices y la numeración de secciones por capítulo. `definl.tex` contiene márgenes y entornos propios para cajas de código (`sesion` y variantes, `CVerbatim` con `fancyvrb`), referencias en caja e índices (`\boxref`, `\boxrefdos`, `\codeindex`, `\labelindex`).
- **Matemáticas y algoritmos.** Se cargan `amsmath`, `amsfonts`, `amssymb`, `latexsym` y `theorem`. Hay entornos propios de teorema, definición, proposición y corolario, y un ejemplo con `equation` en el cap. 2. Revisar las macros de lógica antes de reutilizarlas: `definl.tex` redefine `\le` como cuantificador existencial, lo que alteraría las desigualdades de presupuesto. `listings` está configurado para Java con numeración de líneas. No se observa un entorno específico de pseudocódigo. Para el TFG basta inicialmente una secuencia numerada de pasos y ecuaciones.
- **Figuras, tablas y referencias.** Se cargan `graphicx`, `float`, `color`, `rotating` y `lscape`; la portada utiliza `\includegraphics`. Los capítulos tienen etiquetas `\label{capN}`, `hyperref` habilita los enlaces y las macros de caja usan `\ref`. Las listas se generan con `\listoffigures` y `\listoftables`, añadidas al índice con `\addcontentsline`. En el cuerpo inspeccionado no aparecen ejemplos activos de los flotantes `figure` o `table`. Para nuestras figuras y tablas, usar leyendas propias y situar `\label` después de `\caption`. Otros paquetes activos son `todonotes` y `eurosym`.
- **Bibliografía y compilación.** Las citas usan `\cite{clave}`, con `natbib`, BibTeX y estilo `unsrt` (orden de primera cita). Las cabeceras de `memoria.log` y `memoria.blg` confirman pdfLaTeX y BibTeX. Secuencia estándar inferida, desde la raíz de una copia de trabajo: `pdflatex memoria.tex` → `bibtex memoria` → `pdflatex memoria.tex` dos veces. El número de pasadas históricas y la compilación en nuestro entorno quedan sin verificar.
- **Qué trasladar.** Mantener la plantilla facilitada y su división en archivos, los resúmenes bilingües, la jerarquía, los índices automáticos y el mecanismo de citas. Usar las claves de la exportación Zotero del proyecto (`references/references.bib`) y documentar la ruta relativa al futuro archivo principal. Crear figuras, ejemplos, tablas y redacción propios. Los nombres de muestra, el código Java y la notación lógica son específicos del ejemplo. No se localizó una licencia explícita de redistribución de la plantilla; confirmar con el tutor el uso de logotipos o recursos gráficos antes de incorporarlos.

## Índice provisional para revisar con el tutor

**Preliminares.** Portada, resumen y palabras clave, abstract y keywords, índice general y listas de figuras y tablas cuando tengan entradas.

1. **Introducción, motivación y objetivos.** Problema experimental, preguntas y alcance.
2. **Fundamentos del aprendizaje federado.** Cliente, ronda, agregación y trabajo local. Heterogeneidad computacional y estadística. Horizonte global, plazo por ronda y relojes virtual, de pared y de CPU.
3. **Estado del arte.** Antecedentes de agregación, selección de clientes y asignación del trabajo bajo restricciones temporales. Situar la comparación frente a estudios previos.
4. **Métodos considerados.** FedAvg como referencia, MEC, ECMTC y Oort adaptado de MetaCS-FL como núcleo con viabilidad inicial. FedNova y FedBalancer como candidatos prioritarios, cuya inclusión experimental depende de fidelidad, licencia, pruebas y coste. LNS queda en reserva. Para cada método, Ángel redactará a partir del artículo original, la formulación, un ejemplo manual, la correspondencia artículo-código y los límites.
5. **Metodología experimental.** Escenarios, hipótesis, datos (Fashion-MNIST recomendado), particiones IID/non-IID, perfiles de capacidad, presupuestos, métricas, semillas emparejadas y criterios de exclusión. Sincronía exclusiva y horizonte global $T$ sujetos a confirmación.
6. **Implementación y reproducibilidad.** Procedencia, versiones y licencias de los componentes reutilizados, adaptaciones, reloj común, comprobación de unidades de Oort, pruebas y trazabilidad.
7. **Resultados y discusión.** Cuando haya experimentos validados, presentar calidad y coste por escenario, variabilidad, sensibilidad y amenazas a la validez. El piloto acredita viabilidad inicial y su reproducción sigue pendiente.
8. **Conclusiones y trabajo futuro.** Respuestas por objetivo, límites de generalización y cuestiones abiertas.

**Bibliografía y anexos.** Referencias efectivamente citadas. Anexos opcionales para configuraciones, ejemplos matemáticos extensos, pruebas de fidelidad y tablas suplementarias, con remisiones desde el cuerpo.

El ejemplo reúne configuración y análisis en un solo capítulo y reserva otro a una propuesta. En este estudio la aportación prevista es experimental. Separar métodos, protocolo, integración y resultados permite identificar qué procede del artículo, qué se adaptó y qué se observó. Separar fundamentos y antecedentes evita repetir la notación en cada descripción. La separación en ocho capítulos es una propuesta de trabajo.

**Para la tutoría.** Acordar índice y extensión, escenarios, régimen de sincronía, horizonte y selección definitiva de métodos. Confirmar los preliminares exigibles, la portada autorizada, el estilo bibliográfico y el lugar de los anexos según las indicaciones aplicables. Mientras tanto, Ángel puede preparar las descripciones autorizadas por V3.1 sin fijar todavía la numeración definitiva.
