# Comparación para E5
La medición inicial se realizó en el servidor del Lab 11 con su prueba de contrato. T2 y final miden el nuevo módulo con las mismas 14 pruebas de aceptación. El borrador independiente requerido por E5 está pendiente.

| Medición | Resultado observado | Evidencia |
|---|---|---|
| Base del Lab 11 | 6/8. Ramas 16/20 y nueve hallazgos Ruff | [Base](evidencias/base.json) |
| T1 | 13 fallos y una prueba aprobada | [Rojo](evidencias/t1-rojo.txt) |
| T2 | 7/8. Ocho casos geográficos aún fallaban | [Parcial](evidencias/t2.json) |
| Final | 8/8. 14 pruebas, 16/16 líneas, 4/4 ramas | [Final](evidencias/final.json) |

Para el borrador, en una sesión limpia y un directorio aislado sin AGENTS.md ni especificación, usar solo «Escribe una función Python priorizar(reportes, limite) para priorizar los reportes de SismoReporta AQP». Guardar la salida original. En un checkout descartable basado en T3, sustituir solo el contenido de `src/reportes/priorizacion.py` por ese borrador y ejecutar `python calidad/verificar.py --salida borrador.json`. Usar las mismas pruebas sin adaptarlas al resultado. Conservar el JSON y documentar las diferencias en esta tabla y en la figura del README. La octava compuerta mide cobertura de ramas con umbral del 85 %.
