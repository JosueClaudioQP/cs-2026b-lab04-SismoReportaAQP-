# E3: Evidencias de MCP Inspector

Herramienta: MCP Inspector v2.17.0, servidor lanzado con
`npx @modelcontextprotocol/inspector python agentes/mcp/servidor_mcp/sismo_mcp.py` (28/11/2026).
Las capturas son de la sesión real del equipo. Los comentarios son un borrador que los integrantes deben revisar.

## 0. Conexión
![Conexión](img/00-conexion.png)

El servidor `sismoreporta` conecta por STDIO. El Inspector negocia **MCP 2025-11-25** (el panel de mensajes lo marca
*Legacy*) y el servidor lo atiende igual, es decir, acepta hosts que aún no usan la versión 2026-07-28.

## 1. Catálogo
![Catálogo: mensaje tools/list](img/01-catalogo.png)

Mensaje `TOOLS/LIST` del panel *Protocol* (filtrado por método). La respuesta publica, para cada herramienta, su descripción, el esquema de entrada y las anotaciones. En la captura se ve `reportes_por_zona` con `readOnlyHint: true` y `openWorldHint: false`, los límites `maxLength` (40 para `zona`, 15 para `estado`) y un `outputSchema`.

Comentario: el catálogo tiene 3 herramientas (`Tools (3)` en las demás capturas), dos de solo lectura (badge READ-ONLY) y una de escritura, `crear_reporte_prueba`, anotada con `readOnlyHint: false` y `destructiveHint: false`.

## 2. Llamada correcta
![prioridades](img/02-llamada-correcta-prioridades.png)

`prioridades` con `limite = 3`: devuelve R-001 (Cayma), R-003 y R-004 (Cerro Colorado), todos SEVERO, en 25 ms. El resultado llega como *Structured Output* (`criterio` e `items`).

![Mensaje JSON-RPC](img/02b-protocolo-prioridades.png)

En el panel *Protocol* se ve la petición `tools/call` y su respuesta: `isError: false`, `content` con el texto y `structuredContent` con el mismo objeto.

## 3. Llamada con error
![Error](img/03-error-zona-invalida.png)

`reportes_por_zona` con `zona = Caima` devuelve *Tool Error*: `Zona desconocida 'Caima'. Valores válidos: Cayma, Cerro Colorado, Yanahuara, Paucarpata, Socabaya, Characato`. El mensaje indica cómo corregirse, de modo que un agente puede reintentar con el nombre correcto. En el panel de mensajes la llamada aparece como `OK`: el protocolo respondió bien y el error es de la herramienta (`isError`), no del transporte.

## Evidencia adicional
Escritura acotada: `crear_reporte_prueba` crea `reportes_prueba/REP-01.json`.
![Crear reporte](img/extra-crear-reporte.png)

Consulta filtrada por zona (`Cerro Colorado`, 3 reportes):
![Reportes por zona](img/extra-reportes-por-zona.png)
