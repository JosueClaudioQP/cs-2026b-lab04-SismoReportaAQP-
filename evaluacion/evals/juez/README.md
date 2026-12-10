# E7 · Juez y demostración de concordancia

Codex evaluó las doce respuestas de la ficha con la rúbrica y la evidencia pública. La misma sesión ayudó a construir el banco, con posible sesgo de autoevaluación. Cinco pares de versiones comparten texto y reducen la diversidad de la muestra. En F06, que sí cambia entre versiones, el juez asignó 1/5 al conteo inventado y 5/5 al resultado corregido. Los dos puntajes de 4/5 corresponden a la omisión de contexto en respuestas exactas.

## Demostración con datos simulados

Codex elaboró dos fichas sintéticas con criterios de completitud distintos. **Respuesta directa** valora si el texto cubre lo pedido. **Contexto operativo** también considera detalles respaldados que facilitan interpretar el resultado. Estos puntajes ilustran el cálculo y no provienen de participantes ni de evaluaciones independientes.

| Par sobre 12 respuestas | Acuerdo exacto | Diferencia de hasta un punto | κ cuadrática | κ al excluir J02 |
|---|---:|---:|---:|---:|
| Juez y respuesta directa | 10/12 (83,3 %) | 12/12 | 0,933 | 0,000 |
| Juez y contexto operativo | 7/12 (58,3 %) | 12/12 | 0,833 | 0,225 |
| Respuesta directa y contexto operativo | 5/12 (41,7 %) | 12/12 | 0,779 | 0,000 |

En J03 y J10, el juez pidió mayor contexto para identificar los daños y el perfil directo consideró suficientes los IDs. El perfil operativo también descontó un punto en las prioridades sin zonas, la comparación sin estados y la respuesta vacía que no nombra el filtro. Las tres fichas calificaron con 1/5 el conteo inventado de J02. Al excluirlo, desaparece gran parte de la variación de las notas y cae κ. Los acuerdos de la tabla describen esta colección construida y no permiten evaluar la fiabilidad del juez frente a personas.

```bash
python -m evaluacion.evals.juez.concordancia --simulacion
```

Ver las dos fichas y la [salida reproducida](simulacion/resultados.txt). La compuerta de CI conserva oráculos deterministas.

## Calibración con integrantes

Queda pendiente. Para medirla, cada integrante completa por separado la [ficha humana](ficha-humana.md) con la [rúbrica](rubrica.md). Registra los doce códigos y justifica los puntajes antes de intercambiarlos. Los archivos `diego.json` y `josue.json` siguen el esquema de `juez.json` y se comparan ejecutando el comando sin `--simulacion`. La clave vincula los códigos con la versión y el caso original. El programa reporta qué evaluación falta e indica si κ es indefinida por desacuerdo esperado cero.
