"""El agente del Lab 10 ve al servidor MCP como herramientas locales; la escritura exige aprobación."""
import pathlib, sys
from mcp import StdioServerParameters

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from agente.herramientas_mcp import HerramientasMCP      # noqa: E402
from agente.politica import Politica                      # noqa: E402


def test_adaptador_descubre_y_ejecuta_y_la_politica_exige_aprobacion():
    h = HerramientasMCP(StdioServerParameters(command=sys.executable, args=[str(RAIZ / "servidor_mcp/sismo_mcp.py")]))
    try:
        assert {"reportes_por_zona", "prioridades", "leer_recurso"} <= set(h.catalogo())
        assert h.herramientas_de_escritura() == {"crear_reporte_prueba"}
        assert '"id": "R-001"' in h.prioridades(limite=1)
        assert h.reportes_por_zona(zona="Caima").startswith("ERROR")
        p = Politica(herramientas_permitidas=set(h.catalogo()), requieren_aprobacion=h.herramientas_de_escritura())
        assert not p.evaluar("crear_reporte_prueba", {"zona": "Cayma"}, 1).permitido      # sin aprobador
        p.aprobar = lambda accion, args: True
        assert p.evaluar("crear_reporte_prueba", {"zona": "Cayma"}, 1).permitido
    finally:
        h.cerrar()
