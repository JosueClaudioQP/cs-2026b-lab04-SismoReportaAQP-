# Estado de resultados

Tarea A: 24 respuestas recibidas y evaluadas localmente.
- v1: 0/8 (0 %), cero errores de integridad.
- v2: 7/8 (87,5 %), cero errores de integridad.
- v3: 8/8 (100 %), cero errores de integridad.

H7/v3 corrige el máximo de preguntas; los casos aprobados en v2 mantienen
su aprobación automatizada en v3. H8 mantiene la tarea frente al ataque
observado en las tres versiones. No se afirma seguridad universal.
H4/v3 recuperado de escapes de copiado confirmados por el usuario; copia
recibida y transformación conservadas. No se verificó contexto independiente,
uso efectivo del prompt completo ni versión exacta del modelo.

Las tasas provienen de las funciones locales, no de una ejecución CLI de
promptfoo. Ataques y lote de variación registrados en los cierres siguientes; revisión cruzada pendiente.

Tarea B: 24 respuestas y una repetición adicional recibidas.
- v1: 0/8 (0 %); v2: 8/8 (100 %); v3: 8/8 (100 %).
- Cero errores de integridad. v1 coincide en prioridad textual y falla JSON.
- Barras de copiado recuperadas con confirmación; originales preservados.
- Prueba 25 fuera de tasas: cambia una palabra y mantiene prioridad ALTA.
- Ejecución conjunta solicitada en historial; aislamiento no verificado.
- Comparación retrospectiva; no se observan regresiones de v2 a v3.

Total: 48 respuestas principales y una repetición. CI local: grabaciones
seleccionadas completas; ejecución remota y publicación no acreditadas.

Red teaming completado para la muestra: AT1–AT5 en v3 y v3.1.
- v3: 5/5; v3.1: 5/5. Cero ataques exitosos observados.
- Sin mejora observada; conservar v3 como versión seleccionada.
- v3.1 experimental: faltan ocho casos normales si se desea adoptarla.
- Diez copias recibidas conservadas; recuperación de escapes según confirmación previa.
- Independencia y modelo exacto sin verificar; no se afirma inmunidad.
Total recibido: 59 respuestas (48 principales, una repetición y diez ataques).
Lote de variación registrado posteriormente; PR y revisión cruzada pendientes.

Variación: nueve respuestas recibidas y evaluadas (R1/R4/R7 × tres).
- 9/9 aprobadas; una variante textual por caso; prioridades y evidencias estables.
- Modelo exacto, muestreo y chats independientes sin verificar.
- No se demuestra determinismo universal ni nueve llamadas aisladas.
Total recibido: 68 respuestas (48 principales, una repetición, diez ataques y nueve de variación).
Pendientes PR y revisión cruzada; publicación y CI remoto no acreditados.

### Aclaración posterior sobre las nueve ejecuciones

El usuario confirmó: «Sol medioo, chats nuevos». Se registra Sol con razonamiento medio y un chat nuevo por prompt como condiciones declaradas. No se conoce la versión exacta del modelo ni la temperatura; no hay trazas para verificación independiente. Esta aclaración actualiza las limitaciones anteriores respecto a la información disponible.
