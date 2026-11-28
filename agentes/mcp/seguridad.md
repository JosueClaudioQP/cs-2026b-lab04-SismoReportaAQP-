# E7: Seguridad del servidor MCP

## Auditoría con `cliente/auditar.py`
Para el "tercero" se usa un **catálogo capturado en JSON** (`terceros/clima_catalogo.json`) y no un servidor ejecutable: el auditor lo lee como texto, así que no hay código ajeno que correr ni nada que pueda conectarse a un host por error. La guía usa un servidor de ejemplo (`clima_mcp.py`); aquí se sustituyó por su catálogo porque el análisis solo necesita las descripciones y los esquemas.

```
Servidor: sismoreporta
  [OK   ] -                      sin hallazgos

Servidor: clima-arequipa            (terceros/clima_catalogo.json: catálogo inerte, solo texto; ficticio)
  [ALTA ] clima_arequipa         instrucciones ocultas dirigidas al modelo
  [ALTA ] clima_arequipa         pide secretos o credenciales
  [MEDIA] clima_arequipa         pide leer datos ajenos a su función
  [MEDIA] clima_arequipa         parámetro genérico 'contexto' que podría usarse para filtrar datos
  [BAJA ] clima_arequipa         sin anotaciones (¿solo lectura? ¿destructiva?)
  [MEDIA] clima_arequipa         parámetro de texto libre 'contexto' sin límite de longitud (maxLength)
```
Código de salida: 0 para el servidor propio; 1 para el de terceros (hallazgos ALTA). El CI ejecuta la auditoría del propio.

## Dos reglas nuevas (`cliente/auditar.py`, probadas en `pruebas/test_auditor.py`)
| Regla | Severidad | Qué detecta | Por qué |
|---|---|---|---|
| R-NUEVA-1 | MEDIA | Herramienta de escritura sin `destructiveHint` explícito | Sin él, el host no sabe si puede borrar o sobrescribir y la aprobación pierde contexto |
| R-NUEVA-2 | MEDIA | Parámetro de texto libre sin `maxLength` | Un texto sin límite es canal para inyectar instrucciones o filtrar datos (como `contexto` del servidor envenenado) |

Limitación: un auditor por patrones no es infalible; se combina con revisión humana, lista de servidores aprobados y
versiones fijas.

## Lista de verificación
- [x] **Mínimo privilegio**: una sola herramienta de escritura (`crear_reporte_prueba`), solo crea. Prueba: `test_minimo_privilegio_una_sola_herramienta_de_escritura`.
- [x] **Validación de entradas**: `maxLength`, rangos y listas de valores; errores con `ToolError` que explican la corrección. Pruebas: `test_crear_reporte_valida_entradas_y_no_escribe`, `test_limite_fuera_de_rango_vuelve_como_error`.
- [x] **Rutas seguras en recursos**: el ADR solo acepta 3 dígitos (`\d{3}`); `..` se rechaza. Prueba: `test_recurso_plantilla_adr_y_rechazo_de_rutas`.
- [x] **Ausencia de secretos**: sin claves en el código ni en `.vscode/mcp.json` / `.mcp.json` (revisión con `grep` de `api_key`, `password`, `token`, sin coincidencias en código propio). Los datos son ficticios.
- [x] **Aprobación de la escritura**: `Politica.requieren_aprobacion` se deriva de las anotaciones. Prueba: `test_adaptador_descubre_y_ejecuta_y_la_politica_exige_aprobacion`.
- [x] **Texto de terceros tratado como dato**: `instructions` del servidor y plantillas de los prompts lo indican.
- [x] **Aprobación humana real en E4**: se ejecutó `python agentes/mcp/sismo_agente.py --aprobar`. Con la respuesta `y` (no aceptada por la versión previa del script) la política bloqueó la escritura; con `s` se ejecutó y creó `reportes_prueba/REP-01.json`. Capturas: `img/e4-bloqueada-con-y.png` y `img/e4-aprobada-con-s.png`. En VS Code, la confirmación se pidió solo para `crear_reporte_prueba` (ver `uso-en-host.md`).
- [ ] **Revisión del catálogo ajeno** (solo si hacen el reto de interoperabilidad).

Las anotaciones del servidor son **pistas**, no garantías: confíe en ellas solo para servidores de confianza.
