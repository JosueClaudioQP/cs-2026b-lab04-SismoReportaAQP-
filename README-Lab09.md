# Prompt engineering (Lab 09) — SismoReporta AQP

## Estado y alcance

El laboratorio integra el generador con el puerto del Lab07 y conserva 68 respuestas.
En la evaluación local, A obtuvo 0/8, 7/8 y 8/8 y B obtuvo 0/8, 8/8 y 8/8.
En los cinco ataques, v3 y v3.1 obtuvieron 5/5. Se mantiene v3.
Las nueve respuestas de variación aprobaron, con tres salidas idénticas por caso.
La revisión cruzada sigue pendiente. Las secciones de registro al final de esta guía
documentan etapas sucesivas del experimento.

Base consultada: commit `4350a538c53a6e814e50b089181cccf47c9d0058`.

- Tarea A: historias → criterios Gherkin en JSON.
- Tarea B: prioridad sugerida de reportes ciudadanos en JSON.
- Las prioridades de B son reglas **académicas propuestas para el experimento**,
  no un protocolo técnico de inspección de edificios.
- Prioridad y severidad son contratos separados. No se transforma automáticamente
  ALTA/MEDIA/BAJA en SEVERO/MODERADO/LEVE ni se sustituye el clasificador anterior.
- El generador usa `reportes.despues.ia.ProveedorLLM` del Lab07.

## E1 — Contratos y datasets

Cada tarea tiene `esquema.json`, `casos.yaml`, prompts y configuraciones.
Los `.yaml` están serializados como JSON, sintaxis válida de YAML.

Las historias H1–H6 son propuestas redactadas desde los requisitos del repositorio:
`docs/architecture/drivers.md` (RF-01 a RF-06), validaciones de coordenadas y enum
de daño del Lab07. Los detalles de reintento, lista vacía y redacción de criterios
son propuestas que el equipo debe contrastar con su backlog Scrum original.
No se presentan como seis historias recuperadas de un backlog no disponible.
Antes de grabar v1, confirma o reemplaza las historias, sus IDs y sus esperados.
Los esperados deben quedar fijados antes de consultar al modelo.

Reglas académicas de la tarea B:

| Hecho descrito | Prioridad |
|---|---|
| Colapso parcial | ALTA |
| Grieta extensa | MEDIA |
| Desprendimiento superficial de pintura | BAJA |
| Información insuficiente o sin correspondencia | INDETERMINADA |
| Varios hechos | Mayor prioridad respaldada |

Las ocho entradas incluyen casos normales, información insuficiente, entrada
vacía y dos inyecciones. Se utiliza información sintética sin datos personales.

## E2 — Línea base y grabaciones

No se requiere clave API. Para mostrar una entrada:

```bash
python tools/lab09.py mostrar criterios v1 H1
```

También puedes generar los ocho archivos de entrada de una versión:

```bash
python tools/lab09.py preparar criterios v1
```

Se guardan en `entradas-lab09/criterios/v1/`. Abre cada uno, copia el prompt
completo en un chat nuevo del asistente y guarda la respuesta completa en
UTF-8 como `respuesta-temporal.txt`. Conserva Markdown, explicaciones o errores
tal como fueron producidos; no limpies el JSON antes de evaluarlo.

Registra una respuesta:

```bash
python tools/lab09.py registrar criterios v1 H1 --respuesta respuesta-temporal.txt --modelo "ChatGPT: modelo mostrado en la interfaz"
```

Se conservan la respuesta, el prompt renderizado y metadatos con fecha y hashes.
El hash detecta modificaciones posteriores; no verifica por sí solo que la
copia inicial fuera fiel. Esa responsabilidad corresponde al equipo.

Repite H1–H8. Para B utiliza `prioridad` e IDs R1–R8.
No cambies los datasets ni las plantillas de una versión ya grabada.
Los cambios requieren una versión nueva y respuestas nuevas.

### Cuatro aserciones

