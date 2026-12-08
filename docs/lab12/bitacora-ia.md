# Bitácora de asistencia
| Intercambio real | Resultado |
|---|---|
| El usuario pidió comparar el repositorio con la guía. | Codex identificó la regla de prioridad del Lab 11 y los dos casos borde de HU-12. |
| El usuario pidió separar el trabajo de Codex y del equipo. | Se identificaron revisión humana, experimento cruzado y entrega en aula. |
| El usuario autorizó avanzar con los cambios. | Codex creó la rama y preparó los commits de especificación y TDD. |
| Codex pidió autorización para descargar herramientas y el usuario respondió «Sí, instalar en .venv». | Se instalaron Ruff, Bandit, Radon y coverage en el entorno local. |
| Codex ejecutó pytest en el entorno inicialmente elegido. | Error de ejecución del asistente: no previó que el temporal de pytest de Windows era inaccesible. La salida mostró 160 aprobadas y 12 errores de preparación por permisos. Al usar un temporal del workspace pasó la suite completa. |
| Codex revisó la evidencia con git diff --check. | Detectó espacios finales al exportar la salida roja. Se limpió el formato conservando las aserciones y el resultado. |

Las dos últimas filas son interacciones del agente con herramientas. Si el docente cuenta únicamente turnos entre personas y el asistente, agreguen las consultas reales del equipo sobre el PR y sus decisiones.
