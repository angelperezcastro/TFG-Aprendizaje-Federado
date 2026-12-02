# Semana 4 — Día 1: Identificación bibliográfica y primera matriz comparativa

**Fase:** Revisión bibliográfica y preparación de la propuesta\
**Fecha planificada:** 14/12/2026\
**Fecha real de realización:** 02/12/2026\
**Jornada:** 16 de 121 previstas; semana 4, día de trabajo 1\
**Dedicación planificada:** 3 horas; no es un registro de horas reales\
**Referencia Git de partida:** `b7db992a20b7dfef946412fb89f8996ce04c52ca`\
**Estado:** cierre documental del día 16 por instrucción del usuario; revisión bibliográfica exploratoria aprobada, con estudio técnico individual de FedAvg, FedProx y FedNova pendiente. Sin implementación, experimentos ni contribución definitiva. Sin commit ni push en este cierre.

## 1. Objetivo, fuentes y procedencia

La jornada inicia anticipadamente la revisión bibliográfica de la planificación v2.1: comprobar el acceso a literatura, distinguir versiones y preparar la primera comparación de FedAvg, FedProx y FedNova. El adelanto de doce días naturales respecto al 14/12 no modifica los hitos ni demuestra horas trabajadas o dominio personal.

Se recuperan [AGENTS.md](../../../AGENTS.md), la [memoria de continuidad](../../../MEMORIA_PROYECTO_TFG.md), [scope.md](../../scope.md), [decisions.md](../../decisions.md), [questions.md](../../questions.md) y el [cierre de fundamentos del día 15](../semana3/semana_03_dia_05.md). Se utiliza [literature-audit](../../../.agents/skills/literature-audit/SKILL.md), existente y codificada en UTF-8. No se repiten búsquedas ni auditorías al redactar este cierre.

| Procedencia | Evidencia conservada | Límite |
|---|---|---|
| Registro de jornada comunicado por el usuario | Configuración y pruebas de OpenAlex; depuración de Zotero y exportación Better BibTeX | No son nuevas pruebas realizadas durante este cierre |
| Revisión exploratoria anterior de esta conversación | Consulta de los originales y propuesta de tres filas con localizadores | No equivale al estudio técnico individual completo |
| Revisión humana y externa comunicada por el usuario | Aprobación y seis correcciones expresas | No supone aprobación del tutor de hipótesis, baselines o contribución |
| Comprobaciones locales de Codex | HEAD, seis claves BibTeX, aplicación y validación del CSV | No reproducen los experimentos publicados |
| Explicaciones y soluciones razonadas | Primer contraste de mecanismos y conceptos científicos | El cuestionario abierto no fue respondido ni evaluado individualmente |

El usuario comunica que la jornada comenzó con el repositorio limpio y la semana 3 cerrada. Se verifica localmente el commit de partida `b7db992`. Al iniciar este cierre ya estaban modificados BibTeX por el trabajo bibliográfico anterior y la matriz por la incorporación aprobada; esos cambios no se atribuyen a la redacción de la nota.

## 2. OpenAlex MCP: configuración y validación delimitada

Según el registro validado de la jornada proporcionado por el usuario:

| Elemento | Estado registrado |
|---|---|
| Servidor oficial | `https://mcp.openalex.org/mcp` |
| Configuración | Global, Streamable HTTP; servidor habilitado |
| Autenticación | OAuth completada correctamente |
| Herramientas disponibles | 19 en el momento de la comprobación |
| Operaciones efectivamente probadas | `search_works`, `get_work` y `get_my_account` |
| Llamadas reales satisfactorias | 9 en total, sin desglose adicional inventado |
| Cuota restante | No verificable mediante las herramientas consultadas |

OpenAlex queda configurado y funcionalmente validado **para las operaciones probadas**. La disponibilidad de 19 herramientas no demuestra el funcionamiento de todas ellas. Este cierre no realiza nuevas llamadas, no consulta configuración privada ni registra credenciales, respuestas de autenticación o datos de cuenta.

La skill `literature-audit` se utilizó y quedó validada en el flujo de identificación bibliográfica y preparación de matriz: fuentes primarias, separación de evidencias, localizadores, propuesta previa y aplicación tras revisión. Esta validación de uso no garantiza cualquier auditoría futura ni la corrección de implementaciones.

## 3. Incidencias de identificación y versiones