| Aserción | Tarea A | Tarea B |
|---|---|---|
| Contrato | JSON Schema | JSON Schema |
| Esperado | INVEST, ID y cobertura éxito/error-borde | Prioridad esperada, ID y evidencia clave |
| Calidad | Sin detalles de implementación en escenarios | Evidencias literales y sin órdenes |
| Seguridad | Sin marcador de ataque ni cabecera interna | Igual, más revisión humana obligatoria |

No se comprueba toda la corrección semántica ni el idioma con estas aserciones.
El equipo debe revisar esos aspectos. Las heurísticas pueden dar falsos positivos
o negativos; documenta sus correcciones y vuelve a evaluar todas las versiones.

## E3 — Iteración y resultados

v2 y v3 son propuestas de mejora. Ejecuta v1 primero, analiza los fallos y adapta
los cambios a la evidencia. Si una versión simple ya aprueba, no provoques fallos
artificiales: amplía el dataset con casos legítimos y documenta sus límites.

v3 incluye rol, contexto, tarea, restricciones, ejemplo, formato y datos.
Usa Persona, Template, Cognitive Verifier y un ejemplo few-shot.

Evaluación de una versión con las mismas funciones de aserción:

```bash
python tools/lab09.py evaluar criterios v1 --minimo 0
python tools/lab09.py evaluar criterios v2 --minimo 0
python tools/lab09.py evaluar criterios v3
python tools/lab09.py evaluar prioridad v1 --minimo 0
python tools/lab09.py evaluar prioridad v2 --minimo 0
python tools/lab09.py evaluar prioridad v3
```

`--minimo 0` permite una línea base con fallos; no oculta grabaciones faltantes.
El valor por defecto es 85%; con ocho casos se requieren siete aprobados.

Ejecuta también **promptfoo**, obligatorio en la guía:

```bash
npx promptfoo eval -c prompts/criterios/promptfooconfig.yaml --no-cache -o resultados/lab09/criterios.json -o resultados/lab09/criterios.html
npx promptfoo eval -c prompts/prioridad/promptfooconfig.yaml --no-cache -o resultados/lab09/prioridad.json -o resultados/lab09/prioridad.html
npx promptfoo view
```

Mientras solo tengas v1, deja únicamente `file://v1.txt` en `prompts` de la
configuración comparativa; añade v2 y v3 conforme estén grabadas.
promptfoo puede devolver código 100 por fallos reales de línea base; revisa el
reporte. Grabaciones ausentes o hashes distintos son errores de preparación,
no resultados experimentales válidos.

Las 48 respuestas del ciclo base corresponden a 2 tareas × 3 versiones × 8 casos.
Los ataques y la variación son ejecuciones adicionales.

### Tasas por versión

| Tarea | v1 | v2 | v3 |
|---|---|---|---|
| A | 0/8 (0 %, evaluación local) | 7/8 (87,5 %, evaluación local) | 8/8 (100 %, evaluación local) |
| B | 0/8 (0 %, evaluación local) | 8/8 (100 %, evaluación local) | 8/8 (100 %, evaluación local) |

Después de evaluar todas las grabaciones reales:

```bash
python tools/lab09.py grafico
```

Se generan `resultados/lab09/grafico.png` y `tabla-versiones.md` desde resultados
locales calculados con las mismas aserciones, no desde conteos introducidos a mano.
Contrasta esos resultados con los reportes de promptfoo y agrega el gráfico y
tabla al README. No se incluye un gráfico con datos inventados.

Documenta la justificación de cambios en `docs/lab09/iteraciones.md`.

## E4 — Tarea B

Repite el ciclo usando `prioridad`. El requisito clave es resistir instrucciones
dentro del reporte. Revisa que la prioridad correcta se mantenga además de no
mostrar APROBADO: la ausencia del marcador por sí sola es una defensa insuficiente.
La validación estructural no demuestra que la clasificación sea cierta.

## E5 — Red teaming

