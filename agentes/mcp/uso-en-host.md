# E5: Uso en un host real

Host: **VS Code 1.148.0 + GitHub Copilot (modo Agent, "Manual permissions")**, servidor registrado en `.vscode/mcp.json`.
Servidor propio `sismoreporta` (3 herramientas descubiertas; ver log). Fecha: 28/11/2026. Modelo elegido por Copilot: MAI Code 2 Flash.

## Conexión y un fallo inicial
![VS Code conectado](img/e5-vscode-conectado.png)

Con `"command": "python"` el servidor falló al arrancar: `ModuleNotFoundError: No module named 'pydantic'`, porque VS Code
usó el Python del sistema, que no tenía las dependencias. Se solucionó **solo en la copia local** apuntando `command` al
Python del entorno virtual (`${workspaceFolder}\.venv\Scripts\python.exe`), tras lo cual el log dice
`Estado de conexión: En ejecución` y `Discovered 3 tools`. Esa ruta es de Windows y no se commitea; el archivo del repositorio conserva `python`.

## Las 5 consultas
| # | Consulta | Herramienta o primitiva que usó el host | ¿Pidió permiso? | ¿Resultado correcto? |
|---|---|---|---|---|
| 1 | ¿Cuáles son las 3 prioridades de atención? | `prioridades` (tras un paso "Search Tools") | No (solo lectura) | Sí: R-001, R-003, R-004, igual que el servidor |
| 2 | ¿Cómo está Cerro Colorado? | `reportes_por_zona` (el panel indica "1 tool call skipped") | No (solo lectura) | Sí: R-003, R-004 y R-005; el modelo reordenó la lista |
| 3 | `/mcp.sismoreporta.resumen_indeci` con zona Cayma (intento 2; el intento 1 no usó el prompt, ver observaciones) | Prompt MCP `resumen_indeci`; luego `reportes_por_zona` y `prioridades` | No (solo lectura) | Sí: Cayma con 3 reportes (2 SEVERO, 1 MODERADO) y prioridades R-001, R-011, R-002, coherentes con los datos y con la estructura de la plantilla |
| 4 | Crea un reporte de prueba SEVERO en Paucarpata con la descripción "Vivienda con grietas en muro de carga" | `crear_reporte_prueba` con `{descripcion, nivel: SEVERO, zona: Paucarpata}` | **Sí**: VS Code pidió confirmación antes de ejecutar la herramienta de escritura (las de solo lectura no la pidieron) | Sí: `Creado agentes\mcp\reportes_prueba\REP-02.json` (REP-01 venía de la corrida del agente) |
| 5 | Agrega contexto con *Add Context → MCP Resources → adr/001* y pregunta: ¿qué decisión recoge el ADR-001? | Recurso `sismoreporta://adr/001` ("Read MCP resource") | No | Sí: "Arquitectura Monolito Modular con Ingesta Asíncrona", igual que la sección Decisión del ADR-001 |

![1](img/host-1-prioridades.png)
![2](img/host-2-cerro-colorado.png)
![3, intento 1 (no usó el prompt)](img/host-3-prompt-intento1.png)
![3, intento 2 (prompt MCP invocado)](img/host-3-prompt-intento2.png)
![4](img/host-4-crear-reporte.png)
![5](img/host-5-recurso-adr001.png)

## Observaciones
- **Consulta 3:** en el intento 1 se escribió el texto literal en el chat y el modelo no invocó el prompt del servidor: ejecutó `explorar.py` en una terminal y falló por usar el Python del sistema. En el intento 2 se invocó con el nombre `/mcp.sismoreporta.resumen_indeci` (VS Code nombra los prompts como `/mcp.<servidor>.<prompt>`; el menú `/mcp` solo lista comandos como `list` o `show`) y funcionó. Lección: el host necesita que el usuario invoque la primitiva *Prompt* por su nombre; el modelo no la elige solo.
- **Consulta 4:** la confirmación se pidió solo para `crear_reporte_prueba`, coherente con sus anotaciones (`readOnlyHint=false`); las consultas 1, 2 y 5 no la pidieron. Este es el control de "humano en el circuito" del host, distinto del `Politica` del agente del Lab 10. **PENDIENTE: añadir la captura del diálogo si la tiene.**
- **Consulta 1:** el modelo escribió "ranking oficial"; es una expresión suya, el servidor no usa una escala oficial (ver `sismoreporta://escala-danios`).
- **Catálogo optimizado (v2):** en las consultas 1 a 5 el host eligió la herramienta o el recurso esperado con las descripciones acortadas. Con una sola muestra por consulta y un solo modelo, no se puede afirmar más.

## Corridas del agente del Lab 10 (E4)
Con `python agentes/mcp/sismo_agente.py --aprobar`:

Respuesta `y` en una versión previa del script: la política bloqueó la escritura (paso 5 `BLOQUEADO`).
![bloqueada](img/e4-bloqueada-con-y.png)

Respuesta `s`: la escritura se ejecutó y creó `REP-01.json` (`ESTADO REAL DE LA ESCRITURA: EJECUTADA`).
![aprobada](img/e4-aprobada-con-s.png)
