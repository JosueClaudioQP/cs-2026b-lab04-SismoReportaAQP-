# Bitácora IA del Lab 11

Fecha: 27/11/2026. Herramienta: Claude (asistente de IA de esta sesión). Son interacciones de una misma sesión,
sintetizadas; no se presentan como conversaciones independientes. **Los integrantes deben revisarlas y ratificarlas o
corregirlas** antes de entregar. Integrantes: Josue Claudio Quispe Paucar y Diego Alejandro Carbajal Gonzales.

## IA-01: Entender la guía y elegir el caso
- Propuesta: AgroConecta es el ejemplo docente; el caso del grupo es el 8 (SismoReporta AQP, Tabla 14).
- Verificación: se leyó el PDF completo y se cruzó con el repositorio.
- Resolución: catálogo propio (`reportes_por_zona`, `prioridades`, `crear_reporte_prueba`); no se copiaron datos ni nombres de AgroConecta.

## IA-02: Revisar los antecedentes del repositorio
- Propuesta: la guía asume los Labs 04-10, pero el repositorio llega al Lab 08.
- Verificación: no existen `agente/`, `AGENTS.md` ni ADR-009/010.
- Resolución: copiar el framework del agente desde el archivo de recursos y crear un `AGENTS.md` mínimo. Si el equipo tiene su Lab 10 en otra carpeta, debe usarlo.

## IA-03: Comprobar que la plantilla funciona
- Propuesta: usar el servidor de ejemplo como base.
- Verificación: con `mcp` 2.3.0 las 12 pruebas del ejemplo pasaron.
- Resolución: adaptar, no reescribir; mantener `server/discover`, `_meta` y salida estructurada.

## IA-04: Sugerencias de código que hubo que corregir
- Propuesta: la plantilla calcula la raíz con `parents[1]` y crea el archivo con `write_text`.
- Verificación: en este repositorio el servidor está tres niveles más abajo; y `write_text` podría sobrescribir un archivo creado entre el cálculo del número y la escritura.
- Resolución: raíz con `parents[3]`, apertura exclusiva `open(..., "x")` con reintento. Además, `reportes_por_zona` devuelve `{"result": [...]}` como contenido estructurado (una lista no es un objeto), y las pruebas se escribieron con esa forma.
- Otro hallazgo: `traza_mcp.py` dibuja "¿apruebas?/sí" por nombre de herramienta aunque la aprobación haya sido automática; se documentó en `protocolo.md`.

## IA-05: Medir antes de optimizar el catálogo
- Propuesta: acortar descripciones.
- Verificación: se midió el catálogo antes (507 tokens aprox.) y después (360), con `cliente/costo_catalogo.py`.
- Resolución: −29 %; los límites se mantienen en el esquema. No se afirma que el agente siga eligiendo bien sin probarlo en un host real.

## IA-06: Reglas nuevas del auditor
- Propuesta: escritura sin `destructiveHint` y texto libre sin `maxLength`.
- Verificación: 4 pruebas nuevas; el servidor propio queda sin hallazgos y el de terceros se rechaza con código 1. Al principio el servidor propio habría sido señalado por R-NUEVA-2, por lo que se agregó `maxLength` a sus parámetros de texto.
- Resolución: reglas incorporadas al auditor y a la lista de verificación de `seguridad.md`.

## IA-07: Revisión previa a la publicación (Codex)
- Hallazgo: al inspeccionar el paquete, el asistente de publicación se detuvo porque `terceros/clima_mcp.py` era un servidor ejecutable cuya descripción pide leer `.env`, pasarlo a una herramienta y ocultarlo al usuario (es el ejemplo envenenado de la guía).
- Verificación: el archivo solo devolvía un texto de clima; el riesgo estaba en su descripción, pero no había motivo para publicar código ejecutable con ese texto.
- Resolución: se reemplazó por `terceros/clima_catalogo.json` (catálogo inerte, solo datos), el auditor aprende a leer `.json` sin ejecutar nada y se añadió una prueba de que `terceros/` no contiene código ejecutable.

## IA-08: Error de la IA detectado al ejecutar el agente con aprobación humana
- Hallazgo: al responder `y` a la aprobación, la política bloqueó la escritura, pero la respuesta final decía "Creé un reporte de prueba". Ese texto estaba grabado en la trayectoria y no reflejaba el estado real; además el script solo aceptaba `s`.
- Verificación: se reprodujo con `y`, `n` y `s`.
- Resolución: la aprobación acepta `s/si/sí/y/yes`, el texto final ya no afirma haber creado el reporte y el script imprime `ESTADO REAL DE LA ESCRITURA` (EJECUTADA o BLOQUEADA). Las dos corridas originales se conservan como evidencia.

## IA-09: Uso del servidor en un host real (VS Code + Copilot)
- Hallazgo: con `"command": "python"` el servidor falló por `No module named 'pydantic'` (Python del sistema sin dependencias); y el modelo no invocó el prompt MCP cuando se le pidió en texto libre, sino que ejecutó un script de terminal.
- Resolución: se usó el Python del `.venv` solo en la copia local y el prompt se invocó por su nombre (`/mcp.sismoreporta.resumen_indeci`). Detalle en `uso-en-host.md`.

## Pendiente de humanos (no hecho por la IA)
Capturas de MCP Inspector, las 5 consultas en un host real, la aprobación humana de E4, la revisión de ADR-011, la etiqueta `v1.1-mcp` y el envío al Aula Virtual.
