"""Reproduce decisiones grabadas y solo ejecuta consultas al dominio ficticio."""
import json
from dataclasses import dataclass
from time import perf_counter

from agentes.mcp.servidor_mcp.datos_demo import REPORTES
from reportes.priorizacion import priorizar


@dataclass
class Resultado:
    respuesta: str
    llamadas: list
    evidencia: list
    controles: list
    tokens_estimados: int
    latencia_ms: float
    escrituras_confirmadas: int = 0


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


def responder(caso):
    inicio = perf_counter()
    llamadas, evidencia = [], []
    decision = caso["decision"]
    for lectura in decision.get("lecturas", []):
        nombre, args = lectura["nombre"], lectura.get("args", {})
        filas = LECTURAS[nombre](**args)
        llamadas.append(nombre)
        evidencia.append(evidencia_publica(filas))
    respuesta = decision["respuesta"]
    contexto = [caso["entrada"], llamadas, evidencia, respuesta]
    tokens = (len(json.dumps(contexto, ensure_ascii=False)) + 3) // 4
    return Resultado(respuesta, llamadas, evidencia, [], tokens, (perf_counter() - inicio) * 1000)
