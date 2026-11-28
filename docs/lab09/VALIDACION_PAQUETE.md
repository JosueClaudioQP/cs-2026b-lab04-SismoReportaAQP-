# Validación histórica del paquete inicial

Este registro corresponde a la plantilla previa a las grabaciones. La entrega
integrada contiene las 16 grabaciones seleccionadas de v3. Los recuentos del
experimento completo están en [el estado del laboratorio](../../resultados/lab09/ESTADO.md).

Base contrastada: commit 4350a538c53a6e814e50b089181cccf47c9d0058.

## Código Python

Python 3.12, dependencias de requirements-lab09.txt y requirements-lab08.txt.
Se ejecutaron las pruebas sobre una copia de los módulos y pruebas del
repositorio más el paquete nuevo:

```text
149 passed in 0.62s
```

Incluye 130 pruebas previas y 19 casos de prueba nuevos.

## Motor de promptfoo

Se comprobó la API del motor promptfoo 0.118.0 con 16 fixtures sintéticas,
8 por tarea, exclusivamente para verificar proveedor y aserciones Python.
Ambas tareas produjeron 8 éxitos, 0 fallos y 0 errores en esa comprobación.
Esto NO es una tasa de calidad de los prompts ni evidencia de respuestas LLM.
Las fixtures, resultados y gráfico sintéticos no se incluyen en el ZIP.

El CLI local no pudo completar su comprobación por la dependencia nativa
better-sqlite3 del entorno Node 24. Se configura Node 20 para el usuario y CI.
Una comprobación adicional fue bloqueada por revisión automática ante una
posible conexión externa de promptfoo. No se afirma que el workflow remoto,
la exportación CLI ni una evaluación LLM hayan sido completados.

## Estado de evidencia

La comprobación del paquete de entrega devuelve ready=false y 16 grabaciones
seleccionadas pendientes. Las carpetas de grabaciones contienen solo .gitkeep.
Los esquemas, datasets y código sí se entregan. El paquete no contiene
node_modules, entornos virtuales, secretos ni archivos del clon de validación.
