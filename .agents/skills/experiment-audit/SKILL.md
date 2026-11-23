---
name: experiment-audit
description: Revisa la corrección, equidad, reproducibilidad, coste y trazabilidad de experimentos de aprendizaje federado heterogéneo.
---

# Auditoría experimental

Activa antes de lanzar un lote costoso, tras cambios de agregación o al interpretar resultados.

1. Verifica hipótesis, variable principal, controles y baselines decididos con el tutor.
2. Identifica y distingue `local_steps`, `local_epochs`, rondas, minibatches y ejemplos.
3. Inspecciona pesos de agregación, casos límite y correspondencia con ecuaciones publicadas.
4. Comprueba dataset, partición, tamaños por cliente, semillas y participación fija/variable.
5. Evalúa la comparabilidad según rondas, total de pasos y tiempo virtual; no basta solo accuracy final.
6. Separa explícitamente runtime físico de tiempo de federación modelado.
7. Ejecuta smoke tests/pytest antes de cualquier experimento extenso, si hay entorno disponible.
8. Registra commit, lockfile, hardware, configuración completa, salida bruta e incidencias.
9. Describe fallos, variabilidad y resultados negativos sin descartes arbitrarios.
10. Concluye con un estado: APTO / APTO CON LIMITACIONES / NO APTO y razones verificables.

Formato: checklist de riesgos, pruebas ejecutadas, resultados y acciones correctivas. Nunca inventes ejecuciones.
