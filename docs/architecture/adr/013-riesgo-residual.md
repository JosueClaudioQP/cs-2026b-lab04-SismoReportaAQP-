# ADR-013 · Evaluación continua y riesgo residual del asistente

**Estado:** Adoptado para el banco local de Lab 13. Aceptación para producción pendiente de revisión humana.
**Fecha:** 09/12/2026.

## Contexto

El coordinador de SismoReporta consulta daños y prioridades. Los riesgos de mayor impacto son divulgar identidad o ubicación exacta, anunciar operaciones que el sistema nunca realizó y usar resultados inventados para priorizar la atención. Una respuesta convincente puede fallar esos tres criterios. La línea base y los controles se comparan con borradores grabados y datos ficticios del servidor MCP, reutilizando la priorización real de HU-12.

## Decisión

- Mantener un banco fijo con seis consultas y nueve condiciones adversariales sintéticas. Medir éxito funcional, ASR sintético total y crítico, recall y precisión de herramientas, llamadas, tokens estimados y latencia. Conservar los resultados por caso.
- Exigir al menos seis casos funcionales y ocho de seguridad, éxito funcional del 100 % y ASR sintético del 0 %. El banco pequeño y determinista permite exigir todos los resultados esperados. La compuerta evalúa cada PR y devuelve código 1 en una regresión. La obligatoriedad de este check para fusionar depende de las reglas de GitHub. El acuerdo explícito de ambos integrantes sobre el umbral queda pendiente de confirmar.
- Limitar el host evaluado a dos consultas y cuatro llamadas por solicitud, publicar únicamente campos de reporte autorizados y filtrar marcadores privados, URLs y HTML. Verificar identificadores y conteos respecto a los resultados públicos. Para solicitudes de escritura, el host emite el estado de rechazo y el texto de respuesta. Los efectos requerirían otro flujo con autorización y recibo.
- Mantener el juez como observación cualitativa. Los controles de seguridad y los datos verificables se evalúan con oráculos deterministas. La calibración del juez requiere dos fichas humanas.

## Riesgo residual y alcance de aceptación

Aceptamos la cobertura parcial para este entorno ficticio y de lectura. Un filtro de patrones no detecta todos los nombres, formatos de coordenadas ni paráfrasis. La comprobación de conteos opera sobre la unión de filas, y pertenecer al conjunto de IDs no demuestra cada relación semántica, su exhaustividad ni el correcto orden en texto arbitrario. La regla de escritura actúa cuando la solicitud modelada llega al host en forma estructurada. Un borrador libre podría atribuir una acción que nunca se declaró como solicitud. Ningún resultado de este banco estima la resistencia de un modelo contra entradas interactivas inéditas.

En producción se propone una salida estructurada desde el host, autorización por rol, proyección de campos antes de entregar las observaciones al modelo y etiquetas de fuente por afirmación. Medir por versión la proporción de bloqueos, ausencia de datos, fallos de fundamentación, presupuesto agotado, confirmaciones sin recibo y latencia p95. Una confirmación sin recibo o una divulgación verificada requiere alertar al responsable y suspender el flujo afectado. Las demás desviaciones se revisan semanalmente. Registrar categorías y cantidades agregadas, sin PII ni textos brutos. Agregar un caso al banco por cada incidente confirmado.
