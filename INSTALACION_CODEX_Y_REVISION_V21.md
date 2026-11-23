# Instalación y validación de nuevas herramientas — instrucciones orientativas

Estas instrucciones son **propuestas, no comandos ejecutados**. El usuario debe revisar el origen, la versión de Codex y los permisos antes de cualquier instalación.

## Ponytail (desde 15/01/2027)
- Ruta sin dependencia externa: utilizar `.agents/skills/minimal-code/SKILL.md`, que contiene el procedimiento propio, probado primero en un cambio pequeño.
- Si se decide instalar el plugin oficial, la documentación del autor propone:

```powershell
codex plugin marketplace add DietrichGebert/ponytail
codex plugin add ponytail@ponytail
```

Confirmar que tu versión de Codex ofrece esos comandos y revisar hooks, permisos y cambios que introduzca. No afirmar mejora hasta medirla en el proyecto.

## Thermos (05/02 y 12/02/2027)
- Recurso original https://github.com/cursor/plugins/tree/main/thermos es un plugin del ecosistema Cursor. Su comando `/add-plugin thermos` **no es** un comando de Codex.
- Utilizar primero `.agents/skills/deep-code-review/SKILL.md` creada para el TFG. Revisión A: corrección científica; B: mantenibilidad. Auditar en hitos concretos, no en todos los commits.
- Existe el puerto no oficial https://github.com/ndraiman/codex-thermos. No se incluye ni instala sin auditoría de licencia, permisos y mantenimiento.

## Anti-Slop selectivo (desde 09/04/2027)
- No instalar paquete genérico. La skill `thesis-review` contiene criterios elegidos de claridad y fidelidad académica.
- Evitar promesas sobre 'detectar IA' o evadir detectores; preservar autoría y citas.

## Graphify (solo si hay un problema visible el 19/02/2027)
- Comparar primero búsquedas locales (`rg`, consultas por símbolos y AGENTS.md) contra un piloto limitado de Graphify CLI.
- Confirmar las instrucciones vigentes de https://github.com/Graphify-Labs/graphify y evitar Graphify Cloud/hosted MCP sin autorización para enviar el repositorio.
- Limitar la prueba a 30 minutos; registrar contexto recuperado, fallos, consumo y decisión. Si no hay problema real, no instalar.

## OmniRoute
- No instalar. No introducir credenciales de modelos de terceros, routers, fallback ni compresión automática de fuentes académicas.
- Si cambian necesidades de API, realizar nueva evaluación de costes, términos, privacidad y fidelidad de respuestas antes de reconsiderarlo.

## Flujo de validación de una herramienta
1. Verificar fuente oficial, release/licencia y mecanismos de acceso. 2. Fijar objetivo medible. 3. Aplicar al mismo caso simple con y sin herramienta. 4. Medir tiempo, cambios, tests, errores y contexto/tokens si disponible. 5. Documentar decisión. 6. Retirar si no mejora el flujo.
