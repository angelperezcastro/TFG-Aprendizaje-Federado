# Semana 4 — Día 5 · Validación de arXiv MCP y revisión de FedEff y FedBalancer

- **Jornada:** día 20 del TFG.
- **Fecha planificada:** 18/12/2026. **Fecha de ejecución:** 07/12/2026.
- **Dedicación prevista:** tres horas. Tiempo real de dedicación sin medir.
- **Base de trabajo:** `69a83ebd0c0f726b66ac9f4ab0cae79e7bf06a1e`, cierre del día 19.
- **Alcance científico:** revisión exploratoria de dos publicaciones sobre trabajo local y plazos en aprendizaje federado horizontal síncrono. FedAvg, FedProx y FedNova ya tienen fichas técnicas individuales. Los baselines, el protocolo experimental y la contribución definitiva continúan abiertos.
- **Valoraciones documentales externas:** instalación y validación de arXiv MCP **9,7/10**, informe de revisión bibliográfica **9,6/10**, propuesta de actualización bibliográfica **9,9/10**. Son valoraciones cualitativas de los entregables. La autoevaluación individual del estudiante permanece pendiente.

## 1. Instalación y configuración de arXiv MCP

Se instaló el paquete base en el entorno aislado que gestiona `uvx` y se registró el servidor global `arxiv` por **stdio**. Se fijó la versión del paquete y se seleccionó el Python 3.13 ya disponible. Se usó el índice oficial de PyPI. El almacenamiento se situó en `%USERPROFILE%\.arxiv-mcp-server\papers`, fuera del repositorio. La configuración global efectiva del usuario se encuentra en `%USERPROFILE%\.codex\config.toml` en este entorno.

Comandos equivalentes para reproducir el registro en PowerShell:

```powershell
$uvxPath = (Get-Command uvx.exe -ErrorAction Stop).Source
$storagePath = Join-Path $env:USERPROFILE '.arxiv-mcp-server\papers'
$arxivArgs = @(
    '--python', '3.13',
    '--default-index', 'https://pypi.org/simple',
    'arxiv-mcp-server==0.8.2',
    '--storage-path', $storagePath
)

& $uvxPath @arxivArgs --help
codex mcp add arxiv -- $uvxPath @arxivArgs
codex mcp get arxiv --json
codex mcp list --json
```

`uvx` resolvió el paquete base y `--help` salió con código 0. La CLI confirmó el registro habilitado y los argumentos. El diagnóstico de funcionamiento se hizo por separado con el protocolo MCP.

## 2. Procedencia, versión y entorno

| Campo | Resultado |
|---|---|
| Proyecto original | [blazickjp/arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) |
| Versión fijada | **0.8.2**, publicada en PyPI el **08/10/2026**, con etiqueta correspondiente en el repositorio |
| Licencia y distribución | Apache-2.0 y rueda `py3-none-any` |
| Requisito y entorno verificado | Python ≥3.11. Windows x64, Python **3.13.15**, `uv` y `uvx` **0.12.15**, Codex CLI **0.172.0** |
| Dependencias principales | `arxiv`, `mcp`, clientes HTTP, Pydantic y `lxml`, entre otras |
| Extras | `pdf` y `pro` ausentes en la invocación. `pdf` añade conversión de PDF por PyMuPDF4LLM y PyMuPDF Layout. `pro` añade dependencias de búsqueda semántica e indexación local |
| Comprobación acotada de procedencia | Correspondencia entre paquete y repositorio original. La ficha de PyPI no contiene atestación de publicación y el JSON de esa versión no devolvió alertas activas. La comprobación se limitó al paquete |

