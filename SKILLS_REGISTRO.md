# Registro y gobierno de skills de Codex — versión 2.1

La fecha indicada es **planificada**, no una instalación o validación ya ejecutada. Todas las skills locales incluidas son propuestas que deben probarse con material real.

| Skill o integración | Fecha prevista | Estado 23/11/26 | Disparador | Evidencia para aceptarla |
|---|---|---|---|---|
| `literature-audit` | 14/12/26 | Archivo preparado | Paper científico nuevo | DOI verificado y ficha cotejada con el original |
| `experiment-audit` | 15/01/27 | Archivo preparado | Implementación o ejecución FL | Tests, semillas, manifiesto y comparación justa |
| `minimal-code` (principios Ponytail) | 15/01/27 | Skill propia preparada | Nueva función/refactor | Diff simple, misma corrección y tests mantenidos |
| `deep-code-review` (enfoque Thermos) | 05/02/27; repetir 12/02/27 | Skill propia preparada | Baseline o método candidato terminado | Hallazgos evidenciados con archivo/línea y pruebas |
| `thesis-review` | 05/04/27 | Archivo preparado | Capítulo LaTeX o PDF | Citas y resultados contrastados con datos y fuentes |
| Reglas selectivas Anti-Slop dentro de `thesis-review` | 09/04/27 | Preparadas, no activadas | Revisión de estilo | Claridad sin cambiar significados/citas |
| Graphify CLI (no es skill) | 19/02/27, solo si problema real | NO instalado | Pérdida medida de contexto de código | Comparación con búsqueda local simple |

## Diferencias importantes
- `minimal-code` está redactada para este TFG basándose en principios generales publicados por Ponytail; **no es el plugin Ponytail oficial**.
- `deep-code-review` adapta el proceso de doble auditoría descrito por Thermos, originalmente orientado a Cursor; **no incorpora sus agentes ni asegura integración nativa en Codex**.
- Anti-Slop es una fuente de criterios; se seleccionan reglas en `thesis-review`. **No se instala ni ejecuta Anti-Slop automáticamente**.
- Graphify y OmniRoute no se incluyen en las dependencias ni se configuran en las credenciales.

## Proceso de incorporación
1. Declarar problema repetitivo y beneficio verificable. 2. Revisar repositorio/licencia/permisos/README. 3. Probar con un caso real y una alternativa mínima. 4. Registrar fecha, versión y limitaciones. 5. Mantener o eliminar según evidencia. 6. Actualizar `AGENTS.md`, este registro y `research/decisions.md`.
