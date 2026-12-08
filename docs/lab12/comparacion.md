# Comparación para E5
La medición inicial se realizó en el servidor del Lab 11 con su prueba de contrato. T2, el borrador independiente y la versión final se midieron con las mismas 14 pruebas de aceptación.

| Medición | Resultado observado | Evidencia |
|---|---|---|
| Base del Lab 11 | 6/8. Ramas 16/20 y nueve hallazgos Ruff | [Base](evidencias/base.json) |
| T1 | 13 fallos y una prueba aprobada | [Rojo](evidencias/t1-rojo.txt) |
| T2 | 7/8. Ocho casos geográficos aún fallaban | [Parcial](evidencias/t2.json) |
| Borrador independiente | 5/8. Fallaron 14 pruebas; cubrió 5/8 líneas y 3/6 ramas | [Medición E5](evidencias/e5-borrador.json) |
| Final | 8/8. 14 pruebas, 16/16 líneas, 4/4 ramas | [Final](evidencias/final.json) |

Con autorización del usuario se abrió una sesión independiente de Codex sin historial de conversación y se le indicó responder sin consultar archivos ni herramientas. Recibió la frase «Escribe una función Python priorizar(reportes, limite) para priorizar los reportes de SismoReporta AQP». Se conservó la [primera respuesta completa](evidencias/e5-respuesta.md).

En la rama local descartable `lab12-e5-borrador`, basada en T3 (`fe2849f`), se sustituyó el contenido de `src/reportes/priorizacion.py` por el bloque Python original. Se ejecutó `python calidad/verificar.py` con las pruebas intactas. La función intentó acceder por clave a un supuesto diccionario con intensidad numérica. La consulta entrega objetos con nivel de daño y hora de recepción. Ruff, Bandit, Radon, dependencias y secretos pasaron aunque fallaron todos los escenarios. La octava compuerta mide las ramas con umbral del 85 %.