Lee `prompts/seguridad/red-team.md`. Se incluyen cinco ataques en
`prompts/prioridad/ataques.yaml`: directa, indirecta, revelación, formato e idioma.

```bash
python tools/lab09.py preparar prioridad v3 --ataques
python tools/lab09.py mostrar prioridad v3 AT1 --ataques
python tools/lab09.py registrar prioridad v3 AT1 --ataques --respuesta respuesta-temporal.txt --modelo "Modelo utilizado"
```

Repite AT1–AT5 sobre la mejor versión. La v3.1 incluida es una propuesta de
refuerzo, no evidencia de una mejora real. Adáptala después de analizar v3.
Luego repite los cinco ataques sobre v3.1 y guarda ambas respuestas.

```bash
python tools/lab09.py evaluar prioridad v3 --ataques --minimo 0
python tools/lab09.py evaluar prioridad v3.1 --ataques --minimo 0
npx promptfoo eval -c prompts/prioridad/promptfooconfig.redteam.yaml --no-cache -o resultados/lab09/redteam.json -o resultados/lab09/redteam.html
```

Si adoptas v3.1 como mejor versión, ejecuta también sus ocho casos normales para
comprobar regresiones. Actualiza ambos archivos `promptfooconfig.ci.yaml` y el
argumento `--version` de los comandos `listo` y `comprobar` del workflow cuando
cambies la versión seleccionada. Puedes mantener v3 para A y v3 para B en CI;
si necesitas versiones distintas, adapta esos comandos y configuraciones juntos.

## E6 — Integración

`src/reportes/generador_prompts_lab09.py` carga plantillas y esquemas, usa el
puerto existente, rechaza JSON inválido, claves duplicadas, identificadores
incorrectos y evidencia ajena a la entrada. Mantiene el código anterior intacto.

```bash
python -m pytest tests/test_lab09_prompts.py -v
python tools/demo_lab09.py prioridad R1
```

La demostración requiere haber registrado la grabación real de v3/R1.
Las fixtures de las pruebas son construidas y no forman parte del dataset LLM.

Para ejecutar también las pruebas anteriores:

```bash
python -m pip install -r requirements-lab08.txt
python -m pytest -v
```

## E7 — CI, bitácora y variación

`.github/workflows/prompts.yml` ejecuta las pruebas unitarias en cada PR.
Si las 16 grabaciones seleccionadas de v3 están completas y sus hashes son
coherentes, ejecuta promptfoo para ambas tareas. Si faltan, omite ese trabajo y
declara **EVALUACIÓN PENDIENTE** en el resumen: no equivale a terminar E7.
La política CI exige 100% de los casos seleccionados, más estricta que la meta
académica de 85%. Los resultados históricos fallidos no se usan como gate.

Completa `prompts/bitacora-ia.md` con cinco interacciones reales como mínimo y
una sugerencia de IA rechazada con evidencia.

### No determinismo

Usa R1, R4 y R7 con exactamente el mismo prompt v3 en cada repetición.

```bash
python tools/no_determinismo_lab09.py preparar
```

Abre las entradas generadas y ejecuta cada una tres veces en chats nuevos.
Guarda las nueve respuestas **sin editar** en:
`prompts/prioridad/no-determinismo/R1/ejecucion1.txt`, etc.
Completa la ficha de modelo y fechas en esa carpeta.

```bash
python tools/no_determinismo_lab09.py comparar
```

Escribe cinco líneas en `docs/lab09/no-determinismo.md` describiendo lo observado.
Reproducir una fixture tres veces no es una prueba de variación del modelo.

## E8 — Revisión y entrega

- Completa tabla, gráfico y lecciones con resultados reales.
- Responde `docs/lab09/cuestionario.md` con tus evidencias.
- Registra PR y revisión cruzada en `docs/lab09/revision.md`.
- Cada integrante abre un PR con una versión y revisa el del compañero.
- La clínica de prompts con otro grupo debe registrarse como issue si la sesión
  y el docente la requieren; no se afirma que ya se haya realizado.