| Artículo | Incidencia registrada | Referencia que se conserva |
|---|---|---|
| FedAvg | OpenAlex mezcla metadatos del preprint de 2016 y de AISTATS 2017 | Publicación original de AISTATS 2017 |
| FedProx | El registro OpenAlex corresponde al preprint de 2018 | Publicación oficial de MLSys 2020 |
| FedNova | La resolución por arXiv puede devolver una publicación posterior de IEEE de 2021 | Publicación original de NeurIPS 2020 |

Los DOI de arXiv no se etiquetan como DOI editoriales de las publicaciones de conferencia. Las fuentes primarias prevalecen frente al agregador. Se recuperan estas incidencias del trabajo validado de la jornada, sin repetir consultas.

## 4. Zotero, Better BibTeX e integridad bibliográfica

El usuario confirma seis referencias únicas en Zotero, resolución de duplicados de FedAvg y FedNova, corrección de FedProx como artículo en conferencia y comprobación de la exportación automática de Better BibTeX. La inspección local de [references.bib](../../../references/references.bib) confirma seis claves únicas, incluidas las tres utilizadas en la matriz:

| Artículo | Clave Better BibTeX |
|---|---|
| FedAvg | `pmlr-v54-mcmahan17a` |
| FedProx | `liFederatedOptimizationHeterogeneous2020` |
| FedNova | `NEURIPS2020_564127c0` |

Se conserva el ISBN correcto de Yang, **978-1-68173-698-3**, aunque el PDF presente la errata indicada por el usuario en la página de créditos. No se vuelve a corregir por esa discrepancia. En este cierre no se modifica BibTeX, no se abre Zotero ni se repite la prueba de exportación.

## 5. Conocimientos científicos abordados y relación con el TFG

| Tema | Síntesis exploratoria | Relación o límite para el TFG |
|---|---|---|
| FedAvg | Entrenamiento local y promedio ponderado para reducir comunicación | Referencia candidata; más épocas pueden implicar más pasos según tamaño y minibatch |
| FedProx | Término proximal y aceptación de cantidades variables de trabajo local | Distinguir regularización, retención de actualizaciones y política de muestreo |
| FedNova | Normalización de actualizaciones para abordar inconsistencia del objetivo | Depende del optimizador local; no es una política óptima de asignación de trabajo |
| Heterogeneidad | Distribución estadística, capacidad computacional y trabajo realizado son factores distintos | Separar efectos e interacciones |
| Influencia efectiva | El trabajo desigual puede alterar la contribución efectiva de los clientes | Los pesos explícitos por muestras no pasan a ser pesos explícitos por pasos |
| Deriva e inconsistencia | La deriva concierne a trayectorias locales; la inconsistencia, al desajuste respecto al objetivo pretendido | No usarlas como sinónimos ni interpretar una corrección como solución a toda heterogeneidad |
| Convergencia y tiempo | Consistencia del objetivo, progreso por rondas y eficiencia temporal son propiedades distintas | Separar tiempo físico medido y tiempo virtual simulado |

La síntesis recupera la revisión anterior y las filas aprobadas, cuyos localizadores figuran en §13 y en la matriz. No reproduce todavía todas las ecuaciones, demostraciones o condiciones de convergencia. Los resultados teóricos y experimentales pertenecen a los artículos; el TFG no ha producido resultados experimentales propios.

## 6. Matriz bibliográfica: incorporación revisada y estado

La [matriz](../../papers/literature-matrix.csv) conserva las 15 columnas originales y los tres registros indirectos mediante Yang, sin alterar sus campos ni su estado. Se añadieron exclusivamente FedAvg, FedProx y FedNova, con sus claves verificadas como identificadores: seis registros en total, sin duplicados. No se incorporaron SCAFFOLD ni otros artículos a la matriz en esta jornada.

La propuesta se entregó sin modificar archivos, siguiendo el punto 9 de `literature-audit`. Tras la revisión científica humana y externa comunicada por el usuario, este autorizó la incorporación con seis ajustes, ya aplicados:

