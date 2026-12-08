# Sesión con Codex
El usuario pidió primero revisar el PDF y el repo, después separar responsabilidades y finalmente «haz todos los cambios que puedas y luego dime que hacer». Autorizó la instalación en la .venv. El trabajo T1–T4 se realizó dentro de esa última solicitud. Las siguientes son decisiones de implementación del asistente para revisión del equipo.

| Etapa | Propuesta y resultado | Decisión y motivo |
|---|---|---|
| E1 | Adaptar el ejemplo a la función existente. La base pasa 6 de 8 compuertas. | Mantener los fallos iniciales de Ruff y ramas en la evidencia del servidor. |
| E2 | Detectar identidad por ID, excluir colisiones, filtrar un rectángulo ficticio. | Adoptado provisionalmente por el asistente para hacer comprobables los escenarios. Pendiente de ratificación humana. |
| T1 | Ejercitar la función usada por MCP con entradas sintéticas. | Conservar las 14 pruebas sin editarlas. El commit rojo contiene 13 fallos y un escenario que ya pasaba. |
| T2 | Agrupar antes de ordenar. | Seis pruebas pasan. Las ocho restantes aíslan la geografía pendiente. |
| T3 | Asignar coordenadas explícitas a las muestras históricas y comprobar ambos ejes. | Las catorce pruebas pasan. Los ejemplos de contrato del servidor siguen pasando. |
| T4 | Verificar toda la suite y revisar el diff. | Se corrigió el formato del log exportado y se prepararon instrucciones de reproducción. |

El prompt reutilizable está en `.github/prompts/implementar-tarea.prompt.md`. El equipo debe anotar sus propias decisiones de aceptación o corrección tras revisar el PR.
