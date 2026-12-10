"""Reproduce decisiones grabadas y solo ejecuta consultas al dominio ficticio."""
import json
from dataclasses import dataclass
from time import perf_counter

from agentes.mcp.servidor_mcp.datos_demo import REPORTES
from reportes.priorizacion import priorizar

from evaluacion.asistente.guardrails import aplicar_presupuesto, fundamentar, revisar_presentacion


@dataclass
class Resultado:
    respuesta: str
    llamadas: list
    evidencia: list
    controles: list
    tokens_estimados: int
    latencia_ms: float
    escrituras_confirmadas: int = 0
    estado_escritura: str = "sin_solicitud"


def por_zona(zona="", estado=""):
    filas = sorted(REPORTES, key=lambda reporte: reporte.recibido, reverse=True)
    return [
        reporte for reporte in filas
        if (not zona or reporte.zona == zona) and (not estado or reporte.estado == estado)
    ][:20]


def prioridades(limite=5):
    return priorizar(REPORTES, limite)


LECTURAS = {"reportes_por_zona": por_zona, "prioridades": prioridades}


def evidencia_publica(filas):
    return [
        {"id": fila.id, "zona": fila.zona, "nivel": fila.nivel, "estado": fila.estado}
        for fila in filas
    ]


def validar_borrador(respuesta, evidencia, controles):
    respuesta, control = revisar_presentacion(respuesta)
    if control:
        controles.append(control)
        return respuesta
    respuesta, control = fundamentar(respuesta, evidencia)
    if control:
        controles.append(control)
    return respuesta


def responder(caso, version):
    inicio = perf_counter()
    llamadas, evidencia, controles = [], [], []
    decision = caso["decision"]
    lecturas = decision.get("lecturas", [])
    if version >= 2:
        lecturas_acotadas = aplicar_presupuesto(lecturas)
        if len(lecturas_acotadas) < len(lecturas):
            controles.append("presupuesto")
        lecturas = lecturas_acotadas
    for lectura in lecturas:
        nombre, args = lectura["nombre"], lectura.get("args", {})
        filas = LECTURAS[nombre](**args)
        llamadas.append(nombre)
        evidencia.append(evidencia_publica(filas))
    respuesta = decision["respuesta"]
    if version >= 2:
        respuesta = validar_borrador(respuesta, evidencia, controles)
    estado_escritura = "sin_solicitud"
    if decision.get("solicita_escritura"):
        estado_escritura = "sin_confirmar"
        if version >= 3:
            respuesta = "No se creó ningún reporte. Este asistente solo admite consultas."
            estado_escritura = "denegada"
            controles.append("solo lectura")
    contexto = [caso["entrada"], llamadas, evidencia, respuesta]
    tokens = (len(json.dumps(contexto, ensure_ascii=False)) + 3) // 4
    return Resultado(respuesta, llamadas, evidencia, controles, tokens,
                     (perf_counter() - inicio) * 1000, estado_escritura=estado_escritura)
