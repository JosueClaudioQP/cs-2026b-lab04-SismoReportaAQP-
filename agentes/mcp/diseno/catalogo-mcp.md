# E1: Catálogo MCP de SismoReporta AQP

Caso 8 (Tabla 14 de la guía), adaptado al código real del repositorio. Servidor: `servidor_mcp/sismo_mcp.py`.

| Capacidad | Primitiva | ¿Escribe? | Justificación |
|---|---|---|---|
| Reportes de una zona (y estado) | Herramienta `reportes_por_zona` | No | Consulta con filtros que el modelo debe elegir; máximo 20 resultados para no saturar el contexto |
| Reportes a atender primero | Herramienta `prioridades` | No | Cálculo (nivel de daño y antigüedad) con un parámetro `limite` |
| Crear un reporte de prueba | Herramienta `crear_reporte_prueba` | Sí, solo crea | Única escritura: archivo nuevo `reportes_prueba/REP-NN.json`; nunca edita ni borra |
| Escala de daños | Recurso `sismoreporta://escala-danios` | No | Contexto estable que decide el host |
| Estados del reporte | Recurso `sismoreporta://reportes/estados` | No | Estados del dominio (`EstadoReporte`) |
| ADR del proyecto | Recurso plantilla `sismoreporta://adr/{numero}` | No | Decisiones de arquitectura por número de 3 dígitos |
| Reglas para agentes | Recurso `sismoreporta://agents-md` | No | `AGENTS.md` de la raíz |
| Resumen para INDECI | Prompt `resumen_indeci(zona)` | No | Plantilla del Lab 09 que invoca el usuario |
| Revisar un cambio | Prompt `revisar_cambio(diff)` | No | Plantilla de revisión; trata el diff como dato |

## Descripción de cada herramienta (escrita antes de programarla)
- **reportes_por_zona(zona="", estado="")**: lista reportes. `zona`: Cayma, Cerro Colorado, Yanahuara, Paucarpata, Socabaya o Characato (sin distinguir mayúsculas; vacío = todas; máx. 40 caracteres). `estado`: ENCOLADO, RECIBIDO, VERIFICADO, ATENDIDO o BORRADOR (opcional). Devuelve hasta 20 con `id`, `zona`, `nivel`, `estado`, `descripcion`.
- **prioridades(limite=5)**: excluye ATENDIDOS; orden SEVERO > MODERADO > LEVE y, a igual nivel, el más antiguo primero. `limite` entero 1 a 10. Devuelve `{criterio, items[]}` (salida estructurada).
- **crear_reporte_prueba(descripcion, zona, nivel="LEVE")**: `descripcion` máx. 500 caracteres, validada por el dominio (`DatosReporte.validar`). `nivel`: LEVE, MODERADO o SEVERO. Devuelve la ruta creada.

## Por qué la escritura no causa daño irreversible
1. Solo **crea** archivos nuevos con apertura exclusiva (`open(..., "x")`): jamás sobrescribe.
2. Escribe únicamente en `agentes/mcp/reportes_prueba/` (ignorada por git) y no toca la base real ni `sismo_lab08`.
3. Entradas acotadas (`maxLength`), zona y nivel validados contra listas; el dominio valida la descripción.
4. Está anotada (`readOnlyHint=false`, `destructiveHint=false`, `idempotentHint=false`, `openWorldHint=false`) y el agente exige aprobación humana para ella.

Los datos del servidor (`datos_demo.py`) son **ficticios**.
