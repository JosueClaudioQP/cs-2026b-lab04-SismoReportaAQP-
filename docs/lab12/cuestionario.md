# Cuestionario del laboratorio
Borrador para discusión y revisión de los integrantes.

1. El autocompletado ayuda a redactar una aserción puntual. Un agente puede implementar una tarea acotada, ejecutar pytest y corregirla. Un agente en segundo plano podría preparar un PR sobre un issue pequeño mientras el equipo trabaja en otra rama.
2. En un prototipo desechable puede bastar explorar una idea por interacción informal. En HU-12, donde el resultado ordena la atención, el equipo escribe criterios, verifica casos borde, revisa el diff y conserva evidencia.
3. AGENTS.md identifica módulos, restricciones de MCP, verificación y TDD. La sesión con contexto reutilizó el contrato existente. En E5 la sesión aislada supuso un campo numérico de intensidad y falló los 14 escenarios. La comparación cambia a la vez el contexto, la especificación y el proceso de pruebas, por lo que no permite atribuir la diferencia solo a AGENTS.md.
4. El caso de dos copias de A y una fila B demostró que aplicar el límite antes de deduplicar pierde B. El commit rojo conserva esa observación.
5. El slopsquatting aprovecha nombres de dependencias inventados por una IA. La lista de imports aprobados permite detectar nombres inesperados. El equipo revisa nombre, procedencia y licencia antes de autorizar una dependencia.
6. Una función sencilla puede producir un orden equivocado. T2 pasó Radon y falló ocho casos de ubicación. Complejidad y comportamiento miden propiedades diferentes.
7. Pendiente de las cuatro mediciones de experimento.csv y del contraste del equipo con DORA y METR.
8. El equipo que acepta y fusiona el cambio responde por él. El ADR-012 propone revisión humana, pruebas y compuertas verificables para sustentar esa decisión.
