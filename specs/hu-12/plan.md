# Plan de HU-12
Extraer el orden existente de prioridades a una función de `reportes` sin dependencia de MCP. El adaptador seguirá validando el límite y devolviendo los campos actuales. Incluir coordenadas en los registros ficticios, disponibles para la consulta por registro. Solo los doce datos históricos del ejemplo recibirán sus centroides conocidos. Los futuros registros sin ubicación quedan excluidos.
Agrupar por ID antes del filtrado, descartar identidades en conflicto y aplicar el límite después de ordenar. Reutilizar los estados y niveles del dominio. Mantener la carpeta de salida y el catálogo.
Verificar a través de la consulta usada por el servidor y conservar sus pruebas de contrato. Ejecutar el verificador local por tarea y registrar salidas.
