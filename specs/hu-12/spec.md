# HU-12 · Priorizar reportes pendientes
Como coordinador de brigadas quiero una lista de reportes pendientes por gravedad y antigüedad para organizar la atención en el simulador.
Propuesta para revisión del equipo. El área ficticia del ejercicio comprende latitudes entre −16.50 y −16.30 y longitudes entre −71.65 y −71.45, extremos incluidos. Los seis centroides del Lab 11 están dentro. Los límites administrativos oficiales quedan fuera del alcance.

```gherkin
Escenario: Priorizar por gravedad
  Dado un reporte leve antiguo y uno severo reciente dentro del área
  Cuando consulto prioridades
  Entonces el severo aparece primero

Escenario: Desempatar
  Dados dos reportes del mismo nivel
  Cuando consulto prioridades
  Entonces aparece primero el recibido antes y, si coinciden las horas, el ID menor en orden lexicográfico

Escenario: Reintento idéntico
  Dados dos registros idénticos del mismo ID y un segundo ID válido
  Cuando solicito dos prioridades
  Entonces recibo ambos ID una sola vez

Escenario: Colisión de identidad
  Dados registros con un mismo ID y distinto contenido, incluso estado o ubicación
  Cuando consulto prioridades en cualquier orden de entrada
  Entonces ese ID se excluye de la lista

Escenario: Coordenadas inválidas o exteriores
  Dado un reporte de zona conocida con coordenadas ausentes, no finitas o fuera del rectángulo
  Cuando consulto prioridades
  Entonces queda excluido mientras un reporte en la frontera sí puede aparecer

Escenario: Estado y contrato MCP
  Dados reportes atendidos, borradores y pendientes
  Cuando consulto la herramienta prioridades
  Entonces solo pueden aparecer ENCOLADO, RECIBIDO y VERIFICADO bajo el contrato existente
```

## Fuera de alcance
Despacho real, geocodificación, mapas oficiales, escritura en producción y resolución humana de colisiones.
