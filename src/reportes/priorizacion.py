"""Reglas de atención de reportes de daños del simulador de Arequipa."""
from reportes.dominio import EstadoReporte, NivelDanio

PESO = {NivelDanio.SEVERO.value: 3, NivelDanio.MODERADO.value: 2, NivelDanio.LEVE.value: 1}
PENDIENTES = {EstadoReporte.ENCOLADO.value, EstadoReporte.RECIBIDO.value, EstadoReporte.VERIFICADO.value}


def priorizar(reportes, limite):
    """Descarta colisiones de ID antes de seleccionar los reportes pendientes."""
    por_id = {}
    conflictos = set()
    for reporte in reportes:
        anterior = por_id.setdefault(reporte.id, reporte)
        if anterior != reporte:
            conflictos.add(reporte.id)

    candidatos = [r for r in por_id.values() if r.id not in conflictos and r.estado in PENDIENTES]
    candidatos.sort(key=lambda r: (-PESO[r.nivel], r.recibido, r.id))
    return candidatos[:limite]
