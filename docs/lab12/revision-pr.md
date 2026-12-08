# Revisión de HU-12
## Revisión local por Codex
- Se examinó el orden de las operaciones. Un ID contradictorio queda excluido incluso cuando una copia está atendida o fuera de cobertura. Las pruebas invierten el orden de entrada.
- Se revisó el límite tras deduplicar y ordenar. El desempate usa el ID cuando gravedad y hora coinciden.
- El contrato MCP mantiene los campos y el catálogo. La prueba previa consulta la herramienta mediante el cliente y conserva los tres IDs esperados.
- Se revisó la ubicación de las muestras antiguas. Cada una recibe el centroide ficticio de su zona. Para una entrada nueva las coordenadas faltantes excluyen el reporte.
- El verificador mide la nueva regla de dominio. La suite completa cubre la integración. El 100 % de cobertura local corresponde a ese módulo.
- Hallazgo de formato en la salida roja: espacios finales detectados por `git diff --check` y eliminados en T4.

## Revisión del otro integrante
Pendiente. Registrar autor, enlace al comentario del PR, hallazgo con línea o escenario, decisión y commit de corrección. Comparar los hallazgos humanos con los anteriores, incluidos coincidencias y falsos positivos. Usar `calidad/revision_pr.md`.