Fuentes de la comprobación: [PyPI 0.8.2](https://pypi.org/project/arxiv-mcp-server/0.8.2/), [publicación de la etiqueta](https://github.com/blazickjp/arxiv-mcp-server/releases/tag/v0.8.2) y [metadatos y dependencias del paquete](https://raw.githubusercontent.com/blazickjp/arxiv-mcp-server/v0.8.2/pyproject.toml).

## 3. Inventario de herramientas

El proceso inicializado por stdio anunció **19 herramientas**, confirmadas después en el catálogo de la conversación de Codex.

| Uso | Herramientas |
|---|---|
| Búsqueda y metadatos | `search_papers`, `get_abstract` |
| Descarga, inventario y lectura | `download_paper`, `list_papers`, `read_paper` |
| Lectura selectiva de Markdown | `get_paper_outline`, `read_paper_section`, `search_paper_text` |
| Original LaTeX | `get_paper_latex`, `list_paper_latex_sections`, `get_paper_latex_section` |
| Referencias y exportación | `citation_graph`, `export_citations` |
| Alertas | `watch_topic`, `check_alerts`, `list_watches`, `unwatch_topic` |
| Búsqueda semántica e indexación con `pro` | `semantic_search`, `reindex` |

La conversión de artículos sin HTML utilizable puede requerir `pdf`. `citation_graph` depende de Semantic Scholar. La validación no ejecutó la búsqueda semántica, la indexación, el grafo ni las alertas. [Documentación de la versión](https://pypi.org/project/arxiv-mcp-server/0.8.2/)

## 4. Validación mediante llamadas reales

En dos sesiones de diagnóstico, el cliente local se conectó por stdio al proceso registrado. Envió dos solicitudes `initialize` y dos `tools/list`, con sus notificaciones de inicialización. Son intercambios del protocolo y se registran aparte de las llamadas de herramienta. El servidor identificó la versión **0.8.2** y negoció el protocolo `2025-11-25`. Se ejecutaron **ocho llamadas** en las seis pruebas, todas satisfactorias. Los tiempos son observaciones de esas llamadas individuales.

La consulta exacta de validación fue:

```text
(ti:"federated learning" OR abs:"federated learning") AND (abs:"system heterogeneity" OR abs:"systems heterogeneity" OR abs:"computational heterogeneity" OR abs:"heterogeneous local updates") AND (abs:"local steps" OR abs:"local updates" OR abs:"local computation" OR abs:"local training")
```

| Prueba | Herramienta y argumentos | Resultado | Llamadas y tiempo observado |
|---|---|---|---|
| Búsqueda | `search_papers`, consulta anterior, `max_results=5`, `sort_by=relevance`, `abstract_mode=none` | Cinco resultados, detallados abajo | 1 · 1,000 s |
| Metadatos de FedNova | `get_abstract(paper_id="2007.07481")` | Título y autores coincidentes. Enlace PDF a `v1`, categorías `cs.LG`, `cs.DC` y `stat.ML` | 1 · 0,250 s |
| Índice y sección LaTeX | `list_paper_latex_sections` con `start=0` y `max_sections=45`. `get_paper_latex_section` con `section_id="5"`, `start=0`, `max_chars=3000`, `return_full_text=false`. Ambas sobre `2007.07481` | 32 secciones. El fragmento de normalización devolvió 3000 caracteres y `next_start=3000`, conservó `\begin{align}` y `\label{eqn:nova_updates}` | 2 · 0,360 y 0,125 s |
| Descarga y lectura | `download_paper` con `start=0`, `max_chars=600`. `read_paper` con `start=600`, `max_chars=1200`. Ambas con `return_full_text=false` y `paper_id="2007.07481"` | Descarga desde HTML y lectura paginada de Markdown local. La segunda respuesta devolvió 1200 caracteres y `next_start=1800` | 2 · 3,250 y 0,015 s |
| Inventario local | `list_papers(compact=true)` | Un documento descargado, FedNova | 1 · <0,001 s |
| Exportación | `export_citations(paper_ids=["2007.07481"])` | BibTeX en memoria, `@misc{wang2020tackling}`. Título, autoría y año coincidentes con la versión publicada. La entrada preferente del TFG es `NEURIPS2020_564127c0`, NeurIPS vol. 33, pp. 7611–7623 | 1 · 0,062 s |

| arXiv | Fecha inicial | Título devuelto |
|---|---|---|
| `2402.13989` | 21/02/2024 | FedADMM-InSa: An Inexact and Self-Adaptive ADMM for Federated Learning |
| `2503.19549` | 25/03/2025 | Unified Robust and Convergent Over-The-Air Federated Learning under Channel Noise and Heterogeneity |
| `2212.02136` | 05/12/2022 | Adaptive Configuration for Heterogeneous Participants in Decentralized Federated Learning |
| `2312.12670` | 19/12/2023 | On the Role of Server Momentum in Federated Learning |
| `2410.01256` | 02/10/2024 | ParallelSFL: A Novel Split Federated Learning Framework Tackling Heterogeneity Issues |

El preprint de FedNova es *Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization*, de Jianyu Wang, Qinghua Liu, Hao Liang, Gauri Joshi y H. Vincent Poor. El historial de arXiv registra una única versión, del **15/07/2020 a las 05:01:23 UTC**. `get_abstract` no devuelve el campo de actualización. El almacenamiento contiene `2007.07481.md`, `2007.07481.meta.json` y `.latex/2007.07481.json`. La exportación en memoria no se incorporó al BibTeX. [Historial arXiv](https://arxiv.org/abs/2007.07481)

El catálogo de la conversación inicial no expuso el servidor recién agregado. La API de app-server documenta `config/mcpServer/reload`, pero esa operación no estaba disponible desde el chat. El estudiante reinició Codex Desktop y reanudó esta misma conversación. Codex descubrió las **19 herramientas**. Una llamada directa `list_papers(compact=true)` devolvió `{"total_papers":1,"papers":["2007.07481"]}` y la caché local confirmó el título y `v1`. Esta novena llamada de validación reutilizó el documento local. [Recarga MCP en Codex CLI 0.172.0](https://github.com/openai/codex/blob/rust-v0.172.0/codex-rs/app-server/README.md#mcp-configuration-reload)

## 5. Discrepancia histórica del TOML

La comparación inicial con `tomllib` detectó desigualdad al excluir la entrada nueva de `arxiv`. Ninguna de las siete copias candidatas coincidió con la huella registrada antes del alta. La configuración revisada después del reinicio sí coincidió por SHA-256 con la registrada después del alta. El campo histórico afectado, su procedencia y su efecto semántico permanecen indeterminados. La igualdad retrospectiva de todos los parámetros carece de una copia previa identificada que permita verificarla.

La última lectura de `codex mcp list` mostró habilitados `arxiv`, `openalex`, `serena`, `cua_repl`, `maestro` y `node_repl`. OpenAlex y Serena estaban disponibles en la conversación. La CLI mostró `codex_app` deshabilitado, mientras que las herramientas integradas de Codex App estaban disponibles en el chat. La incidencia queda registrada y la configuración se deja sin intervención adicional.

## 6. Flujo OpenAlex-arXiv-Zotero

1. **OpenAlex** localiza trabajos, DOI, versiones editoriales y relaciones bibliográficas. Los metadatos finales se cotejan con la publicación.
2. **arXiv** aporta preprints, abstracts, pasajes, índices de secciones, ecuaciones en LaTeX y caché reutilizable.
3. **Zotero y Better BibTeX** gestionan la biblioteca, los duplicados, las claves y la exportación. La incorporación de las dos publicaciones aprobadas fue manual en Zotero y automática en `references.bib`.
4. **Literature-audit** documenta la fuente primaria, los localizadores, los supuestos, los resultados y las interpretaciones. Las propuestas de incorporación se revisan antes de escribir en la matriz.

## 7. Estrategia de contexto

- Leer primero abstracts y limitar la búsqueda inicial a cinco resultados por consulta.
- Elegir pasajes mediante el índice, recuperar LaTeX para las ecuaciones y cotejar figuras, tablas y cambios de versión con el original publicado.
- Reutilizar caché y metadatos ya verificados. El LaTeX de una sección puede depender de definiciones anteriores; revisar esas dependencias cuando afecten a la interpretación.
- Consultar únicamente los apartados pertinentes de las fichas anteriores. Las trazas del procedimiento indican llamadas y fragmentos recuperados. No se midió el ahorro de tokens.

## 8. Consultas bibliográficas

Cuatro llamadas iniciales a `search_papers` usaron `max_results=5`, `sort_by=relevance` y `abstract_mode=full`.

| Consulta exacta | Identificadores devueltos en orden |
|---|---|
| `ti:"federated learning" AND (abs:"adaptive local steps" OR abs:"adaptive local epochs" OR abs:"local computation budget" OR abs:"different numbers of local updates")` | `2605.24712`, `2404.11754`, `2102.03198`, `2204.13169`, `2610.05915` |
| `ti:"federated learning" AND (abs:"round deadline" OR abs:"adaptive deadline" OR abs:"time-to-accuracy") AND (abs:"heterogeneity" OR abs:"stragglers" OR abs:"heterogeneous")` | `2505.23973`, `2601.18097`, `2611.28782`, `2610.22996`, `2605.10499` |
| `(ti:"federated learning" OR ti:"federated optimization") AND (abs:"FedNova" OR abs:"normalized averaging" OR abs:"objective inconsistency") AND (abs:"local steps" OR abs:"local updates" OR abs:"computation")` | `2007.07481`, `2411.01140`, `2110.11486`, `2112.09355`, `2204.13169` |
| `ti:"federated learning" AND (abs:"wall-clock time" OR abs:"training latency") AND (abs:"local epochs" OR abs:"local computation" OR abs:"deadline")` | `2607.06979`, `1910.13067`, `2407.00943`, `2610.22996`, `2012.11070` |

Las 20 apariciones correspondieron a 18 identificadores únicos. FedNova ya estaba en la matriz. La búsqueda adicional `ti:"FedEff" AND (au:Narmadha OR au:Varalakshmi)`, con `max_results=5`, relevancia y abstract abreviado, devolvió cero resultados. Se recuperó el abstract de FedBalancer, su índice de 24 secciones y dos fragmentos selectivos de LaTeX, §§3.3.1 y 4.6. Las dos secciones reutilizaron el índice y la caché de LaTeX generados en esta revisión. Se consultaron las dos versiones publicadas por fuentes primarias, sin llamar a `download_paper` en la fase de investigación.

OpenAlex: `search_works` con `"federated learning" ("adaptive local steps" OR "compute-aware local steps" OR "adaptive local epochs") heterogeneous devices`, límite 5 y abstracts. Dos llamadas `resolve_references` contrastaron, respectivamente, AMBLE, FedBalancer, FedLGA, FedShuffle, FedaGrac y ADEL-FL, y FedEff, Zeng et al., FedCER y el trabajo de reconocimiento de emociones. Se cotejaron las versiones editoriales de las dos seleccionadas.

| Fase | arXiv MCP | OpenAlex MCP |
|---|---:|---:|
| Validación mediante cliente MCP local | 8 | 0 |
| Validación directa en la conversación | 1 | 0 |
| Investigación bibliográfica | 9 | 3 |
| **Total de llamadas efectivas a herramientas** | **18** | **3** |

**Total de la jornada: 21 llamadas a herramientas MCP.** Los intercambios `initialize` y `tools/list` del cliente local se cuentan por separado según el §4.

## 9. Cribado, rúbrica y selección

**Inclusión:** FL horizontal síncrono, trabajo desigual o heterogeneidad de cómputo, mecanismo de asignación, plazo o agregación, evidencia comparable en rondas, cómputo o tiempo, y relevancia para la reproducibilidad. **Menor prioridad:** heterogeneidad estadística aislada, métodos asíncronos o descentralizados, split learning, radio especializada, personalización, privacidad diferencial y compresión sin conexión directa con el trabajo local. Se conservaron híbridos cuando el componente relevante era transferible.

Rúbrica en orden: alineación **30 %**, trabajo desigual **20 %**, evidencia temporal **20 %**, rigor **15 %**, reproducibilidad y factibilidad **10 %**, complementariedad **5 %**. Las notas son juicios cualitativos sobre la evidencia consultada. Un guion indica una dimensión sin evidencia suficiente para puntuar.

| Candidato y publicación | Motivo del cribado | Notas en orden | Ponderada /10 |
|---|---|---|---:|
| [FedBalancer](https://doi.org/10.1145/3498361.3538917), Jaemin Shin, Yuanchun Li, Yunxin Liu, Sung-Ju Lee, ACM MobiSys 2022 | **B**. Plazos adaptativos, ablación y contraste entre trazas y dispositivos reales | 9 / 8 / 10 / 9 / 8 / 10 | **8,95** |
| [FedEff](https://doi.org/10.1038/s41598-025-22672-1), K. Narmadha y P. Varalakshmi, *Scientific Reports* 2025 | **A**. Asignación por cliente, modelos pequeños y comparadores de la revisión fundacional | 10 / 10 / 7 / 7 / 7 / 9 | **8,60** |
| [FedaGrac](https://doi.org/10.1109/TPDS.2023.3250513), Feijie Wu et al., *IEEE TPDS* 2023, [arXiv](https://arxiv.org/abs/2112.09355) | Calibración de direcciones ante pasos desiguales. Candidato de contraste sobre consistencia | 9 / 9 / 7 / 8 / 7 / 9 | 8,25 |
| [ADEL-FL](https://arxiv.org/abs/2505.23973), Asaf Goren, Natalie Lang, Nir Shlezinger, Alejandro Cohen, preprint 2025 con v2 de 2026 | Plazos y minibatch por cliente, agregación por capas y un modelo de cómputo exponencial | 9 / 8 / 7 / 7 / 6 / 9 | 7,80 |
| [Zeng et al.](https://doi.org/10.1155/2022/6887040), *Wireless Communications and Mobile Computing* 2022 | Antecedente directo de asignación temporal y FedNova. Los ensayos se centran en el predictor | 10 / 9 / 4 / 7 / 5 / 10 | 7,65 |
| [FedLGA](https://doi.org/10.1109/TCYB.2023.3247365), Xingyu Li, Zhe Qu, Bo Tang, Zhuo Lu, *IEEE Transactions on Cybernetics*, DOI de 2023 y número de enero de 2024, [arXiv](https://arxiv.org/abs/2112.11989) | Aproxima la parte faltante de las actualizaciones. Contraste teórico y por rondas | 9 / 9 / 3 / 8 / 7 / 9 | 7,45 |
| [FedShuffle](https://openreview.net/forum?id=Lgs5pQ1v30), Samuel Horváth, Maziar Sanjabi, Lin Xiao, Peter Richtárik, Michael Rabbat, *TMLR* 2022, [arXiv](https://arxiv.org/abs/2204.13169) | Reordenación y muestreo ante tamaños de datos desiguales. Contraste teórico con FedNova | 8 / 9 / 2 / 9 / 8 / 9 | 7,20 |
| [AMBLE](https://www.sciencedirect.com/science/article/pii/S0743731522001757), Juwon Park, Daegun Yoon, Sangho Yeo, Sangyoon Oh, *JPDC* 2022 | Minibatch, épocas y tasa local. El acceso disponible se limitó a resumen y extractos | 9 / 9 / — / — / — / 8 | — |
| [TALLOP](https://arxiv.org/abs/2610.22996), Honoka Anada, Yafei Ou, Shinya Takamaeda-Yamazaki, preprint 2026 | Asigna pasos y compresión bajo plazo fijo. Clasificación de tiempos pendiente en el cribado | 8 / 9 / — / — / — / 8 | — |

**Selección aprobada para la matriz.** FedEff aporta una política explícita de épocas individuales y evalúa entrenamiento federado hasta una calidad objetivo, lo que complementa el estudio del predictor de Zeng et al. FedBalancer permite examinar el control de plazos junto con la selección de muestras y comparar dos naturalezas de tiempo. Ambas entradas siguen en nivel exploratorio. La revisión de FedaGrac, FedShuffle y ADEL-FL se mantiene como trabajo candidato posterior.

## 10. Ficha científica de FedEff

**Referencia publicada:** K. Narmadha y P. Varalakshmi (2025), *FedEff: efficient federated learning with optimal local epochs for heterogeneous clients*, *Scientific Reports* **15(1)**, artículo **38860**, publicado el 06/11/2025. DOI `10.1038/s41598-025-22672-1`. La búsqueda por título y autores no localizó un preprint arXiv. El original se consultó en el texto íntegro archivado y en la copia indexada del PDF. No se localizó código público ni suplemento separado. [Publicación](https://www.nature.com/articles/s41598-025-22672-1) · [Texto íntegro](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592536/)

### 10.1. Problema y evidencia

Los autores estudian el compromiso entre realizar suficiente trabajo local y contener la desviación entre modelos locales y globales. DLE-FedAvg cruza dos factores, igualdad de épocas entre clientes y constancia de épocas entre rondas:

| Clase | Entre clientes | Entre rondas para un cliente |
|---|---|---|
| EC | Iguales | Constantes |
| UEC | Desiguales | Constantes |
| EIC | Iguales dentro de cada ronda | Variables |
| UEIC | Desiguales | Variables |

El artículo mide **PRD**, diferencia de progresión basada en normas, y **PAD**, desviación media de parámetros. Sea \(w_i^r\) el modelo final local del cliente \(i\) en la ronda \(r\), \(w^r\) el modelo global agregado y \(M\) el número de clientes del conjunto:

$$
\mathrm{PRD}_r =
\left|\operatorname{mediana}_{i}\|w_i^r\|_2-\|w^r\|_2\right|,
\qquad
\mathrm{PAD}_r = \frac{1}{M}\sum_{i=1}^{M}\|w_i^r-w^r\|_2 .
$$

Las figs. 7–8 muestran distintos calendarios de épocas. Las figs. 9–12 describen trayectorias empíricas de desviación, pérdida y exactitud. Por ejemplo, en la configuración LR IID equilibrada de la fig. 9(i), EC y UEC muestran descensos más suaves de PAD que las clases de épocas variables. Estas medidas describen diferencias entre trayectorias; la consistencia del objetivo al estilo FedNova requiere un análisis adicional. [FedEff, tabla 1, ecs. (7)–(8) y figs. 7–12](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592536/)

### 10.2. Asignación, coste y agregación

Sean \(n_i\) los ejemplos locales, \(b\) el tamaño común de minibatch, \(\sigma_i\) el tiempo de una época y \(\beta_i,\delta_i\) la subida y la descarga de un modelo. En la ec. (10), \(t\) representa los ciclos de CPU requeridos para calcular un gradiente, \(CP_i\) la capacidad del cliente y \(\gamma_i\) el coste adicional de actualizar parámetros:

$$
TT_i=\sigma_i+\beta_i+\delta_i,
\qquad
\sigma_i=\frac{n_i}{b}\left(\frac{t}{CP_i}+\gamma_i\right).
$$

En la ronda inicial, cada cliente entrena una época. Su modelo y tamaño local se usan para inicializar el modelo global y las estimaciones de tiempo permiten presupuestar las rondas. Si \(E_b\) denota las épocas de referencia, \(\tau\in(0,1]\) el *Epoch Deciding Factor* (EDF) y las barras indican medias entre clientes, las ecs. (11)–(14) establecen:

$$
E=\tau E_b,\qquad
\mathrm{ERT}=\left\lceil E\bar{\sigma}+\bar{\beta}+\bar{\delta}\right\rceil,\qquad
CT_i=\mathrm{ERT}-\beta_i-\delta_i,\qquad
E_i=\left\lfloor\frac{CT_i}{\sigma_i}\right\rfloor.
$$

La política mantiene \(E_i\) por cliente en las rondas principales. Los clientes ejecutan aproximadamente \(E_i n_i/b\) pasos con una actualización por minibatch y procesan \(E_i n_i\) ejemplos si se recorren todos los datos en cada época, contando repeticiones. La política del último lote determina el número entero de actualizaciones. El tiempo de finalización \(\mathrm{ACT}_i\) y el margen de espera se registran aparte del ERT. El artículo menciona añadir un margen al ERT y volver a estimar cuando hay desviaciones significativas. En los experimentos el EDF se fijó manualmente.

La inicialización y cada ronda usan media de modelos por tamaño local \(p_i=n_i/\sum_j n_j\). Esa ponderación es estadística. Bajo SGD local y gradientes aproximadamente constantes, la influencia direccional de primer orden incluye un factor adicional proporcional al número de pasos. Esta interpretación propia no atribuye a FedEff una normalización por pasos, un término proximal ni un escalado global adaptativo. [FedEff, ecs. (9)–(14), figs. 2–3 y algoritmo 2, pp. 7–10](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592536/pdf/#page=10)

```text
Inicialización, clientes: entrenar una época y devolver modelos, tamaños y tiempos.
Inicialización, servidor: agregar modelos por tamaño, estimar costes y asignar E_i.
En cada ronda:
    Servidor: difundir el modelo global y las asignaciones.
    Clientes: entrenar E_i épocas y devolver sus modelos.
    Servidor: esperar al conjunto previsto y agregar por tamaño de datos.
```

### 10.3. Alcance de las conclusiones

La propuesta proporciona una política de asignación bajo presupuesto estimado. Los resultados sobre desviación, convergencia y eficiencia son empíricos; la denominación «óptima» no viene acompañada de una demostración de optimalidad global del tiempo hasta una calidad objetivo. El diseño cambia la asignación y la inicialización, de modo que no aísla sus efectos. La comparación principal mantiene el mismo conjunto de clientes y perfiles estáticos. Quedan pendientes el tratamiento de \(E_i\leq0\), la política de parciales, el coste inicial en los totales y el detalle del ajuste. La revisión de la aritmética publicada se recoge en el §13. [FedEff, *Performance analysis of FedEff* y conclusión](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592536/)

## 11. Ficha científica de FedBalancer

**Referencia publicada:** Jaemin Shin, Yuanchun Li, Yunxin Liu y Sung-Ju Lee (2022), *FedBalancer: Data and Pace Control for Efficient Federated Learning on Heterogeneous Clients*, *Proceedings of the 20th Annual International Conference on Mobile Systems, Applications and Services*, ACM MobiSys ’22, pp. **436–449**. DOI `10.1145/3498361.3538917`. Preprint `2201.01601`, v1 del 05/01/2022 y v2 del 26/05/2022. La versión ACM sirve de referencia para resultados y localizadores. Se consultaron el simulador y el banco público, sin identificar un commit concreto de esos repositorios. No se localizó suplemento separado. [Publicación](https://doi.org/10.1145/3498361.3538917) · [PDF ACM, copia de los autores](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf) · [Preprint](https://arxiv.org/abs/2201.01601)

### 11.1. Selección de muestras y control del plazo

La motivación es reducir tiempo hasta la exactitud objetivo en FL móvil con dispositivos y datos heterogéneos. El cliente mantiene una lista de pérdidas por ejemplo, inicializada con una pasada hacia delante en su primera selección y actualizada con los ejemplos entrenados. El algoritmo 1 separa muestras por el umbral de pérdida \(\ell_R\), prioriza las de pérdida alta y admite una fracción por debajo del umbral según \(p\). El algoritmo 2 interpola el próximo umbral a partir del mínimo de los resúmenes bajos y la media de los resúmenes altos. El algoritmo 3 usa ventanas de utilidad para ajustar los cocientes de umbral y plazo. El §3.2.3 define una utilidad de cliente basada en el subconjunto de pérdida alta para su uso con estrategias como Oort. [FedBalancer, §§2.2 y 3.1–3.2, fig. 3 y algoritmos 1–3, pp. 438–441](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf#page=4)

Con \(S_R\) como conjunto seleccionado y \(\widehat c_i\) como finalización estimada del cliente, basada en subida, descarga y latencia de minibatches prevista:

$$
\mathrm{DDL\!-\!E}(t)=
\frac{\sum_{i\in S_R}\mathbf 1\{\widehat c_i\leq t\}}{t},
\qquad
D_{R+1}=d_l+(d_h-d_l)\,\mathrm{ddlr}.
$$

El algoritmo 4 obtiene \(d_l\) y \(d_h\) de los máximos de DDL-E para **una época** y para el máximo configurado de **\(E\) épocas**, respectivamente. Los perfiles de red y cómputo, el subconjunto de muestras y el minibatch determinan el trabajo que cabe bajo el plazo. DDL-E mide finalizaciones por tiempo. El artículo aporta evidencia empírica sobre tiempo hasta exactitud y no una garantía de que maximizar DDL-E minimice esa métrica. [FedBalancer, §3.3, fig. 4 y algoritmo 4, pp. 441–442](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf#page=6)

### 11.2. Participación, aceptación y agregación

La configuración principal usa Prox. Un cliente puede completar menos épocas y contribuir si entrega su actualización a tiempo. En el simulador, la rama `SucFedAvg` pondera las respuestas aceptadas por el número de muestras reportado y exige un mínimo configurable de respuestas; si no se alcanza, mantiene el modelo. Si \(A_R\) son los clientes aceptados, \(m_i\) sus conteos de muestras reportados y \(w_i\) sus modelos, la media implementada se expresa como:

$$
w^{R+1}=\sum_{i\in A_R}\frac{m_i}{\sum_{j\in A_R}m_j}w_i .
$$

Los pesos anteriores se normalizan entre respuestas, pero no se divide cada actualización por sus pasos. El término proximal proviene de Prox. En §4.1 se seleccionó \(\mu=0\) en cuatro tareas y \(\mu=0{,}1\) en CelebA. La selección por pérdida y la aceptación según el plazo pueden cambiar la influencia de clientes y datos. [FedBalancer, §§3.2, 4.1 y 4.6](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf) · [Simulador, `update_model`, líneas 414–447 de la rama consultada](https://github.com/jaemin-shin/FedBalancer/blob/main/models/server.py#L414-L447)

```text
Servidor: seleccionar clientes y enviar modelo, umbral y plazo.
Clientes: seleccionar muestras por pérdida, entrenar dentro del presupuesto y enviar modelo y metadatos.
Servidor: recoger las respuestas a tiempo y agregar si se satisface el mínimo de respuestas.
Servidor: actualizar el historial y calcular el umbral y el plazo siguientes.
```

### 11.3. Evidencia y límites

La fig. 6 separa selección de muestras y control del plazo. En la configuración analizada, seleccionar muestras por sí solo empeora FEMNIST y mejora Reddit; el control del plazo junto a la selección mejora ambas curvas. Las colaboraciones con Oort, q-FFL y *Structured Updates* figuran en §4.5 y fig. 7. El banco Android observa variación de red entre rondas y ensayos. Los autores dejan como trabajo futuro la mejora de la predicción ante cambios de conectividad en tiempo real. La consistencia del objetivo y la influencia del plazo y la selección quedan como cuestiones para análisis adicional. [FedBalancer, §§4.4–4.6 y 5, figs. 6–8, pp. 445–447](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf#page=10)

## 12. Comparación experimental y temporal

### 12.1. Configuración experimental

| Factor | FedEff | FedBalancer |
|---|---|---|
| Datos y modelos | MNIST con regresión logística multinomial y MLP de 256 unidades ocultas. CIFAR-10 con CNN de dos capas convolucionales | FEMNIST, CelebA y UCI-HAR con CNN. Reddit y Shakespeare con LSTM. Banco físico solo con UCI-HAR |
| Clientes por tarea y selección | 10 de 10 en las comparaciones de calidad. Ejercicios con 20 perfiles y ejemplos de partición con 5 clientes | FEMNIST 712/100, CelebA 915/100, Reddit 813/100, Shakespeare 171/10 y UCI-HAR 30/5, población/seleccionados por ronda. Banco de 21 dispositivos de 13 modelos |
| Heterogeneidad estadística | IID equilibrado, IID desbalanceado por cantidad y non-IID por etiquetas. Estudio DLE con Dirichlet \(0{,}5\) para cantidad y \(0{,}1\) para etiquetas en los ejemplos indicados | Particiones naturales por usuario y tarea, sin barrido IID/non-IID equivalente |
| Perfiles computacionales y red | Tiempo por época uniforme en \([1,3]\), \([1,5]\) o \([1,7]\), tipos A, B y C. Subida \([0{,}1,1]\) y descarga \([0{,}1,0{,}5]\). Perfiles estáticos en las comparaciones | FLASH con trazas de más de 136.000 smartphones y unos mil tipos de dispositivo. Banco Android, Wi-Fi de campus y diez mediciones previas por dispositivo para configurar plazos fijos |
| Épocas, lotes y tasas | \(E_b=10\) y EDF \(0{,}5\) en tablas 5–6. Estudio DLE: SGD, \(b=10\), \(\eta=0{,}001\) para LR y MLP. Configuración separada completa de la CNN: no especificada en la comparación | Cinco épocas como máximo. \(b=100\) para Shakespeare y 10 para el resto. Tasas 0,001 para FEMNIST y CelebA, 2 para Reddit, 0,8 para Shakespeare y 0,005 para UCI-HAR. Prox como método local de referencia |
| Plazo y parciales | ERT con margen descrito y barrera de todos los participantes. Política de parciales: no especificada | Plazo adaptativo y menos épocas admitidas con Prox si el resultado llega a tiempo. El simulador aplica un mínimo de respuestas |
| Comparadores y presupuesto | FedAvg con 10 épocas, FedProx y FedNova con épocas asignadas aleatoriamente. Política aleatoria también en el análisis de espera. Rondas hasta el umbral, sin equiparación acreditada de pasos o ejemplos | FedAvg, Prox, plazos 1T y 2T, SmartPC (SPC), espera de todos (WFA) y selección de muestras. El horizonte procede, en el orden de tareas anterior, de 1000, 100, 600, 40 y 50 rondas de FedAvg+1T. Se usa el mismo horizonte temporal por tarea |
| Métricas y repeticiones | Exactitud, pérdida, PRD, PAD, espera, ERT, ACT y tiempo virtual. Semillas, repeticiones y dispersión no especificadas en tablas 5–6 | Exactitud final y tiempo hasta umbral. §4.1 informa tres semillas y media ± desviación estándar. Tabla 5 del banco informa dispersión |
| Hardware, comunicación y artefactos | Entrenamiento sobre hardware real con clientes simulados y tiempos federados sintéticos. Equipo concreto y bytes totales no especificados. Código público sin localizar | FLASH/LEAF. La publicación describe Python 3.6 y TensorFlow 1.14; el simulador actual documenta otro entorno. Banco: servidor Xeon Gold 6254, Android, Flower y TensorFlow Lite. Transferencia del modelo y metadatos sin presupuesto común de bytes en la comparación principal |

En FedEff, LR, MLP y CNN se asocian a los perfiles A, B y C, respectivamente. Comparar sus duraciones entre arquitecturas mezclaría tarea y perfil. En FedBalancer, las rondas de FedAvg+1T fijan el horizonte base, mientras que las rondas hasta el umbral de cada método quedan pendientes de extracción. [FedEff, *Simulation* y *Performance analysis*, tablas 2–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592536/) · [FedBalancer, §§4.1 y 4.6, tablas 1, 4 y 5](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf#page=8)

### 12.2. FedEff, tiempo virtual y calidad objetivo

El coste por cliente incluye descarga, cómputo y subida. En las tablas 5–6, la ronda dura lo que tarda el cliente más lento. \(R_\star\) denota el número de rondas hasta la exactitud objetivo.

$$
\mathrm{ACT}_i=\delta_i+E_i\sigma_i+\beta_i,\qquad
\mathrm{WT}_i=\max_j\mathrm{ACT}_j-\mathrm{ACT}_i,\qquad
T_\star=R_\star\max_i\mathrm{ACT}_i .
$$

Con respecto al modelo provisional del TFG, el máximo ya contiene las descargas individuales y el total publicado no suma un coste separado de agregación. Es **tiempo virtual con costes sintéticos**, no tiempo de pared del aprendizaje federado medido en dispositivos.

| Distribución y método | LR–MNIST | MLP–MNIST | CNN–CIFAR-10 |
|---|---:|---:|---:|
| **IID, tabla 5, umbral** | **92 %** | **98 %** | **70 %** |
| IID, FedAvg | 25 / 750 | 29 / 1363 | 34 / 2108 |
| IID, FedProx | 21 / 420 | 27 / 972 | 33 / 1518 |
| IID, FedNova | 20 / 440 | 25 / 950 | 30 / 1500 |
| IID, FedEff | **18 / 216** | **22 / 396** | **27 / 648** |
| **Non-IID, tabla 6, umbral** | **88 %** | **94 %** | **64 %** |
| Non-IID, FedAvg | 29 / 870 | 34 / 1598 | 41 / 2542 |
| Non-IID, FedProx | 24 / 480 | 31 / 1116 | 39 / 1794 |
| Non-IID, FedNova | 25 / 550 | 30 / 1140 | 37 / 1850 |
| Non-IID, FedEff | **22 / 264** | **26 / 468** | **35 / 840** |

Cada celda de resultados expresa **rondas / unidades virtuales**. Las tablas no desglosan el trabajo efectivamente gastado hasta el umbral ni indican el criterio de checkpoints o el tratamiento de ejecuciones que no lo alcanzan. [FedEff, tablas 5–6, pp. 17–18](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592536/pdf/#page=17)

### 12.3. FedBalancer, simulación con trazas y entrenamiento físico

En **FLASH**, la duración es simulada a partir de perfiles de dispositivos y trazas de disponibilidad y comunicación. El simulador consultado separa la ventana de selección de la fase de entrenamiento y comunicación, acota esta última por el plazo en la rama FedBalancer y no suma una latencia independiente para la agregación. Se distinguen clientes seleccionados, clientes que inician, clientes que completan trabajo y respuestas aceptadas. Si se espera a todos, el cliente más lento determina el tramo paralelo. Un plazo puede acotar ese tramo y modificar al mismo tiempo el conjunto de datos que influye en el modelo. [FedBalancer, §§3.3 y 4.1](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf#page=7) · [Fases del simulador, rama consultada](https://github.com/jaemin-shin/FedBalancer/blob/main/models/main.py#L136-L187)

El objetivo de cada tarea se fija con la mejor exactitud entre cuatro variantes FedAvg dentro del horizonte común. La **configuración común** recomendada es \(\{w,lss,dss,p\}=\{20,0{,}05,0{,}05,1{,}00\}\). **FedBalancer-A** selecciona el mejor resultado de exactitud final por tarea y **FedBalancer-S** el mejor resultado de aceleración. Sus resultados y presupuestos de ajuste deben distinguirse. [FedBalancer, §§4.1–4.2, tablas 1–2, pp. 443–444](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf#page=8)

| Tabla 1, aceleración / exactitud final, media ± DE | FEMNIST | CelebA | Reddit | Shakespeare | UCI-HAR |
|---|---|---|---|---|---|
| FedAvg+1T | 1,00±0,00 / 0,796±0,007 | 0,97±0,05 / 0,851±0,005 | 0,08±0,12 / 0,090±0,001 | 0,24±0,22 / 0,399±0,020 | 0,49±0,36 / 0,814±0,029 |
| FedAvg+2T | 0,59±0,01 / 0,763±0,009 | 0,59±0,04 / 0,824±0,010 | 0,58±0,07 / 0,104±0,000 | 0,39±0,10 / 0,373±0,046 | 0,68±0,07 / 0,819±0,014 |
| FedAvg+SPC | 0,71±0,02 / 0,777±0,004 | 0,80±0,14 / 0,829±0,013 | 0,87±0,08 / 0,112±0,001 | 0,56±0,10 / 0,416±0,017 | 0,91±0,13 / 0,840±0,016 |
| FedAvg+WFA | 0,33±0,20 / 0,594±0,205 | 0,54±0,04 / 0,813±0,020 | 1,00±0,00 / 0,113±0,001 | 1,00±0,00 / 0,439±0,017 | 0,68±0,07 / 0,819±0,014 |
| Prox+1T | 0,99±0,02 / 0,795±0,008 | 1,05±0,03 / 0,855±0,002 | 2,87±0,43 / 0,121±0,005 | 1,14±0,16 / 0,476±0,003 | 0,96±0,09 / 0,849±0,008 |
| Prox+2T | 0,65±0,02 / 0,767±0,006 | 0,75±0,04 / 0,833±0,010 | 3,63±0,43 / 0,127±0,005 | 1,00±0,14 / 0,457±0,003 | 0,68±0,07 / 0,819±0,014 |
| SampleSelection | 1,01±0,02 / 0,799±0,006 | 1,03±0,06 / 0,852±0,002 | 1,52±0,38 / 0,118±0,001 | 0,85±0,24 / 0,439±0,021 | 0,90±0,05 / 0,845±0,008 |
| FedBalancer común | 1,57±0,03 / 0,815±0,006 | 1,43±0,07 / 0,862±0,006 | 4,48±0,23 / 0,146±0,001 | 1,20±0,10 / 0,489±0,004 | 1,56±0,28 / 0,855±0,034 |
| FedBalancer-A | 1,60±0,06 / 0,820±0,003 | 1,52±0,07 / 0,873±0,004 | 4,08±0,76 / 0,154±0,000 | 1,31±0,28 / 0,505±0,004 | 1,39±0,43 / 0,893±0,008 |
| FedBalancer-S | 1,71±0,01 / 0,819±0,002 | 1,67±0,04 / 0,859±0,006 | 4,99±0,42 / 0,148±0,003 | 1,83±0,14 / 0,488±0,001 | 1,98±0,48 / 0,863±0,010 |

En el **banco Android**, se mide entrenamiento distribuido en hardware físico. La fig. 8 separa cómputo y red para dos teléfonos. El coeficiente de variación medio de la latencia de comunicación que informa el texto es **0,59 en el banco** y **0,40 en simulación**. Las condiciones de red varían entre experimentos. [FedBalancer, §4.6, tabla 4 y fig. 8, pp. 445–446](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf#page=11)

| Tabla 5, banco UCI-HAR | Aceleración | Exactitud |
|---|---:|---:|
| FedAvg+1T | 0,99±0,03 | 0,852±0,020 |
| FedAvg+2T | 0,75±0,30 | 0,800±0,034 |
| FedAvg+SPC | 0,61±0,35 | 0,849±0,013 |
| FedAvg+WFA | 0,92±0,07 | 0,846±0,007 |
| FedProx+1T | 1,03±0,23 | 0,860±0,007 |
| FedProx+2T | 0,90±0,20 | 0,860±0,013 |
| SampleSelection | 0,99±0,13 | 0,846±0,014 |
| FedBalancer | **1,33±0,08** | **0,885±0,017** |

La **tabla 5, p. 445**, presenta \(1{,}33\pm0{,}08\). El **texto de §4.6, p. 446** informa \(1{,}34\times\) frente a los comparadores FedAvg y \(1{,}29\times\) frente a Prox. Quedan pendientes el umbral exacto por semilla, la cadencia efectiva de evaluación, el número de pasos y rondas hasta él y la agregación de las ejecuciones que no lo alcanzan. Las aceleraciones de distintas configuraciones y naturalezas de tiempo se interpretan dentro de cada comparación. [FedBalancer, §§4.1–4.2 y 4.6, tablas 1 y 5](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf#page=10)

## 13. Auditoría matemática y metodológica

### 13.1. Función suelo y ACT en FedEff

Las ecs. (26) y (28) y la tabla 8 asignan **3 y 6 épocas**, respectivamente, a los dos primeros clientes del ejemplo. La auditoría propia recalculó la función suelo y los ACT con `Decimal` de Python estándar.

| Cliente | ERT | Cómputo disponible | Tiempo por época | Comunicación | Épocas publicadas / correctas | ACT publicado / corregido |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 15 | 14,52 | 4,95 | 0,48 | 3 / **2** | 15,33 / **10,38** |
| 2 | 15 | 14,43 | 2,52 | 0,57 | 6 / **5** | 15,69 / **13,17** |

$$
\left\lfloor 14{,}52/4{,}95\right\rfloor=2,\qquad
\mathrm{ACT}_1=2\cdot4{,}95+0{,}48=10{,}38.
$$

$$
\left\lfloor 14{,}43/2{,}52\right\rfloor=5,\qquad
\mathrm{ACT}_2=5\cdot2{,}52+0{,}57=13{,}17.
$$

Con \(\sigma_i>0\), costes exactos y no negativos, cómputo disponible no negativo y sin costes adicionales omitidos, la desigualdad \(E_i\sigma_i\le CT_i\) implica \(\mathrm{ACT}_i\le\mathrm{ERT}\) para estos clientes. La tabla 7 da medias recalculadas de **2,75 / 0,454 / 0,298** para cómputo, subida y descarga. El texto usa **2,69 / 0,57 / 0,28**. Ambas ternas conservan el ERT de **15** en el ejemplo al aplicar el techo. Los resultados redondeados y los ACT de la tabla 8 se conservan como valores publicados, acompañados de la corrección. La discrepancia no permite inferir el redondeo usado en los experimentos principales ni invalidar sus resultados en bloque. [FedEff, pp. 18–19, tablas 7–8 y ecs. (23)–(32)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592536/pdf/#page=19)

### 13.2. Aceleración, reducción y comparabilidad

$$
\mathrm{aceleración}=\frac{T_{\mathrm{base}}}{T_{\mathrm{método}}},
\qquad
\mathrm{reducción}=1-\frac{T_{\mathrm{método}}}{T_{\mathrm{base}}}.
$$

- **FedEff, LR IID al 92 %.** \(750/216=3{,}472222\ldots\) y \(1-216/750=71{,}2\%\) de reducción en unidades virtuales. La comparación de la tabla 5 incluye políticas de épocas diferentes y una inicialización propia de FedEff. [Tabla 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592536/pdf/#page=17)
- **FedBalancer, FLASH.** \(4{,}48\times\) equivale algebraicamente al **77,68 %** de reducción frente a su referencia para Reddit. [Tabla 1](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf#page=8)
- **FedBalancer, Android.** \(1-1/1{,}34\approx25{,}37\%\) para el cociente descrito en §4.6 frente a FedAvg. La transformación de ese cociente no determina la media de las reducciones por ejecución. Se conserva separada de \(1{,}33\pm0{,}08\) de la tabla 5. [Tabla 5 y §4.6](https://nmsl.kaist.ac.kr/pdf/MobiSys22_FedBalancer.pdf#page=10)

La validación visual directa cubrió las tablas 1, 4 y 5 y las figuras 6 y 8 de FedBalancer. De FedEff se consultaron el XML y el PDF indexado; el render directo de las páginas no estuvo disponible. El código de FedBalancer se consultó por rama y archivo, sin fijar commit ni ejecutar el artefacto. Los tiempos se comparan dentro de cada entorno. La posible interacción entre inicialización, presupuesto y ajuste requiere controles separados.

## 14. Comparación con FedAvg, FedProx y FedNova

| Método | Asignación, selección y aceptación | Agregación, proximalidad, normalización y escala | Consistencia, deriva y evidencia |
|---|---|---|---|
| **FedAvg** | Épocas y minibatch configurados. Pasos distintos si varían los tamaños locales. Selección parcial; convención histórica exacta de ponderación pendiente en el TFG. Sin control de plazo propio | Media por tamaños. Sin proximalidad ni división de actualizaciones por pasos; el trabajo entra en la magnitud de la actualización | El trabajo desigual puede alterar la influencia efectiva. La heterogeneidad estadística puede inducir deriva. Evidencia principalmente en rondas; el suplemento también cuenta cálculos de gradientes |
| **FedProx** | Tolera trabajo parcial mediante condiciones de precisión local. La decisión de aceptar y el término proximal son mecanismos distintos | Media ponderada de resultados locales y término proximal \(\mu\). Sin normalización explícita general por trabajo ni escala global adaptativa propia | Garantías de convergencia bajo supuestos; la proximidad puede contener deriva. Evidencia principalmente por rondas |
| **FedNova** | Admite pasos variables y esquemas parciales. La política que reparte el trabajo queda separada | Normaliza por coeficientes del solver, conserva pesos estadísticos en su formulación y separa una escala global \(\tau_{\mathrm{eff}}\). Compatible con varios solvers, incluido el proximal analizado | Corrige el desajuste del objetivo bajo sus supuestos; la deriva puede persistir. Evidencia por rondas |
| **FedEff** | Épocas por ERT, conjunto fijo, participación completa y perfiles estáticos en la evaluación principal | Media por muestras, sin proximalidad, normalización por trabajo ni escala global adaptativa | PRD/PAD y pérdida describen trayectorias empíricas. Tiempos virtuales sintéticos. Política de asignación ligera para CPU |
| **FedBalancer** | Adapta muestras y plazo; admite entrenamientos locales más cortos que entregan a tiempo | Prox en la configuración principal y media de respuestas ponderadas por muestras en el simulador. Sin división por pasos ni escala global adaptativa propia | Selección por pérdida y llegada a tiempo pueden cambiar objetivo efectivo y participación. Evidencia empírica mediante trazas y banco físico |

Localizadores de contraste: algoritmo 1 y suplemento de [FedAvg](https://proceedings.mlr.press/v54/mcmahan17a.html); algoritmo 2, §4 y apéndice C.3 de [FedProx](https://proceedings.mlsys.org/paper_files/paper/2020/file/1f5fe83998a09396ebe6477d9475ba0c-Paper.pdf); §§4–6, ecs. (6), (11)–(12) y apéndices G–H de [FedNova](https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf). Véanse también las [fichas de FedAvg](semana_04_dia_02.md), [FedProx](semana_04_dia_03.md) y [FedNova](semana_04_dia_04.md).

## 15. Antecedente directo de Zeng et al.

Yan Zeng, Xin Wang, Junfeng Yuan, Jilin Zhang y Jian Wan (2022), *Local Epochs Inefficiency Caused by Device Heterogeneity in Federated Learning*, *Wireless Communications and Mobile Computing*, artículo **6887040**, DOI **`10.1155/2022/6887040`**. [Artículo original](https://onlinelibrary.wiley.com/doi/10.1155/2022/6887040)

El **§3.4, la ec. (12) y el algoritmo 2** describen una combinación de predicción del tiempo de entrenamiento local, asignación individual por una ventana temporal \(T\) y agregación FedNova. El predictor estima \(T_{\mathrm{train},i}\), el tiempo de una época para el cliente \(i\). La regla es:

$$
E_i=\left\lfloor\frac{T}{T_{\mathrm{train},i}}\right\rfloor.
$$

La **propuesta federada** figura en §3.4. Los **experimentos del §4** evalúan el predictor y la reducción de variables y datos del propio predictor con perfiles de GPU. Eso acota la evidencia sobre el resultado federado conjunto. La combinación básica de asignación temporal de épocas y FedNova tiene, por tanto, un antecedente publicado y no puede reivindicarse como inédita. La revisión formal y la eventual importación de Zeng et al. son candidatas para la semana 5. Zeng, FedaGrac, FedShuffle y ADEL-FL quedan fuera de las incorporaciones aprobadas de esta jornada.

## 16. Factibilidad experimental

| Nivel de reproducción | FedEff | FedBalancer |
|---|---|---|
| Completa | Requiere resolver las convenciones del ejemplo, obtener el detalle de configuración y semillas y armonizar el coste de inicialización. No se localizó código público | Requiere fijar revisión del artefacto, diferencias de entorno, perfiles y plataforma Android heterogénea para reproducir el banco |
| Simplificada en CPU | Regresión logística o MLP, MNIST y perfiles documentados. Registrar por separado épocas, pasos, ejemplos, estimación y ACT virtual | CNN pequeña y trazas o perfiles documentados para aislar control de plazos. Añadir selección por pérdida implica instrumentar pérdidas por ejemplo, historial y envíos tardíos |
| Inspirada en el mecanismo | Asignación por presupuesto sobre costes calibrados, con redondeo, cero pasos y margen definidos explícitamente | Control de plazo separado de la selección de muestras y de la ponderación de respuestas |
| Integración conceptual en Flower | Transmitir asignaciones individuales y devolver telemetría y trabajo real. La agregación convencional es separable de la política | Coordinar plazos, timeouts, estados de selección y aceptación. Hay un banco público que reutiliza Flower, con un coste conceptual mayor si se conserva la selección de muestras |

Los perfiles calibrados requerirían medir por separado cómputo, subida y descarga, además de explicitar qué costes de selección y agregación se modelan. Las duraciones, el uso de memoria y los requisitos de hardware de una futura reproducción en el equipo del TFG siguen sin medirse. [Datos y algoritmo de FedEff](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592536/) · [Simulador FedBalancer](https://github.com/jaemin-shin/FedBalancer) · [Banco FedBalancer](https://github.com/jaemin-shin/flower-FedBalancer-testbed)

## 17. Implicaciones científicas

**Cobertura:** 1 = explícita, 2 = bajo supuestos restrictivos, 3 = sin abordar en la publicación revisada, 4 = pendiente de ampliar en la literatura.

| Cuestión | FedEff | FedBalancer |
|---|---|---|
| Asignación adaptativa de pasos | 2 · Calcula épocas individuales por perfil y las conserva | 2 · Cambia las muestras y el trabajo que cabe dentro del plazo |
| Presupuesto temporal por ronda | 1 · ERT y margen | 1 · Plazo adaptativo |
| Escalado global adaptativo | 3 | 3 |
| Capacidad dinámica | 2 · Recalibración descrita; ensayos estáticos | 2 · Variabilidad observada; predicción en tiempo real pendiente |
| Tiempo hasta calidad | 1 · Virtual | 1 · Trazas y banco físico |
| Consistencia del objetivo | 3 · PRD/PAD describen trayectorias | 3 · La utilidad del controlador mide otro aspecto |
| Correlación capacidad–datos | 3 | 3 |
| Participación parcial | 3 en la comparación principal | 1 · Selección y respuestas aceptadas |
| Clientes con cero pasos | 3 · Regla pendiente | 2 · Expiración y respuestas exitosas, sin auditoría específica de cero pasos |
| Coste de comunicación | 1 · Subida y descarga sintéticas | 1 · Perfiles y medición de red |
| Presupuesto computacional total | 3 · Sin equiparación en pasos o ejemplos | 3 · Horizonte temporal común |

Como ampliación de literatura de nivel 4 quedan la normalización bajo presupuestos adaptables, el muestreo dependiente de la capacidad y el escalado global variable. La cobertura de la tabla se limita a estas dos publicaciones.

**Interpretación propia.** La política de FedEff puede analizarse junto con la normalización de FedNova si se registra el trabajo y se escoge la escala a partir del solver real. En FedBalancer esa normalización actuaría sobre las respuestas recibidas. El filtrado de muestras por pérdida y la probabilidad de llegar a tiempo pueden cambiar la contribución estadística incluso tras corregir el peso por pasos. Un efecto sobre deriva local no establece por sí solo un efecto de consistencia del objetivo, y una mejora en rondas no establece el signo de una mejora temporal.

**Recomendaciones provisionales para el TFG:**

- Iniciar con participación completa y controlar la inicialización, incluido su coste.
- Separar la asignación de trabajo de la regla de agregación. Evaluar normalización y escalado con ablaciones separadas.
- Fijar presupuestos comparables y registrar pasos, épocas, minibatches y ejemplos. Controlar el presupuesto de ajuste de hiperparámetros.
- Predefinir el umbral de calidad y la cadencia de evaluación. Registrar explícitamente el agotamiento del presupuesto sin alcanzar el objetivo.
- Separar tiempo de pared de la ejecución local, tiempo virtual de un modelo y tiempo simulado con trazas. Registrar la comunicación y los clientes que realmente contribuyen.

Estas recomendaciones quedan sujetas a revisión científica y metodológica. Los candidatos y las preguntas de continuidad no constituyen una aprobación de baselines ni de protocolo.

## 18. Preguntas abiertas

1. Bajo un mismo presupuesto en pasos o ejemplos, ¿cuánto del efecto temporal procede de redistribuir el trabajo y cuánto de cambiar la agregación?
2. Si la capacidad de cómputo se correlaciona con los datos, ¿qué diferencia hay entre corregir el peso por pasos y corregir la probabilidad de que una actualización llegue a tiempo?
3. ¿Cómo afectan los clientes con cero pasos, los parciales y el margen de red a la dirección agregada y a la escala efectiva?
4. ¿Qué costes de ronda deben medirse en CPU para calibrar el simulador y qué resultados se mantienen al variar los perfiles de red?
5. ¿Cómo cambia la comparación si el umbral y la cadencia de evaluación se fijan de antemano y se registran las ejecuciones que consumen el presupuesto sin alcanzarlo?

## 19. Integración bibliográfica

El estudiante importó manualmente las dos publicaciones aprobadas en Zotero. Better BibTeX produjo las dos entradas en [`references.bib`](../../../references/references.bib) y mantuvo la integridad y el orden relativo de las seis anteriores. Se verificaron los DOI, los títulos normalizados, la autoría y su orden, los años, los tipos de entrada y el artículo o intervalo de páginas. El ISBN de Yang se conserva como **`978-1-68173-698-3`**.

| Clave definitiva | Tipo y referencia preferente |
|---|---|
| `narmadhaFedEffEfficientFederated2025` | `@article`, *Scientific Reports* 15(1), artículo 38860, [DOI](https://doi.org/10.1038/s41598-025-22672-1) |
| `shinFedBalancerDataPace2022` | `@inproceedings`, ACM MobiSys 2022, pp. 436–449, [DOI](https://doi.org/10.1145/3498361.3538917), [preprint](https://arxiv.org/abs/2201.01601) |

Se incorporaron esas dos filas al final de la [matriz bibliográfica](../../papers/literature-matrix.csv), con las claves definitivas y el estado `revision_exploratoria_realizada; revision_cientifica_preliminar_aprobada; implementacion_y_reproduccion_pendientes`. Los ocho registros de la matriz y las ocho entradas BibTeX corresponden a colecciones que cumplen funciones distintas. La matriz conserva candidatos preliminares y BibTeX incluye referencias generales del TFG. Las dos publicaciones incorporadas mantienen el nivel exploratorio, distinto de las fichas técnicas exhaustivas de FedAvg, FedProx y FedNova.

## 20. Verificación final

- **Matriz:** lectura estricta con Python estándar, 15 columnas, 8 registros únicos, claves contrastadas con BibTeX y ausencia de duplicados. Se conservó byte a byte la cabecera y las seis filas anteriores, con sus estados, orden, UTF-8 y CRLF de la copia de trabajo.
- **Bibliografía:** el diff de Better BibTeX añade únicamente dos entradas. Las seis anteriores y el ISBN original de Yang están íntegros.
- **Nota:** revisión independiente del archivo nuevo, con 20 apartados, UTF-8, fórmulas, cálculos, tablas, localizadores y enlaces. Los ejemplos de configuración usan el perfil del usuario y no contienen credenciales. Se conservan las limitaciones de acceso visual a FedEff, del commit del código de FedBalancer y del TOML histórico.
- **Git:** tras la actualización científica quedan modificadas la matriz y la exportación automática de BibTeX, y la nota queda como archivo nuevo sin seguimiento. Esta fase concluye antes del cierre documental, con staging, commit y push pendientes de una fase posterior.

### 20.1. Cierre de la jornada y balance de la semana 4

El usuario revisó y aprobó la actualización científica del día 20 y autorizó el cierre documental. Se deja constancia de la **planificación v2.1**, la jornada **20 de 121**, la fecha prevista **18/12/2026** y la ejecución **07/12/2026**. Las tres horas son la dedicación prevista. El contenido aprobado anterior al cierre ocupaba **468 líneas, 20 apartados y 10 bloques matemáticos** y se conserva íntegro.

| Jornada | Plan y ejecución | Trabajo documentado |
|---|---|---|
| [16](semana_04_dia_01.md) | 14/12 y 02/12/2026 | Configuración y validación de OpenAlex MCP. Identificación de las fuentes primarias y primera matriz exploratoria de FedAvg, FedProx y FedNova. |
| [17](semana_04_dia_02.md) | 15/12 y 04/12/2026 | Estudio técnico exhaustivo de FedAvg. Derivaciones sobre trabajo desigual, gradientes y convenciones bajo participación parcial. |
| [18](semana_04_dia_03.md) | 16/12 y 04/12/2026 | Estudio técnico exhaustivo de FedProx. Regularización, precisión local, parciales y condiciones de convergencia. |
| [19](semana_04_dia_04.md) | 17/12 y 04/12/2026 | Estudio técnico exhaustivo de FedNova. Normalización y escala, inconsistencia del objetivo y auditoría acotada de (69) y (142). Alcance del teorema 3 completo pendiente. |
| 20 | 18/12 y 07/12/2026 | Verificación de dependencias y del repositorio de partida; procedencia, instalación y validación de arXiv MCP; cribado y comparación exploratoria de FedEff y FedBalancer; auditoría matemática de FedEff; antecedente de Zeng et al.; dos importaciones manuales en Zotero, exportación automática, ampliación de la matriz y creación de esta nota. |

**Síntesis científica semanal.** FedAvg es la referencia convencional y el trabajo desigual puede inducir ponderaciones efectivas. FedProx combina soluciones de distinta precisión y regularización que modifica trayectorias; la proximalidad no garantiza corregir toda inconsistencia. FedNova corrige en su marco el desajuste explícito de ponderaciones mediante normalización dependiente del solver y una escala global separada; pueden persistir deriva y decisiones de asignación. FedEff asigna épocas y agrega convencionalmente, con evidencia de tiempo virtual. FedBalancer incorpora selección de muestras, adaptación de plazos y criterios de aceptación, con evidencia simulada y física. Zeng et al. aporta un antecedente directo cuya revisión formal está pendiente (§15). Los niveles de estudio y los resultados de tiempo se interpretan según la evidencia de cada publicación.

**Bibliografía al cierre.** La [matriz](../../papers/literature-matrix.csv) tiene 15 columnas y ocho registros: tres estudios técnicos, dos revisiones exploratorias y tres candidatos preliminares identificados mediante Yang. El [BibTeX](../../../references/references.bib) tiene ocho claves únicas, conserva sus seis entradas previas y no representa necesariamente el mismo conjunto que la matriz. Claves, DOI, estados y controles en §§19–20. Las valoraciones 9,7/10, 9,6/10 y 9,9/10 corresponden a los entregables del día 20.

### 20.2. Registro de MCP y estado técnico

| Jornada y operación | arXiv | OpenAlex | Total |
|---|---:|---:|---:|
| Día 16, validación de OpenAlex registrada por el usuario | 0 | 9 | 9 |
| Día 20, validación local | 8 | 0 | 8 |
| Día 20, validación directa en Codex tras reinicio | 1 | 0 | 1 |
| Día 20, investigación bibliográfica | 9 | 3 | 12 |
| **Día 20** | **18** | **3** | **21** |
| **Total documentado de ambas jornadas** | **18** | **12** | **30** |

Las nueve llamadas del día 16 constan en el [§2 de su nota](semana_04_dia_01.md#2-openalex-mcp-configuración-y-validación-delimitada) y abarcan `search_works`, `get_work` y `get_my_account`. La inicialización y el descubrimiento de herramientas del cliente local no se cuentan como llamadas efectivas a herramientas. No se repitieron llamadas durante el cierre. La instalación, el comando reproducible, las 19 herramientas anunciadas, las operaciones probadas y la incidencia histórica del TOML constan en §§1–8. OpenAlex y Serena estaban habilitados y disponibles en la última comprobación. La falta de una copia anterior identificada impide verificar retrospectivamente la igualdad de todos los parámetros del TOML.

### 20.3. Estado científico y prioridades

Siguen pendientes las autoevaluaciones individuales, implementación, reproducción experimental, factibilidad en CPU, calibración temporal, selección definitiva de baselines, protocolo, contribución y validación del tutor. Pendientes específicos: discrepancia histórica del TOML, redondeo experimental de FedEff, revisión exacta del código consultado de FedBalancer y revisión formal de Zeng et al. La auditoría matemática del §13 se acota al ejemplo publicado. Los [controles provisionales](../../decisions.md) y las [prioridades y preguntas](../../questions.md) ordenan el trabajo posterior. Se conserva el estado de seguimiento del tutor del 07/12/2026, sin comunicación, respuesta ni aprobación acreditadas.

### 20.4. Traspaso de contexto para la semana 5

La **p. 10 del PDF de planificación v2.1**, consultada en la copia local fuera del repositorio, sitúa la **semana 5 entre el 21 y el 27/12/2026**. El hito es identificar qué problemas del trabajo local desigual ya cubre la literatura y qué queda pendiente. La jornada 21 incluye el seguimiento quincenal del tutor, búsqueda de trabajos con pasos locales variables y priorización según la pregunta. El resto de la semana prevé estudiar dos trabajos de trabajo local heterogéneo y dos de stragglers/plazos, contrastar normalización y antecedentes, y preparar la matriz verificada, dos a tres páginas de estado del arte y preguntas para el tutor. El calendario se conserva como planificación.

> **Tema y estado.** Aprendizaje federado horizontal síncrono con heterogeneidad computacional, trabajo local desigual y su efecto en agregación, consistencia y tiempo hasta calidad. Jornadas 16–20 y semana 4 cerradas documentalmente. FedAvg, FedProx y FedNova tienen estudios técnicos. FedEff y FedBalancer tienen revisiones exploratorias incorporadas. La matriz y BibTeX tienen ocho registros o entradas cada uno, con funciones distintas.
>
> **Contexto mínimo.** Leer [AGENTS.md](../../../AGENTS.md), [memoria](../../../MEMORIA_PROYECTO_TFG.md), [alcance](../../scope.md), [decisiones](../../decisions.md), [preguntas](../../questions.md) y, bajo demanda, [matriz](../../papers/literature-matrix.csv). Usar el índice de los días 16–20 de §20.1 para consultar solo los pasajes necesarios. Mantener una conversación por semana.
>
> **Herramientas y prioridades.** OpenAlex MCP, arXiv MCP 0.8.2, Zotero/Better BibTeX y `literature-audit` operativos dentro del alcance probado. Zeng et al., DOI `10.1155/2022/6887040`, es un antecedente directo. Priorizar su revisión y mantener FedaGrac, FedShuffle y ADEL-FL como candidatos. Distinguir resultados, hipótesis e interpretaciones, y verificar las fuentes primarias antes de proponer cambios.
>
> **Decisiones y restricciones.** Baselines, framework, presupuesto experimental, calibración, protocolo, contribución y tutoría siguen pendientes. Conservar `scope.md` y la configuración. Gestionar referencias con Better BibTeX y revisar las propuestas antes de incorporarlas. La primera jornada prevista es el 21/12/2026: seguimiento quincenal del tutor con autorización de envío, búsqueda de pasos locales variables y priorización. La semana 5 queda sin iniciar hasta la instrucción del usuario.

### 20.5. Verificación del cierre

Se cerró la documentación usando como base el commit del día 19, `69a83ebd0c0f726b66ac9f4ab0cae79e7bf06a1e`. La memoria, decisiones y preguntas enlazan este registro. La matriz y el BibTeX ya aprobados, el alcance y las notas previas se conservaron. Se verificaron por separado los cambios con seguimiento y esta nota nueva. En esa fase, el cierre quedó pendiente de autorización para staging, commit y push.

**Actualización de trazabilidad del día 21 (07/12/2026):** el cierre de semana 4 se publicó posteriormente en `fc04967129ba165f01e7f96dfd2b92c59f73fb0a`, confirmado en Git al iniciar semana 5. Los estados de las fases previas se conservan como históricos. La continuidad actual está en la [nota del día 21](../semana5/semana_05_dia_01.md); esta precisión no altera el contenido científico aprobado ni autoriza el versionado del día 21.