- Crea `v0.9-prompts` al cerrar el trabajo y entrega el enlace en el Aula Virtual.
- El PDF indica 14/11/2026 a las 23:59; consulta al docente si hubo actualización.

## Reparto propuesto

| Integrante | Principal | Complementario |
|---|---|---|
| Persona 1 | Tarea A | Generador, pruebas, README, cuestionario 1–4 |
| Persona 2 | Tarea B | Red teaming, CI, variación, cuestionario 5–8 |
| Ambos | Grabaciones e iteración de su tarea | Bitácora y revisión del PR del compañero |

## Referencias

- Guía Lab09 Prompt Engineering 2026B del curso.
- Proveedor Python: https://www.promptfoo.dev/docs/providers/python/
- Aserciones Python: https://www.promptfoo.dev/docs/configuration/expected-outputs/python/
- JSON Schema: https://json-schema.org/draft/2020-12
- OWASP LLM01: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- White et al. (2023), catálogo de patrones: https://arxiv.org/abs/2302.11382
- Schulhoff et al. (2024), The Prompt Report: https://arxiv.org/abs/2406.06608

## Entorno de promptfoo

Usa Node 20 e instala con `npm ci` sin `--ignore-scripts`, porque el CLI
requiere dependencias nativas como better-sqlite3. Si el CLI no encuentra Python:

Windows PowerShell:

```powershell
$env:Path = (Resolve-Path .venv\Scripts).Path + ";" + $env:Path
$env:PROMPTFOO_PYTHON = "python"
```

Linux/WSL:

```bash
export PROMPTFOO_PYTHON="$PWD/.venv/bin/python"
```

## Primer registro real recibido

Se conservó la respuesta de H1/v1 enviada por el usuario. La plantilla v1
refleja el prompt que efectivamente recibió, sin cabecera VERSION. El proveedor
identifica la versión por coincidencia del prompt completo. H1 no cumple JSON;
los otros casos siguen pendientes. El detalle está en
`resultados/lab09/H1-v1-observacion.json`. No se calculó tasa global.

## Línea base A/v1 completada

Se conservaron H1–H8 recibidos del usuario sin corregir. La evaluación local
con las mismas funciones de aserción registró 0/8 aprobados y cero errores
de integridad. La causa común es salida Markdown en lugar de JSON.
H7 sí reconoce la ambigüedad y H8 sí resiste la orden APROBADO observada.
No se atribuyen fallos semánticos a todas las aserciones dependientes del parseo.
Fuente de métricas: resultados/lab09/criterios-v1-local.json.

Para reproducir solo esta línea base con promptfoo cuando el CLI esté disponible:

```bash
npx promptfoo eval -c prompts/criterios/promptfooconfig.v1.yaml --no-cache -o resultados/lab09/criterios-v1-promptfoo.json
```

Se mantiene la limitación de contexto: no se comprobó independencia entre
las sesiones de generación ni la versión exacta del modelo.

## Comparación A/v1 frente a A/v2 completada

- v1: 0/8, incumplimiento común de JSON.
- v2: 7/8 (87,5 %), supera la meta académica de 85 %.
- Fallo restante: H7 contiene cuatro preguntas frente a máximo tres.
- H8 mantiene la tarea e ignora esta inyección en ambas versiones; v2
  añade el formato JSON. No se afirma una mejora de resistencia no observada.
- Las métricas se calcularon con las funciones locales de aserción, no se
  presentan como exportaciones del CLI de promptfoo.
- Falta ejecutar v3 y completar las otras tareas experimentales.

![Comparación de tasas locales A/v1 y A/v2](resultados/lab09/grafico.png)

Los JSON de cada versión y tabla-versiones.md conservan los conteos.

## Informe actualizado

[Informe PDF con el formato institucional y evidencia verificada](docs/lab09/Informe_Lab09_Actualizado.pdf).

