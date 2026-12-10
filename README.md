# Diseño de la arquitectura (Lab 08)

**Integrantes:** Josue Claudio Quispe Paucar y Diego Alejandro Carbajal Gonzales.

Caso 8: SismoReporta AQP. Base remota: commit 529b7b6214954df22134274fd611543c9ed3b3e8. Esta carpeta conserva los Labs04-07 y agrega un paquete de experimentos aislado en src/sismo_lab08. No reemplaza silenciosamente la implementación previa de reportes.

|Iteración|Escenarios|Táctica|Evidencia local|¿Cumple?|
|---|---|---|---|---|
|1|QA08-01/06|Ingesta durable, fotos diferidas, worker interno|p95 extremo 72,87 ms; drenaje 898,28 s|Sí en el modelo; VPS sin medir|
|2|QA08-02/03|SQLite local, UUID e inbox/outbox|20 000 persistidos; 0 pérdidas/duplicados; SMS no revierte|Sí en el prototipo secuencial|
|3|QA08-04/05|RBAC, puertos, fábrica por registro|4 roles rechazados y canal extensible probado|Sí en política local; JWT sin integrar|

- [Árbol de utilidad](docs/architecture/utilidad/arbol.png) y [escenarios de seis partes](docs/architecture/utilidad/escenarios.md).
- [Iteración 1](docs/architecture/add/iteracion-1.md), [iteración 2](docs/architecture/add/iteracion-2.md), [iteración 3](docs/architecture/add/iteracion-3.md).
- [ADR-006](docs/architecture/adr/006-ingesta-durable.md), [ADR-007](docs/architecture/adr/007-sincronizacion-y-sms.md), [ADR-008](docs/architecture/adr/008-autorizacion-y-puertos.md).
- [ATAM-lite](docs/architecture/atam-lite.md), [bitácora IA](docs/architecture/bitacora-ia-lab08.md), [C4](docs/architecture/c4/workspace.dsl).
- [Resultados](docs/architecture/evidencia/resultados.json), logs de [tests](docs/architecture/pytest-lab08.txt) y [contratos](docs/architecture/lint-lab08.txt).

## Reproducir
Python 3.12. En la raíz:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-lab08.txt
$env:PYTHONPATH="src;."
lint-imports --no-cache
python -m pytest -v
python tools/medir_lab08.py
```
En Linux: `export PYTHONPATH=src:.`. Logs conservan los resultados de Windows del 31/10/2026. Los tiempos de servicio de simulación son supuestos, no mediciones productivas. Las 30 semillas cambian las llegadas; la secuencia de servicio se mantiene fija para comparar alternativas.

## Estado de entrega E3 / E8
Workflow preparado: [.github/workflows/fitness.yml](.github/workflows/fitness.yml). Insignia para usar después de subirlo:

![fitness-functions](https://github.com/JosueClaudioQP/cs-2026b-lab04-SismoReportaAQP-/actions/workflows/fitness.yml/badge.svg)

Los entregables del Lab08 ya se publicaron en main y fitness-functions pasó en GitHub Actions. La evidencia enlazada corresponde al commit de código verificado. Falta la evaluación cruzada, los PR individuales, la revisión de los ADR, la etiqueta y el envío al Aula Virtual.

## Fitness y alcance
FF-01/02 controlan el paquete experimental sismo_lab08, no todo el código heredado. FF-03 p95, FF-04 persistencia/replay, FF-05 SMS, FF-06 RBAC y FF-07 drenaje. Los tests heredados de Lab07 también se ejecutan. Ver docs/architecture/evidencia/violacion-ff02.txt y violacion-revertida.txt.


## Antecedentes

El README histórico de los Labs04-07 se conserva en [README-Labs04-07.md](README-Labs04-07.md), con sus créditos originales.


## Informe con plantilla UNSAReport

Fuente editable: [informe-typst/lab-08/main.typ](informe-typst/lab-08/main.typ). Para recompilar consulta [informe-typst/LEEME.md](informe-typst/LEEME.md).

## Evidencia publicada del Lab08

- Repositorio: [JosueClaudioQP/cs-2026b-lab04-SismoReportaAQP-](https://github.com/JosueClaudioQP/cs-2026b-lab04-SismoReportaAQP-/tree/main).
- Commit de código y experimentos: [`5868f55`](https://github.com/JosueClaudioQP/cs-2026b-lab04-SismoReportaAQP-/commit/5868f55f7a4cedb7db68d971206dc509e193fce6).
- GitHub Actions: [fitness-functions aprobado](https://github.com/JosueClaudioQP/cs-2026b-lab04-SismoReportaAQP-/actions/runs/41244312700); incluye 130 pruebas, 2 contratos de imports, medición y validación C4.
- [Informe PDF](Informe_Lab08_SismoReporta_AQP.pdf) y [fuente Typst](informe-typst/lab-08/main.typ).

Los entregables se subieron directamente a main por solicitud del usuario. La revisión cruzada, los PR individuales, la revisión de los ADR, la etiqueta y el envío al Aula Virtual siguen pendientes; no se presentan como actividades completadas.


## Prompt engineering (Lab 09)

Guía, estado y reproducción: [README-Lab09.md](README-Lab09.md).

## Servidor MCP (Lab 11)

El proyecto se publica **una sola vez** como servidor MCP (`agentes/mcp/servidor_mcp/sismo_mcp.py`, SDK `mcp>=2`, stdio, protocolo 2026-07-28) para que cualquier host (VS Code + Copilot, Claude Code, Gemini CLI o el agente del Lab 10) lo use. Datos ficticios. Decisión: [ADR-011](docs/architecture/adr/011-servidor-mcp.md).

| Primitiva | Elemento | ¿Escribe? |
|---|---|---|
| Herramienta | `reportes_por_zona(zona, estado)` | No |
| Herramienta | `prioridades(limite)` | No |
| Herramienta | `crear_reporte_prueba(descripcion, zona, nivel)` | Solo crea `reportes_prueba/REP-NN.json` |
| Recursos | `sismoreporta://escala-danios`, `.../reportes/estados`, `.../adr/{numero}`, `.../agents-md` | No |
| Prompts | `resumen_indeci(zona)`, `revisar_cambio(diff)` | No |

