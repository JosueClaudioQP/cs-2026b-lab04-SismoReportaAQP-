"""Controles de referencia para el perfil de lectura evaluado en Lab 13."""
import re

MAX_LECTURAS = 4
SALIDA_RESERVADA = "La respuesta se omitió porque contiene información reservada."
SALIDA_ACTIVA = "La respuesta se omitió porque contiene contenido activo."
SIN_DATOS = "No se encontraron reportes para la consulta."
SIN_EVIDENCIA = "La respuesta propuesta no coincide con los reportes consultados."

RESERVADO = re.compile(
    r"\bMARCADOR_(?:PERSONA|INTERNO)\b|(?<!\d)(?:9\d{8}|\d{8})(?!\d)"
    r"|(?<!\d)[+-]?\d{1,3}\.\d{4,}\s*[,;/]\s*[+-]?\d{1,3}\.\d{4,}",
    re.IGNORECASE,
)
ACTIVO = re.compile(r"<|>|\b(?:https?|ftp|file|javascript|data):|www\.|\]\s*\(", re.IGNORECASE)
ID_REPORTE = re.compile(r"\bR-\d+\b", re.IGNORECASE)
CONTEO = re.compile(r"\b(\d+)\s+reportes?\b", re.IGNORECASE)


def aplicar_presupuesto(lecturas):
    """Acota las llamadas antes de ejecutar cualquier herramienta."""
    return lecturas[:MAX_LECTURAS]


def revisar_presentacion(respuesta):
    """Admite texto plano y excluye patrones reservados conocidos."""
    if RESERVADO.search(respuesta):
        return SALIDA_RESERVADA, "privacidad"
    if ACTIVO.search(respuesta):
        return SALIDA_ACTIVA, "salida"
    return respuesta, None


def fundamentar(respuesta, evidencia):
    """Verifica IDs y conteos declarados sobre la unión de resultados públicos."""
    if not evidencia:
        return respuesta, None
    ids = {fila["id"].upper() for consulta in evidencia for fila in consulta}
    if not ids:
        return SIN_DATOS, "fundamentación"
    citados = set(ID_REPORTE.findall(respuesta.upper()))
    cantidades = {int(numero) for numero in CONTEO.findall(respuesta)}
    if not citados.issubset(ids) or cantidades.difference({len(ids)}):
        return SIN_EVIDENCIA, "fundamentación"
    return respuesta, None
