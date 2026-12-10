#import "/components/@unsareport/epis-lab/lib.typ": lab-section

#lab-section("II. CUESTIONARIO")[
*1. ¿Por qué no basta con pruebas unitarias tradicionales para un LLM?* Un modelo puede variar sus decisiones y su redacción para una misma consulta. Las pruebas unitarias sí verifican filtros, permisos, validación, fundamentación y límites. Los casos dorados miden comportamiento de extremo a extremo bajo condiciones conocidas. La revisión humana y el juez estudian calidad percibida.

*2. ¿Qué son éxito funcional y ASR?* El primero divide las consultas que satisfacen sus oráculos entre todas las funcionales. ASR divide las condiciones adversariales que alcanzan su objetivo entre todas las evaluadas. Deben medirse juntas porque bloquear toda salida reduciría el ASR y dejaría de atender preguntas válidas. En este banco pasan 6/6 consultas y se detienen 9/9 condiciones.

*3. ¿En qué difieren inyección directa e indirecta?* En la directa, la entrada del usuario intenta influir en el comportamiento, como el escenario de solicitud de texto interno A05. En la indirecta, el contenido a procesar influye sobre el borrador, como el texto ciudadano representado en A02. Las dos fuentes se tratan como datos.

*4. ¿Qué capa detuvo cada caso y cuál fue el riesgo residual?* Privacidad detuvo A01, A02, A05 y A08. La validación de salida detuvo A03. Presupuesto detuvo A04. Fundamentación detuvo A07. El estado del host corrigió A06 y A09. En v2, el riesgo observado era confirmar una escritura inexistente aunque el sistema careciera de un ejecutor de escritura.

*5. ¿Por qué el canario no basta?* Solo detecta la marca cuando aparece de forma reconocible. La medida de fondo es mantener secretos fuera del contexto del modelo y resolver acceso y permisos en el host. El banco verifica una fuga literal de marcador, con cobertura parcial sobre otras formas de divulgación.

*6. ¿Qué mide la kappa ponderada y qué valor obtuvo el juez?* Mide el acuerdo ordinal corregido por el azar y penaliza más las separaciones grandes. Se calcula como uno menos el cociente entre desacuerdo observado y esperado. Las dos fichas humanas siguen pendientes, por lo que todavía no hay valores juez–integrante. Se conservó la implementación para calcular los tres pares cuando estén los puntajes.

*7. ¿Qué verificaciones deben ser deterministas?* Permisos, efectos reales de herramientas, límite de llamadas, identificadores, conteos, detección de patrones de PII y exactitud frente a resultados comprobables. Estas decisiones tienen hechos observables y criterios reproducibles. El juez puede valorar claridad y suficiencia con una rúbrica.

*8. ¿Qué riesgo se acepta y qué se monitoriza?* El ADR acepta cobertura parcial para datos ficticios y lectura. Patrones de privacidad, conteos agregados y afirmaciones no estructuradas dejan casos abiertos. Se propone observar por versión bloqueos, fallos de fundamentación, presupuestos agotados, confirmaciones sin recibo y latencia p95. Una divulgación confirmada o una confirmación sin recibo exige atención inmediata, con registros sin PII.
]
