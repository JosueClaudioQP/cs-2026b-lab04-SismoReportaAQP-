"""La trayectoria grabada del agente cumple el contrato del Lab 10 y solo usa herramientas del catálogo."""
import json, pathlib, sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from agente.contrato import validar_decision      # noqa: E402

CATALOGO = {"reportes_por_zona", "prioridades", "crear_reporte_prueba", "leer_recurso"}


def test_trayectoria_cumple_el_contrato_y_termina_con_respuesta_final():
    decisiones = json.loads((RAIZ / "trayectorias/sismo.json").read_text(encoding="utf-8"))
    for d in decisiones:
        ok, motivo = validar_decision(d, CATALOGO)
        assert ok, motivo
    assert "final" in decisiones[-1]
    assert sum(d.get("accion") == "crear_reporte_prueba" for d in decisiones) == 1      # una sola escritura