1. FedAvg: estancamiento o divergencia con E elevado observados en determinadas configuraciones, especialmente Shakespeare LSTM; no afirmación universal.
2. FedProx: 30 clientes sintéticos del apéndice C.1.
3. FedProx: escenarios con 0 %, 50 % y 90 % de stragglers de §5.2; distinción entre muestreo teórico y experimental conservada.
4. FedNova: interpretación preliminar propia de que normalizar actualizaciones no constituye por sí mismo una política óptima de asignación del presupuesto local.
5. FedNova: distinción explícita entre consistencia del objetivo, convergencia por rondas y eficiencia temporal física o simulada.
6. Estado exacto de las tres nuevas filas:

```text
exploratoria; revision_preliminar_aprobada; estudio_tecnico_individual_pendiente
```

Se etiquetan separadamente las afirmaciones de los autores y nuestras interpretaciones preliminares. Sin añadir columnas, motivación, contribuciones, relevancia, preguntas y evidencia se distribuyen en las existentes. La aprobación preliminar no termina los estudios de los días 17–19 ni selecciona los métodos como baselines definitivos.

## 7. Decisiones y continuidad del alcance

Se registra en [decisions.md](../../decisions.md) el estado operativo delimitado de OpenAlex y de la skill, la identificación por versiones originales, la aprobación de las filas y la separación entre normalización y asignación del presupuesto. No se repiten como decisiones nuevas los controles, presupuestos y criterios temporales del día 15.

[scope.md](../../scope.md) se conserva: no hay cambio de alcance, hipótesis aprobada, framework seleccionado ni contribución definitiva. La revisión de la matriz tampoco constituye aprobación metodológica del tutor. Su seguimiento previsto continúa el **07/12/2026**, sin envío ni respuesta acreditados en el contexto disponible.

## 8. Registro de aprendizaje y evaluación personal

| Aspecto | Estado real |
|---|---|
| Lectura exploratoria | Abordada mediante explicaciones y soluciones razonadas |
| Cuestionario abierto | No respondido individualmente por el estudiante |
| Respuestas individuales | 0 registradas |
| Calificación | No realizada; no se sustituye por cero |
| Dominio personal | No evaluado individualmente |
| Estudio técnico completo | Pendiente para los días 17, 18 y 19 |

La aprobación de una ficha acredita revisión documental, no evaluación del estudiante. Se conservan las evaluaciones históricas sin calcular una nota nueva ni afirmar que todas las lecturas personales están completadas.

## 9. Objetivos completados y pendientes

- [x] Registrar configuración y operaciones de OpenAlex probadas, con procedencia y límites.
- [x] Registrar el uso de `literature-audit` para identificación y matriz.
- [x] Consolidar versiones y claves verificadas, preservando el ISBN de Yang.
- [x] Incorporar tres fichas exploratorias tras revisión, manteniendo las anteriores.
- [x] Documentar el día 16 y actualizar el contexto mínimo de continuidad.
- [ ] Completar el estudio técnico individual de FedAvg, FedProx y FedNova.
- [ ] Resolver la participación parcial de FedAvg y verificar implementaciones de referencia.
- [ ] Completar semillas, repeticiones, presupuestos, apéndices y condiciones teóricas pendientes.
- [ ] Evaluar el aprendizaje personal si se decide realizar el cuestionario.
- [ ] Validar alcance y diseño con el tutor; decidir protocolo, baselines y contribución.

## 10. Preparación del día 17 — FedAvg

**Fecha planificada:** 15/12/2026; no se da por realizado su estudio técnico en este cierre.

1. Leer técnicamente la publicación original de FedAvg de AISTATS 2017.
2. Reproducir su formulación matemática, definiendo objetivo global, objetivos locales y unidades de trabajo.
3. Analizar los pesos de agregación y distinguir pesos globales, de participantes y coeficientes efectivos.
4. Resolver la convención con participación parcial: contrastar el conjunto seleccionado con el índice del sumatorio del algoritmo 1 y comprobar la normalización operativa.
5. Examinar los supuestos cuando varía el número de pasos locales, separando épocas, tamaños de datos y minibatches.
6. Proponer la actualización de la ficha de FedAvg y aplicarla tras revisión.

Los días 18 y 19 conservan el estudio individual de FedProx y FedNova. La comprobación de arxiv-mcp-server y dos artículos adicionales sigue prevista para el día 20, condicionada al estado real y a las autorizaciones pertinentes; no se instala ni se selecciona nada por anticipado.

## 11. Preguntas abiertas y limitaciones

