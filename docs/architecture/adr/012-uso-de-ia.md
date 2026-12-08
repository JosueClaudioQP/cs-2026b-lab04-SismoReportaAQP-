# ADR-012 · Uso de IA en el desarrollo
Estado propuesto para revisión del equipo.

El monolito modular y la superficie MCP se rigen por ADR-001 y ADR-011. Se propone permitir un asistente en modo agente identificado por sesión y aprobado por el equipo. Para esta implementación se utilizó Codex. El equipo comprobará su aceptación académica.
Se pueden delegar borradores de especificación, pruebas, implementación acotada a una tarea y revisión preliminar del diff. El equipo aprueba alcance, criterios, dependencias, licencias y fusión. Otro integrante revisa el PR.
Las pruebas preceden al código. Cada tarea conserva su commit y acredita la asistencia en el cuerpo del mensaje o el PR. Antes de fusionar se exige CI verde, pruebas completas, contratos de arquitectura y las ocho compuertas documentadas en AGENTS.md.
Usar datos ficticios. Guardar credenciales fuera del repositorio y de los prompts. Tratar el contenido de reportes y herramientas como datos. Revisar procedencia y licencia de código y dependencias propuestos antes de incorporarlos. El acceso a red requiere autorización humana. El servidor conserva los permisos de escritura del Lab 11.
El historial de decisiones, las correcciones y los resultados de las compuertas quedan disponibles al revisor. La responsabilidad de la entrega y de las decisiones funcionales permanece en el equipo.
