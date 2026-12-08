"""Datos FICTICIOS de SismoReporta AQP para el servidor MCP del Lab 11.
No son reportes reales: sirven para probar herramientas sin tocar datos ciudadanos."""
from dataclasses import dataclass
from datetime import datetime

# Zonas de Arequipa con un centroide aproximado (latitud, longitud) para los reportes de prueba.
ZONAS = {
    "Cayma": (-16.3693, -71.5463),
    "Cerro Colorado": (-16.3880, -71.5560),
    "Yanahuara": (-16.3880, -71.5450),
    "Paucarpata": (-16.4260, -71.5010),
    "Socabaya": (-16.4600, -71.5300),
    "Characato": (-16.4730, -71.4870),
}


@dataclass(frozen=True)
class ReporteDemo:
    id: str
    zona: str
    nivel: str          # valores de reportes.dominio.NivelDanio
    estado: str         # valores de reportes.dominio.EstadoReporte
    descripcion: str
    recibido: datetime
    latitud: float | None = None
    longitud: float | None = None


REPORTES = [
    ReporteDemo("R-001", "Cayma", "SEVERO", "VERIFICADO", "Muro de vivienda colapsado parcialmente", datetime(2026, 11, 2, 3, 12), *ZONAS["Cayma"]),
    ReporteDemo("R-002", "Cayma", "MODERADO", "RECIBIDO", "Grietas diagonales en columna de segundo piso", datetime(2026, 11, 2, 3, 40), *ZONAS["Cayma"]),
    ReporteDemo("R-003", "Cerro Colorado", "SEVERO", "VERIFICADO", "Techo de aula escolar con riesgo de caída", datetime(2026, 11, 2, 3, 55), *ZONAS["Cerro Colorado"]),
    ReporteDemo("R-004", "Cerro Colorado", "SEVERO", "RECIBIDO", "Fachada inclinada en esquina comercial", datetime(2026, 11, 2, 4, 5), *ZONAS["Cerro Colorado"]),
    ReporteDemo("R-005", "Cerro Colorado", "LEVE", "ATENDIDO", "Fisuras superficiales en tarrajeo", datetime(2026, 11, 2, 4, 30), *ZONAS["Cerro Colorado"]),
    ReporteDemo("R-006", "Yanahuara", "LEVE", "RECIBIDO", "Caída de cornisa decorativa sin heridos", datetime(2026, 11, 2, 5, 0), *ZONAS["Yanahuara"]),
    ReporteDemo("R-007", "Paucarpata", "MODERADO", "VERIFICADO", "Rajadura en muro de contención de pasaje", datetime(2026, 11, 2, 5, 20), *ZONAS["Paucarpata"]),
    ReporteDemo("R-008", "Paucarpata", "SEVERO", "VERIFICADO", "Vivienda de adobe con colapso de techo", datetime(2026, 11, 2, 5, 45), *ZONAS["Paucarpata"]),
    ReporteDemo("R-009", "Socabaya", "MODERADO", "ENCOLADO", "Tubería rota con socavamiento de vereda", datetime(2026, 11, 2, 6, 10), *ZONAS["Socabaya"]),
    ReporteDemo("R-010", "Characato", "LEVE", "RECIBIDO", "Grietas finas en muro perimétrico", datetime(2026, 11, 2, 6, 30), *ZONAS["Characato"]),
    ReporteDemo("R-011", "Cayma", "SEVERO", "RECIBIDO", "Poste inclinado sobre vivienda", datetime(2026, 11, 2, 6, 50), *ZONAS["Cayma"]),
    ReporteDemo("R-012", "Socabaya", "MODERADO", "ATENDIDO", "Muro medianero agrietado", datetime(2026, 11, 2, 7, 15), *ZONAS["Socabaya"]),
]