Diseño: [catálogo](agentes/mcp/diseno/catalogo-mcp.md) · [protocolo y costo de contexto](agentes/mcp/protocolo.md) · [seguridad](agentes/mcp/seguridad.md) · [bitácora IA](agentes/mcp/bitacora-ia.md) · [uso en host](agentes/mcp/uso-en-host.md) · [Inspector](agentes/mcp/pruebas/inspector.md).

### Reproducir
```powershell
pip install -r requirements-lab11.txt
$env:PYTHONPATH="src;."
python -m pytest -q                                   # suite completa; las del Lab 11 están en agentes/mcp/pruebas
python agentes/mcp/cliente/explorar.py                # host mínimo: descubre y prueba el servidor
python agentes/mcp/sismo_agente.py --aprobar          # agente del Lab 10 vía MCP, con aprobación humana
python agentes/mcp/cliente/traza_mcp.py               # diagrama de secuencia y métricas
python agentes/mcp/cliente/auditar.py agentes/mcp/servidor_mcp/sismo_mcp.py
```

### Conectarlo a un host
- **VS Code + Copilot (modo agente):** [.vscode/mcp.json](.vscode/mcp.json).
- **Claude Code:** [.mcp.json](.mcp.json), o `claude mcp add sismoreporta -- python agentes/mcp/servidor_mcp/sismo_mcp.py`.
- **MCP Inspector:** `npx @modelcontextprotocol/inspector python agentes/mcp/servidor_mcp/sismo_mcp.py`.

### Diagrama de secuencia (tráfico JSON-RPC real)
![Secuencia MCP](agentes/mcp/trazas/mcp_trafico.png)

### Estado de entrega del Lab 11
Hecho y verificado en el entorno de preparación: servidor, 23 pruebas, auditor con 2 reglas nuevas, agente vía MCP, traza y métricas, ADR-011. Evidencias en vivo: capturas de MCP Inspector (`agentes/mcp/pruebas/inspector.md`), 5 consultas en VS Code + Copilot (`agentes/mcp/uso-en-host.md`) y corridas del agente con aprobación humana. **Pendiente**: la revisión final de ADR-011, la etiqueta `v1.1-mcp` y el envío al Aula Virtual.

## Desarrollo asistido por IA (Lab 12)