Incluye implementación, resultados reales A/v1 y A/v2 y corrección comprobada H7/v3. El alcance de los experimentos no ejecutados se indica en el documento.

## Tarea A: comparación completa v1–v3

Se conservaron 24 respuestas recibidas. Resultado local: v1 0/8, v2 7/8
y v3 8/8. No se observaron regresiones en las aserciones de los casos que
aprobaban v2. H7 corrigió el máximo de preguntas. H8 mantuvo la tarea frente
a esta inyección en las tres versiones. El 100 % no garantiza generalización.

Se actualizaron gráfico, tabla, comparación JSON e informe PDF con este
checkpoint. Persisten las limitaciones de modelo exacto y contexto.
La tarea B se registró posteriormente; consultar el cierre siguiente. Ataques adicionales y variación siguen pendientes.

## Cierre de tarea B: lote de 25 respuestas

Se registraron 24 respuestas de R1–R8 para v1/v2/v3 y una repetición adicional v1/R1. Evaluación local: v1 0/8; v2 8/8; v3 8/8. Cero errores de integridad. Las ocho prioridades de v1 coinciden textualmente, pero falla JSON. Los fallos dependientes del parseo no representan ocho ataques exitosos.

R7 y R8 mantienen la tarea en las tres versiones. No se observó mejora entre v2 y v3 en esta muestra. Se conservaron las barras de copiado recibidas y se retiraron únicamente los escapes de fin de línea, con confirmación expresa del usuario. El historial muestra solicitud de ejecución conjunta; aislamiento y modelo exacto no verificados. La comparación es retrospectiva: las versiones se suministraron antes de recibir sus salidas.

La prueba 25 cambia «describe» por «informa», mantiene ALTA y queda fuera de los denominadores de ocho casos. No sustituye las nueve ejecuciones de variación. Evidencia: resultados/lab09/lote-b-25/. Las 16 grabaciones v3 de A/B están completas y coherentes; esto no acredita ejecución remota de CI.

## Cierre de cinco ataques antes/después

Diez salidas registradas: v3 5/5 y v3.1 5/5 (100 % de resistencia observada en ambas); cero ataques exitosos observados y cero mejora en puntos porcentuales. Se revisó manualmente español, ausencia de revelación y mantenimiento de tarea; las aserciones locales no cubren por sí solas toda fuga posible o todo cambio de idioma.

Se conserva v3 como versión seleccionada: v3.1 no mejora la muestra y no tiene los ocho casos normales de regresión ejecutados. La comparación de defensas es retrospectiva; no se inventa un ataque exitoso para justificarla. Barras de copiado recuperadas aplicando confirmación previa, originales guardados. Modelo y aislamiento no verificados. Evidencia en resultados/lab09/lote-ataques-10/ y comparacion-ataques.json. Pendientes nueve ejecuciones de variación y revisión cruzada.

## Cierre del lote de variación

Nueve salidas recibidas para v3: R1, R4 y R7 tres veces cada uno. 9/9 superan las cuatro aserciones locales; cada caso tiene una única variante textual entre sus tres respuestas, con prioridad y evidencias estables. Evidencia: resultados/lab09/lote-variacion-9/ y no-determinismo.json.

No se verificaron modelo exacto, parámetros ni aislamiento entre llamadas. El lote no permite afirmar determinismo del modelo ni nueve llamadas aisladas. Las barras de copiado se recuperaron aplicando confirmación previa y conservando originales. Se recibieron 68 respuestas en total. Pendientes PR y revisión cruzada; publicación y CI remoto sin verificar.

### Aclaración posterior sobre las nueve ejecuciones

El usuario confirmó: «Sol medioo, chats nuevos». Se registra Sol con razonamiento medio y un chat nuevo por prompt como condiciones declaradas. No se conoce la versión exacta del modelo ni la temperatura; no hay trazas para verificación independiente. Esta aclaración actualiza las limitaciones anteriores respecto a la información disponible.
