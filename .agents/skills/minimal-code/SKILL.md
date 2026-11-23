---
name: minimal-code
description: Ayuda a Codex a evitar sobreingeniería en el TFG de FL, preservando pruebas, trazabilidad, seguridad y rigor. Activar antes de nuevas funciones, dependencias o refactors.
---

# Implementación mínima científicamente suficiente

Enfoque propio adaptado al contexto del TFG; inspirado en el principio de simplicidad de Ponytail (DietrichGebert/ponytail). No incluye ni ejecuta el plugin de terceros.

1. Verifica si la tarea es necesaria para una pregunta científica, un test o la reproducibilidad.
2. Localiza funciones equivalentes en el proyecto y el framework FL seleccionado.
3. Prefiere funciones simples y biblioteca estándar antes de nuevos paquetes o clases.
4. Si una biblioteca instalada ofrece una solución correcta, reutilízala antes de reinventarla.
5. Especifica el cambio matemático y sus invariantes antes de editar agregación.
6. Implementa la solución más pequeña que cumpla íntegramente la especificación y documenta los supuestos.
7. No reduzcas líneas a costa de tests, logs, semillas, configuraciones, errores o integridad estadística.
8. Ejecuta pruebas existentes y Ruff; si no se puede ejecutar, documenta el motivo.
9. Indica dependencias nuevas y por qué son inevitables; no las instales sin permiso.
10. Cierra con diff, evidencia de validación, riesgos y límite de alcance.

Formato: objetivo | solución reutilizada o nueva | archivos cambiados | tests ejecutados | riesgos | dependencias evitadas.

**No usar** para simplificar por estética código de referencia que deba reproducir fielmente un paper.
