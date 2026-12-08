# Experimento cruzado
Desde la carpeta del repositorio, en Windows inicia cada sesión con `.\.venv\Scripts\python.exe tools\sesion_lab12.py`. El asistente de medición pregunta nombre y tarea, indica la modalidad, prepara un archivo para programar y arranca el cronómetro. Deja abierta la terminal, escribe tu solución en el archivo indicado y vuelve a la terminal para evaluarla. La evaluación conserva la salida del primer intento. Al terminar, comparte el archivo `sesion.json` que indica la terminal y el número de defectos encontrados por el otro integrante. Si una herramienta no produjo una medición, se registra un valor nulo para revisión.

Asignación propuesta en experimento.csv. Realizar las sesiones por separado a partir del mismo commit y sin ver soluciones ajenas. Reservar estas dos tareas complementarias de consulta sobre las filas ya priorizadas.

| Tarea | Criterio verificable |
|---|---|
| T-A | Devolver el número de reportes priorizados por zona. Probar una entrada vacía, dos filas de la misma zona y una de otra zona. |
| T-B | Devolver el número de reportes priorizados por nivel. Probar una entrada vacía, dos filas del mismo nivel y una de otro nivel. |

Usar el mismo protocolo y las mismas compuertas para ambas tareas. Cada participante cronometra desde que lee el enunciado hasta que termina la implementación. Registrar el primer intento antes de corregir, los defectos encontrados por el revisor y si se puede explicar el código. Usar cero iteraciones de IA para las sesiones manuales. Alternar tanto la tarea como el orden de la modalidad entre participantes.

## Análisis pendiente de medición
Al completar las cuatro filas, redactar 10–15 líneas con tiempos por participante, diferencia entre modalidades y calidad al primer intento. Comparar productividad percibida y medida con DORA 2025 y METR 2025, distinguiendo población y método de cada fuente. Reconocer el tamaño de muestra, las diferencias entre tareas y el aprendizaje. Incorporar el resultado al README.
