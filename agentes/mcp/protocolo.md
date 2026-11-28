# E6: Análisis del protocolo y del costo de contexto

Fuente: `trazas/mcp_trafico.jsonl` (generada con `python sismo_agente.py` a través del espía) y
`python cliente/traza_mcp.py`. **Medido en el entorno de preparación (Linux, Python 3.13, `mcp` 2.3.0); repítase en
su máquina antes de entregar y actualice las cifras.** Los tiempos absolutos dependerán de su equipo.

## Diagrama de secuencia
![Secuencia JSON-RPC](trazas/mcp_trafico.png) · fuente: [mcp_trafico.mmd](trazas/mcp_trafico.mmd)

## Métricas del tráfico
| Pregunta | Respuesta según la traza |
|---|---|
| ¿Cuántos mensajes? | 14 mensajes JSON-RPC (9411 bytes) para responder la consulta |
| ¿Dónde se va el tiempo? | `server/discover` ≈ 662 ms (incluye el arranque del servidor); `tools/list` 1,3 ms; `resources/read` 1,7 ms; `tools/call` entre 1,7 y 8,0 ms |
| ¿Hubo errores? | 1, de negocio (`Zona desconocida 'Cerro Colorad'`, `isError: true`); el mensaje lista las zonas válidas y el agente se corrigió en el paso siguiente |
| ¿Hay sesión? | No: sin `initialize`; cada petición lleva su versión en `_meta` (especificación 2026-07-28) |

Nota: en esta ejecución la aprobación de la escritura fue **automática** (modo de prueba). El diagrama dibuja
"¿apruebas?/sí" porque `traza_mcp.py` lo agrega por nombre de herramienta, no porque se haya registrado una respuesta
humana. Para E4 ejecute `python sismo_agente.py --aprobar` y responda `s` usted mismo.

## Optimización del catálogo (costo ≈ caracteres de la definición / 4)
Medido con `python cliente/costo_catalogo.py <etiqueta>` (`trazas/costo-catalogo-v1.json` y `-v2.json`).

| Herramienta | v1 (descripciones largas) | v2 (optimizada) |
|---|---|---|
| reportes_por_zona | 201 | 130 |
| prioridades | 134 | 88 |
| crear_reporte_prueba | 172 | 142 |
| **Total por llamada al modelo** | **507 tokens** | **360 tokens (−29 %)** |

Cambios de v1 a v2: se quitó la frase "es de solo lectura y no modifica nada" (ya lo dice `readOnlyHint`), se
abreviaron las listas de valores y se eliminó el texto que repetía lo que el esquema ya declara. Los límites
(`maxLength`, `minimum`, `maximum`) siguen en el esquema, así que la validación no se perdió.

**¿Siguió el agente eligiendo bien las herramientas?** Con la trayectoria grabada el agente usa las mismas
herramientas, pero esa grabación no prueba que un modelo real las elija igual. Falta contrastarlo en el host real
(E5): registre en `uso-en-host.md` si las 5 consultas eligieron las herramientas correctas con el catálogo v2.