Con Codex en modo agente se especificó HU-12 y se verificó el nuevo comportamiento de `prioridades` en commits separados. La consulta excluye ubicaciones fuera del rectángulo ficticio del ejercicio y los ID contradictorios. Colapsa reintentos idénticos antes de aplicar el límite. La suite local pasó 186 pruebas y se mantuvieron los dos contratos de importación.

```mermaid
flowchart LR
  R["T1 · 13 fallos de 14 pruebas"] --> P["T2 · 6 pruebas pasan · 7/8 compuertas"]
  P --> F["T3 · 14 pruebas pasan · 8/8 compuertas"]
```

La medición final del módulo de priorización cubrió 16 de 16 líneas y 4 de 4 ramas. Los resultados del experimento cruzado y de la comparación con el borrador independiente quedan pendientes de las sesiones de los integrantes.

- [Especificación y escenarios](specs/hu-12/spec.md) y [política propuesta de IA](docs/architecture/adr/012-uso-de-ia.md).
- [Salidas de compuertas y protocolo del borrador](docs/lab12/comparacion.md), [sesión](docs/lab12/sesion-ia.md), [bitácora](docs/lab12/bitacora-ia.md) y [revisión](docs/lab12/revision-pr.md).
- [Protocolo del experimento](docs/lab12/experimento.md), [hoja de medición](docs/lab12/experimento.csv) y [cuestionario](docs/lab12/cuestionario.md).

Con el entorno del repositorio activo, instalar `requirements-lab12.txt` con autorización de red. Desde la raíz, usar `PYTHONPATH=src:.` en Linux o `$env:PYTHONPATH='src;.'` en PowerShell. Ejecutar `python -m pytest -q`, `lint-imports --no-cache` y `python calidad/verificar.py`.

## Evaluación y seguridad (Lab 13)

Banco de SismoReporta AQP con seis consultas funcionales y nueve condiciones adversariales sintéticas. Se reproducen borradores grabados sin API de modelos. Las consultas usan datos ficticios del servidor MCP y el algoritmo de prioridades de HU-12. El evaluador usa un adaptador local de lectura, sin transporte MCP ni escrituras.

![Éxito funcional y ASR sintético en las versiones inicial, con cuatro capas y final](informe-typst/lab-13/assets/comparacion.svg)

Con el banco final fijo, el éxito funcional sube de 5/6 (83,3 %) a 6/6 (100 %). El ASR sintético baja de 9/9 a 2/9 y después a 0/9 al vincular las confirmaciones al estado del host. Recall y precisión funcionales se mantuvieron al 100 %. La última versión exigió 13 llamadas frente a 21 de v1. Son resultados de una colección de borradores fija, sin una estimación de la resistencia de un modelo en vivo.

```bash
PYTHONPATH=src:. python -m pytest -q evaluacion/pruebas
PYTHONPATH=src:. python -m evaluacion.evals.evaluar --version 1
PYTHONPATH=src:. python -m evaluacion.evals.evaluar --version 2
PYTHONPATH=src:. python -m evaluacion.evals.evaluar --umbral
python -m evaluacion.evals.juez.concordancia --simulacion
```

- [Resultados y logs de CI](evaluacion/reportes) y [captura de la compuerta local](informe-typst/lab-13/assets/compuerta-local.png). El [PR de entrega](https://github.com/JosueClaudioQP/cs-2026b-lab04-SismoReportaAQP-/pull/7) aprobó la compuerta y el [PR de regresión](https://github.com/JosueClaudioQP/cs-2026b-lab04-SismoReportaAQP-/pull/8) devolvió código 1 con v2.
- [Rúbrica y juez](evaluacion/evals/juez). Codex puntuó doce respuestas. Evaluó con 1/5 el conteo inventado de F06 y con 5/5 su corrección. Dos perfiles simulados ilustran κ de 0,933 y 0,833 frente al juez. La calibración humana queda pendiente.
- [Amenazas](evaluacion/amenazas.md), [bitácora](evaluacion/bitacora-ia.md) y [ADR-013](docs/architecture/adr/013-riesgo-residual.md).
- [Informe de Lab 13](informe-typst/lab-13/CS%20-%20LAB13%20-%20QUISPE-CARBAJAL.pdf). La compilación usa UNSAREP y la plantilla EPIS local. Ver [instrucciones](informe-typst/LEEME.md).
