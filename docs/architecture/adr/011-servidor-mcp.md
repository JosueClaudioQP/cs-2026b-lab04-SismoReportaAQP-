# ADR-011: Exposición del sistema mediante MCP

- Estado: Propuesto; revisión de los integrantes pendiente.
- Fecha: 2026-11-27.
- Autores: Josue Claudio Quispe Paucar y Diego Alejandro Carbajal Gonzales.
- Laboratorio: Lab 11 (Protocolos y conectividad de contexto).

## Contexto
El agente del Lab 10 tenía sus herramientas escritas dentro de su código. Con N agentes y M fuentes eso exige N × M adaptadores. Queremos publicar las capacidades de SismoReporta una sola vez para que cualquier agente o IDE compatible las use.

## Qué se expone y qué no
Se expone, con datos ficticios: `reportes_por_zona` y `prioridades` (lectura), `crear_reporte_prueba` (única escritura, solo crea), recursos (escala de daños, estados, ADR, AGENTS.md) y prompts (`resumen_indeci`, `revisar_cambio`). **No** se exponen la ingesta real, la asignación de brigadas, el envío de SMS ni la base SQLite de `sismo_lab08`: son operaciones críticas con RBAC (ADR-008) que no deben quedar al alcance de un modelo.

## Decisión
Servidor con el SDK oficial de Python (`mcp>=2`), transporte **stdio** y protocolo **2026-07-28** (sin sesión: `server/discover`, `_meta` en cada petición). Controles: una sola escritura anotada, entradas acotadas, errores con `ToolError`, rutas de recursos validadas por regex, política con aprobación humana para escrituras, auditoría del catálogo propio y de terceros, sin secretos en código ni configuración. El HTTP (Streamable) se aplaza al reto opcional.

## Alternativas descartadas
- **API REST directa**: cada agente escribiría su propio adaptador y no habría descubrimiento dinámico de herramientas ni anotaciones.
- **Function calling dentro del agente**: acopla las herramientas a una aplicación y se duplica para cada host.
- **Exponer también la ingesta real**: viola el mínimo privilegio y el ADR-008.

## Evidencia
23 pruebas nuevas sin LLM ni red (contrato, auditor, adaptador, trayectoria); la suite completa del repositorio pasa. Catálogo medido: 507 → 360 tokens aprox. (−29 %). Traza JSON-RPC de 14 mensajes con 1 error corregido por el agente. Detalle en `agentes/mcp/protocolo.md` y `agentes/mcp/seguridad.md`.

## Consecuencias
Las anotaciones son pistas del servidor, no garantías; la aprobación humana y la auditoría siguen siendo necesarias. El servidor usa datos de demostración: conectarlo a datos reales exigirá autenticación y revisión de privacidad. La especificación MCP cambia con rapidez: se debe fijar la versión del SDK.
