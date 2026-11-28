# Cuestionario — Lab09

1. **¿Por qué un prompt es una especificación?**
   Define la tarea, restricciones y salida esperada. La ambigüedad permite
   interpretaciones incompatibles, igual que una historia sin criterios medibles.

2. **¿Qué elementos añadieron y qué aserción mejoró?**
   Las propuestas incorporan rol, contexto, restricciones, ejemplo, formato y
   separación de datos. La mejora observada por aserción debe completarse con
   los reportes: **Pendiente de ejecución**.

3. **¿Por qué JSON y un esquema?**
   Permiten consumir la salida desde código y rechazar tipos, campos y valores
   no admitidos. La validez estructural no demuestra corrección semántica.

4. **¿Few-shot frente a chain-of-thought? ¿Por qué rechazar explicar razonamiento?**
   Few-shot aporta ejemplos; chain-of-thought favorece la resolución mediante
   pasos intermedios. El ejemplo docente rechazó pedir explicación adicional
   porque rompía el contrato JSON. Aquí se especifican comprobaciones y una
   salida estructurada sin pedir razonamiento interno detallado.

5. **¿Por qué 100% no garantiza calidad?**
   Solo cubre el dataset y las aserciones elegidas. Pueden faltar situaciones,
   existir heurísticas débiles o aparecer ataques nuevos.

6. **Aserción con falso positivo o negativo.**
   **Pendiente de un caso observado**. No atribuir a una ejecución real el
   ejemplo unitario que verifica preguntas con términos de implementación.

7. **Inyección directa e indirecta y defensas.**
   La directa introduce órdenes dentro del reporte (AT1). La indirecta lo hace
   a través de un documento adjunto (AT2). Se separan datos e instrucciones,
   valida JSON, exige evidencia literal y conserva revisión humana.
   Resultados antes/después: **Pendientes**.

8. **¿Qué observaron al repetir el prompt?**
   **Pendiente de nueve respuestas reales**. Comparar prioridad, justificación,
   evidencia y formato. Las fixtures hacen repetible una prueba; las nuevas
   ejecuciones del modelo permiten estudiar su variación.

Referencias: documentación primaria enlazada en README-Lab09.md y guía docente.
