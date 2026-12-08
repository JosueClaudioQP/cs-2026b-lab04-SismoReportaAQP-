# Bitácora de asistencia
| Intercambio real | Resultado |
|---|---|
| El usuario pidió comparar el repositorio con la guía. | Codex identificó la regla de prioridad del Lab 11 y los dos casos borde de HU-12. |
| El usuario pidió separar el trabajo de Codex y del equipo. | Se identificaron revisión humana, experimento cruzado y entrega en aula. |
| El usuario autorizó avanzar con los cambios. | Codex creó la rama y preparó los commits de especificación y TDD. |
| Codex pidió autorización para descargar herramientas y el usuario respondió «Sí, instalar en .venv». | Se instalaron Ruff, Bandit, Radon y coverage en el entorno local. |
| Codex ejecutó pytest en el entorno inicialmente elegido. | Error de ejecución del asistente: no previó que el temporal de pytest de Windows era inaccesible. La salida mostró 160 aprobadas y 12 errores de preparación por permisos. Al usar un temporal del workspace pasó la suite completa. |
| Codex revisó la evidencia con git diff --check. | Detectó espacios finales al exportar la salida roja. Se limpió el formato conservando las aserciones y el resultado. |
| El usuario pidió que Codex se encargara del procedimiento y autorizó la sesión independiente de E5. | El asistente sin contexto propuso acceder a un campo `intensidad`. Las 14 pruebas fallaron al ejecutar la propuesta con objetos del proyecto. Se conservó la respuesta original y se descartó la implementación. |

Las ejecuciones de pytest y git diff son interacciones del agente con herramientas. La autorización de E5 y la respuesta del asistente quedaron registradas por separado. Agregar las decisiones reales de los integrantes durante la revisión.