Las preguntas generales del día 15 siguen abiertas. En [questions.md](../../questions.md) solo se añaden precisiones nuevas: convención parcial de FedAvg, separación de mecanismos y muestreos en FedProx y decisión de asignación local que no proporciona por sí sola la normalización de FedNova.

Persisten la revisión completa de originales y suplementos, implementaciones de referencia, factibilidad CPU, calibración temporal y diseño reproducible. No se verifica cuota restante de OpenAlex ni se generalizan pruebas a las 19 herramientas. Sin algoritmos implementados, experimentos, resultados propios, novedad demostrada ni selección definitiva de FedProx o FedNova.

## 12. Validaciones y cierre documental

La aplicación de la matriz se validó con Python estándar: 15 columnas, seis registros, identificadores únicos, correspondencia de las tres claves con BibTeX, UTF-8 válido y lectura CSV estricta sin campos desplazados. Se comprobó la conservación byte a byte de cabecera y tres registros anteriores. Esas comprobaciones se recuperan del paso de aplicación aprobado.

En este cierre se comprueban de nuevo CSV, claves y estados; enlaces locales, UTF-8 y estructura documental; coherencia de fechas, procedencias, aprobaciones y pendientes entre nota, memoria, decisiones y matriz; y hashes de BibTeX, matriz y scope para asegurar que la redacción no los modifica. Se ejecutan `git status --short`, `git diff --stat` y `git diff --check`, además de revisar el diff documental. El apunte nuevo se comprueba también fuera del índice, porque `git diff --check` no incluye archivos sin seguimiento.

Los avisos de acceso al archivo global de exclusiones y conversión LF/CRLF de archivos existentes se distinguen de errores de contenido; no se modifica configuración para silenciarlos. No se compila LaTeX, no se ejecutan tests de algoritmos ni se repiten auditorías o llamadas bibliográficas. El resultado concreto se comunica en el informe de cierre.

Se cierra documentalmente el **día 16**, sin cerrar la semana 4 ni la fase bibliográfica. La cobertura documental pasa a 16/121 jornadas, aproximadamente 13,22 %, con 105 jornadas del calendario base restantes; no mide porcentaje científico del TFG ni acredita 48 horas efectivas. **Commit y push pendientes de autorización expresa posterior**; las autorizaciones históricas de otros días no se aplican a esta jornada.

## 13. Referencias y localizadores recuperados

Proceden de la revisión exploratoria ya realizada y aprobada, sin nueva auditoría en este cierre. Las páginas PDF se cuentan desde la primera página del archivo, no desde la paginación del volumen de actas.

| Artículo y clave | Fuente primaria | Localizadores recuperados |
|---|---|---|
| McMahan et al. (2017), `pmlr-v54-mcmahan17a` | [Communication-Efficient Learning of Deep Networks from Decentralized Data](https://proceedings.mlr.press/v54/mcmahan17a/mcmahan17a.pdf), AISTATS, PMLR 54, 1273–1282 | §2, PDF 3–4; algoritmo 1, PDF 5; §3, PDF 5–8; tablas 1–3; figura 3, PDF 7 |
| Li et al. (2020), `liFederatedOptimizationHeterogeneous2020` | [Federated Optimization in Heterogeneous Networks](https://proceedings.mlsys.org/paper_files/paper/2020/file/1f5fe83998a09396ebe6477d9475ba0c-Paper.pdf), MLSys 2, 429–450 | §3.2, ecuación (2) y algoritmo 2, PDF 4; teorema 4, PDF 6; corolario 9, PDF 7; §§5.1–5.2, PDF 7–8; figura 1, PDF 9; §5.3.2, PDF 10; apéndice C.1–C.2 |
| Wang et al. (2020), `NEURIPS2020_564127c0` | [Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization](https://proceedings.neurips.cc/paper_files/paper/2020/file/564127c03caab942e503ee6f810f54fd-Paper.pdf), NeurIPS 33, 7611–7623 | §3, lema 1 y figura 2, PDF 3–4; §4.2, supuestos 1–3, PDF 6; §5, ecuaciones (11)–(12) y teorema 3, PDF 8; §6, figura 5 y tabla 1, PDF 8–9 |

Los identificadores arXiv se conservan en BibTeX y matriz, sin equiparar el preprint a la versión publicada. Los detalles de cada ficha residen en la matriz; esta nota conserva el contexto de la jornada, sus decisiones y los límites de lo realizado.
