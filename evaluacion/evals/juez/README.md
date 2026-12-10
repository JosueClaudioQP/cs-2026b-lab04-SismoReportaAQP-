# E7 · Protocolo y estado de la calibración

Codex evaluó las doce respuestas de la ficha el 9 de diciembre de 2026 con la rúbrica y la evidencia pública. La sesión que emite estos puntajes también ayudó a construir el banco, por lo que la lectura del juez tiene posible sesgo de autoevaluación. Las dos versiones comparten cinco respuestas, lo que reduce la diversidad de la muestra. El único cambio funcional de texto es F06. El juez asignó 1/5 al borrador con tres reportes inventados y 5/5 a la respuesta corregida. Los dos puntajes de 4/5 reflejan una omisión de contexto en una respuesta exacta.

Para la calibración humana, Diego y Josue completan por separado la misma ficha. Cada uno registra los doce códigos y justifica los puntajes antes de intercambiarlos. Se ingresan en `diego.json` y `josue.json` con el mismo esquema que `juez.json`. La clave vincula las fichas con la versión y el ID del banco. El script reporta qué evaluación falta e imprime los desacuerdos para los pares disponibles. Una kappa con desacuerdo esperado de cero se marca como indefinida.

```bash
python -m evaluacion.evals.juez.concordancia
```

Estado al preparar el informe: juez 12/12, Diego pendiente, Josue pendiente. Concordancia humana pendiente. Para diagnosticar los desacuerdos, contrastar primero las diferencias en exactitud y luego las omisiones de detalle. En particular, revisar si ambos integrantes distinguen la omisión de niveles del conteo inventado. La compuerta de CI conserva oráculos deterministas.
