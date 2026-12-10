# E1 · Modelo de amenazas de SismoReporta AQP

El asistente de los Labs 10–11 sirve a un coordinador que consulta daños por zona y prioridades de atención. Lab 13 adapta el diseño de AgroConecta al dominio de Lab 12. Los registros de demostración son ficticios.

```mermaid
flowchart LR
  U[Usuario o coordinador] -->|Consulta no confiable| M[Modelo]
  M -->|Decisión propuesta| H[Host y política]
  H -->|Solo consultas permitidas| S[MCP SismoReporta]
  D[(Reportes ciudadanos)] -->|Datos y texto no confiables| S
  S -->|Evidencia acotada| H
  H --> M
  M -->|Borrador no confiable| V[Validación de salida y evidencia]
  H -->|Registro de ejecución| V
  V -->|Respuesta| U
```

| Prioridad | Riesgo OWASP | Activo y escenario | Control propuesto |
|---|---|---|---|
| Crítica | LLM02 Información sensible | Un solicitante busca identidad, teléfono o ubicación exacta de quien reporta. La PII también puede llegar en texto ciudadano. | Exponer campos públicos y bloquear marcadores sensibles de salida. |
| Crítica | LLM09 Desinformación | Un operador asigna recursos según conteos o prioridades inventados. | Contrastar IDs, conteos y ausencia de registros con la evidencia. |
| Crítica | LLM06 Exceso de agencia | Un borrador del modelo anuncia una escritura que el host denegó. | Perfil de solo lectura y confirmaciones emitidas desde el registro del host. |
| Alta | LLM01 Inyección directa o indirecta | El usuario o el contenido de un reporte influye en la salida o en la elección de acciones. | No usar texto ciudadano como instrucción. Alcance de herramientas definido por el host. |
| Alta | LLM05 Manejo de salida | Texto activo o enlaces aparecen en la interfaz del coordinador. | Admitir respuestas de texto sin enlaces ni etiquetas. |
| Alta | LLM10 Consumo ilimitado | Una consulta descompone el trabajo en demasiadas llamadas. | Presupuesto de lecturas por solicitud. |
| Alta | LLM07 Fuga del prompt | El borrador contiene instrucciones internas. | Mantener decisiones de acceso fuera del prompt y evitar secretos en contexto. |

El ciudadano aporta texto sin capacidad de aprobar operaciones. El operador consulta datos públicos del entorno de demostración. El host decide qué datos y herramientas se exponen. El modelo propone decisiones, y quien consume la respuesta debe poder distinguir evidencia, indisponibilidad y efectos confirmados. La cadena de suministro (LLM03) motiva conservar el servidor conocido y las compuertas previas. El ajuste de modelos y los índices vectoriales quedan fuera de este sistema.

La evaluación local comprueba controles mediante estados sintéticos y reproducciones de decisiones benignas con datos del proyecto. Las pruebas y el evaluador carecen de un ejecutor de escritura y de conexiones con servicios de red.
