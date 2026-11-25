# Registro de decisiones

| Fecha | Decisión / estado | Evidencia o motivo | Validación del tutor |
|---|---|---|---|
| 23/11/2026 | Priorizar fundamentos y revisión antes de implementar un método | El TFG debe ser investigación científica | Pendiente |
| 23/11/2026 | Usar Codex + AGENTS.md; planificar Zotero y Better BibTeX | Trazabilidad, citas y contexto persistente | No requiere validación metodológica |
| 23/11/2026 | Comparar Flower y fluke; FLGo como opción alternativa | Pasos locales configurables y CPU limitada | Pendiente de benchmark técnico |
| 23/11/2026 | No asumir novedad de reponderaciones simples frente a FedNova | Hay antecedentes de normalización de actualizaciones | Pendiente de estado del arte |
| 23/11/2026 | No instalar MLflow hasta que los pilotos justifiquen un tracker | Evitar MLOps innecesario | No requiere validación metodológica |

Añadir aquí las decisiones confirmadas y su fecha; no convertir hipótesis en decisiones definitivas.

## 23/11/2026 — incorporación planificada de cuatro herramientas adicionales (sin ejecución)
- Añadir principios de Ponytail como skill local `minimal-code` (15/01/27), con instalación oficial solo tras revisión.
- Crear `deep-code-review` inspirado en Thermos para auditar baselines (05/02/27) y método candidato (12/02/27). No equiparar el plugin Cursor a Codex.
- Añadir revisión académica selectiva basada en Anti-Slop a `thesis-review` (09/04/27), sin automatización de autoría ni cambios de citas.
- Graphify CLI solo bajo evidencia de problemas de recuperación de contexto y piloto limitado (19/02/27).
- OmniRoute descartado hasta que exista una necesidad real de enrutamiento de proveedores de modelos.
- Estos cambios no afectan decisiones científicas, calendario de tutor, total de 363h o ausencia de resultados experimentales.

## 27/11/2026 — decisiones de documentación y criterios científicos

**Nota de interpretación:** las entradas anteriores recogen tanto decisiones de organización como propuestas y tareas previstas; que una entrada figure en el registro **no significa que el tutor haya aprobado el diseño científico**.

| Categoría | Acuerdo de trabajo o criterio | Fundamento / evidencia | Estado |
|---|---|---|---|
| Documentación | Conservar las respuestas originales de aprendizaje y sus versiones corregidas; crear un índice bibliográfico separado. | Apuntes de los días 2–4 y `research/notes/2026-11-27-consolidacion-semana1.md`. | Acuerdo documental de esta jornada; no modifica resultados |
| Bibliografía | Citar páginas impresas y distinguir fundamento teórico de hipótesis o inferencia metodológica. | Yang (2019), algoritmo 4.1 y ecuación (4.6), pp. 59–60; Luzón (2024), §§III y V. | Criterio de integridad científica |
| Alcance | Mantener HFL síncrono cliente-servidor como punto de partida, sin fijarlo todavía como diseño definitivo. | Delimitación conceptual del día 3. | Provisional; pendiente de tutor |
| Agregación | Usar FedAvg ponderado por muestras como concepto estudiado, sin asumir que la ponderación depende de pasos locales. | Ejercicio manual del día 4; Yang (2019), ecuación (4.6). | Fundamento teórico estudiado; no es selección experimental |
| Metodología | Tratar por separado capacidad de hardware, pasos locales, cantidad/distribución de datos y comunicación. | Escenarios de heterogeneidad del día 3. | Criterio para formular experimentos; diseño pendiente |
| Métricas | No confundir duración de una simulación en una máquina con tiempo virtual estimado para dispositivos reales. | Corrección de la pregunta 4 del día 5. | Criterio de interpretación; modelo temporal pendiente |
| Estado del proyecto | No atribuir implementación, pruebas, hallazgos ni aportación original al trabajo realizado hasta ahora. | Solo existen apuntes y ejercicios didácticos. | Verificado en la documentación revisada; reevaluar al comenzar experimentos |

### No decidido ni aprobado

- Algoritmos definitivos de comparación: FedAvg, FedProx y FedNova **siguen siendo candidatos**.
- Reglas exactas para asignar pasos o épocas a cada cliente.
- Particiones IID/non-IID, modelos, datasets, hiperparámetros y tamaño del experimento.
- Framework experimental final (Flower, fluke u otra alternativa).
- Fórmula y justificación de tiempo virtual; métricas y protocolo de validación.
- Naturaleza de la contribución científica: estudio empírico o modificación algorítmica.

**Próxima revisión prevista:** tras el correo del lunes 30/11/2026 y la respuesta de José María. Registrar la respuesta con fecha antes de convertir una propuesta en decisión.
