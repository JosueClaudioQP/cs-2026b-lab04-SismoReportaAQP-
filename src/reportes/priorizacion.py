"""Reglas de atención de reportes de daños del simulador de Arequipa."""
from reportes.dominio import EstadoReporte, NivelDanio

PESO = {NivelDanio.SEVERO.value: 3, NivelDanio.MODERADO.value: 2, NivelDanio.LEVE.value: 1}
PENDIENTES = {EstadoReporte.ENCOLADO.value, EstadoReporte.RECIBIDO.value, EstadoReporte.VERIFICADO.value}


def dentro_de_cobertura(reporte):
    """Rectángulo inclusivo del ejercicio HU-12 (coordenadas decimales)."""
    latitud, longitud = reporte.latitud, reporte.longitud
    return (latitud is not None and longitud is not None
            and -16.50 <= latitud <= -16.30 and -71.65 <= longitud <= -71.45)


def priorizar(reportes, limite):
    """Descarta colisiones de ID antes de seleccionar los reportes pendientes."""
    por_id = {}
    conflictos = set()
    for reporte in reportes:
        anterior = por_id.setdefault(reporte.id, reporte)
        if anterior != reporte:
            conflictos.add(reporte.id)

    candidatos = [
        r for r in por_id.values()
        if r.id not in conflictos and r.estado in PENDIENTES and dentro_de_cobertura(r)
    ]
    candidatos.sort(key=lambda r: (-PESO[r.nivel], r.recibido, r.id))
    return candidatos[:limite]
