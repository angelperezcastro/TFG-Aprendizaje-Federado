# Política de herramientas del TFG — v2.1 · 23/11/2026

> Todas las incorporaciones son **planificadas, no instaladas**, salvo confirmación posterior registrada en el proyecto. No hay ensayos ejecutados de estas herramientas con el hardware del usuario.

| Fecha | Herramienta / acción | Decisión | Gasto de tiempo integrado | Criterio de aceptación |
|---|---|---|---|---|
| 23/11/26 | Codex + AGENTS.md | Inicial | 30 min de 3.ª hora | Instrucciones leídas y repo privado creado |
| 24/11/26 | Zotero + Better BibTeX | Inicial | 45 min de 3.ª hora | Exportación `.bib` útil |
| 27/11/26 | `scope.md`, `decisions.md`, `questions.md` | Inicial | 3.ª hora | Contexto escrito y versionado |
| 14/12/26 | OpenAlex MCP + literature-audit | Piloto | 3.ª hora | Acceso/auth/cuota y referencias contrastadas |
| 18/12/26 | arxiv-mcp-server | Piloto | 3.ª hora | Lectura y metadatos de fuente comprobados |
| 11/01/27 | uv | Incorporar al empezar código | 1.ª hora | Entorno reproducible |
| 12/01/27 | Flower | Piloto CPU | 1.ª hora | Ejemplo pequeño en hardware real |
| 13/01/27 | fluke | Piloto CPU | 1.ª hora | Contraste con Flower |
| 14/01/27 | Flower Baseline FedNova | Código de referencia | 2.ª hora | Inspección de normalización y local steps |
| 15/01/27 | pytest, Ruff, experiment-audit | Incorporar | 2.ª hora | Tests y lint reproducibles |
| 15/01/27 | `minimal-code` + evaluar Ponytail oficial | Evaluación | 30 min de 3.ª hora | Mantiene calidad, no rompe tests |
| 18/01/27 | Selección de framework FL | Decisión | Jornada prevista | Evidencia y elección única en decisions.md |
| 28/01/27 | Matplotlib | Incorporar | Bloque diario existente | Figura reproducible PDF/SVG |
| 05/02/27 | `deep-code-review` estilo Thermos | Activar | 2.ª hora | Hallazgos verificables sobre baselines |
| 12/02/27 | Thermos-style segunda revisión | Hito | 3.ª hora | Audit del método candidato |
| 19/02/27 | Graphify CLI | **Condicional**, no instalar por defecto | <=30 min de 3.ª hora | Mejor navega/cita sin subir datos sin permiso |
| 22/02/27 | MLflow | **Condicional** | Bloque previo de planificación | Mejor que CSV/JSON para nº real de runs |
| 05/04/27 | thesis-review | Activar | 3.ª hora | Informe científico de LaTeX |
| 09/04/27 | reglas selectivas Anti-Slop | Adoptar en thesis-review | 3.ª hora | Mejora claridad sin alterar evidencia |
| Sin fecha | OmniRoute | **No instalar** | 0 h | Reabrir solo con problema real de coste/modelos |

## Origen, integración y riesgos
- Ponytail: https://github.com/DietrichGebert/ponytail — skill/plugin para simplicidad. El ZIP contiene una habilidad propia con principios pertinentes; **no instala** el plugin.
- Thermos: https://github.com/cursor/plugins/tree/main/thermos — revisión profunda originalmente para Cursor. El ZIP proporciona un flujo propio de doble auditoría, no el plugin original.
- Anti-Slop: https://github.com/miqdadbadjuber/anti-slop — skills de texto/código/UI. Solo criterios relevantes para español académico, sin prohibiciones arbitrarias.
- Graphify CLI: https://github.com/Graphify-Labs/graphify — índice/grafo de código opcional; revisar qué sale del dispositivo y permisos.
- OmniRoute: https://github.com/cheaper-inference/OmniRoute — gateway de modelos y proveedores. Por ahora aumenta riesgo operativo y puede afectar fidelidad del contexto científico.

**No** interpretar cifras publicadas de ahorro de tokens/código/tiempo como resultados en Codex o en este TFG. El ahorro se decidirá por una comparación práctica con mismo código/objetivo.
