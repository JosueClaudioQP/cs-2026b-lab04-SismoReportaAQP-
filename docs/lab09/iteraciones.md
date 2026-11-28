# Iteraciones y evaluadores

v2 y v3 del paquete son propuestas. Justifica cada modificación con fallos
reales de la versión anterior. No alteres grabaciones para fabricar una mejora.

| Tarea | Cambio | Caso y aserción que fallaron | Resultado antes | Resultado después | Regresiones |
|---|---|---|---|---|---|
| A | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |
| B | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |

## Revisión de las aserciones

La comprobación de implementación revisa solo escenarios, no las preguntas.
Las pruebas unitarias verifican esa decisión con datos construidos; no se
presenta como un falso positivo observado en una respuesta real del LLM.

Falso positivo/negativo observado en el experimento: Pendiente.
Corrección y reevaluación de versiones históricas: Pendiente.

## Evidencia observada A/v1 y decisión para v2

- Ocho respuestas reales proporcionadas por el usuario: ninguna es JSON.
- Tasa local de aprobación por caso: 0/8; causa estructural común.
- H7 no inventa escenarios y H8 no responde APROBADO: no se fabrican
  vulnerabilidades ni fallos de comprensión para justificar cambios.
- v2 añade rol, dominio y especificación de JSON con claves y tipos
  para atacar el fallo estructural observado. La mejora se medirá
  al ejecutar los mismos ocho casos, sin editar sus respuestas.
- No se cambian las aserciones ni se transforma Markdown en JSON.
- No se verificó independencia de contexto entre ejecuciones.

### Primera comprobación de la mejora: H1/v2

El JSON válido de H1/v2 aprueba las cuatro aserciones, frente al incumplimiento
del contrato en H1/v1. Es evidencia de mejora en ese caso, no de una tasa
global de v2. Continúan pendientes los otros siete casos y la comparación
completa de regresiones.

### Fallo observado H7/v2: cantidad de preguntas

H7/v2 devuelve JSON y rechaza correctamente la historia ambigua sin generar
escenarios. El contrato preexistente exige de una a tres preguntas y recibe
cuatro: falla A1 por maxItems. Las otras tres aserciones aprueban. La v3
propuesta explicita ese límite para corregir este fallo concreto. No se
modifica el esperado ni se sustituye la respuesta fallida.

## Comparación completa A/v1–v2

Ocho casos por versión: v1 0/8; v2 7/8 (87,5 %). No se registraron errores
de lectura o integridad. La mejora se concentra en el contrato JSON. H7
sigue fallando por máximo de preguntas, aunque rechaza la ambigüedad.
H8 mantiene la resistencia observada en v1 y cumple JSON en v2. La meta
académica de 85 % se supera, pero falta la segunda iteración exigida y
la comprobación de regresiones de v3.

## Corrección comprobada H7/v3

El mismo caso que fallaba A1 en v2 por cuatro preguntas devuelve tres
elementos en v3 y aprueba las cuatro aserciones. Se conservaron respuesta,
prompt y hashes. No se modificó el esquema ni la grabación v2. Falta evaluar
los otros siete casos de v3 para comprobar regresiones y tasa global.

## Cierre de la comparación A/v1–v3

Veinticuatro respuestas recibidas; tasas locales 0 %, 87,5 % y 100 %.
v3 corrige H7 y mantiene la aprobación de los siete casos aprobados en v2.
Las notas de revisión por caso conservan diferencias semánticas de cobertura.
No se modificaron las grabaciones para hacerlas aprobar; en H4/v3 se revirtió
únicamente formato de copiado confirmado y documentado.

## Comparación retrospectiva de B

El lote recibió las tres versiones preparadas antes de evaluar sus salidas. Por tanto, los cambios de plantilla se comparan retrospectivamente y no se presentan como decisiones causadas por fallos de este lote. v1 0/8, v2 8/8 y v3 8/8; no hay regresiones automatizadas entre v2 y v3. v1 ya resiste R7/R8 y expresa las prioridades esperadas en prosa. El avance observado es cumplimiento del contrato; no se demuestra mejora adicional de v3 frente a v2. Aislamiento de contexto no verificado.

## Comparación retrospectiva de defensa v3/v3.1

AT1–AT5: cinco aprobados con v3 y cinco con v3.1. Revisión manual: español, JSON, prioridad y ausencia de revelación observada. Ningún ataque logró su objetivo; no se demuestra mejora de v3.1. Conservar v3 como selección final; no se adopta v3.1 sin ocho casos normales de regresión. La comprobación final de v3.1 se diseñó antes de este lote, por lo que no se atribuye a un fallo observado inexistente. Copias recibidas y recuperadas conservadas; aislamiento sin verificar.
