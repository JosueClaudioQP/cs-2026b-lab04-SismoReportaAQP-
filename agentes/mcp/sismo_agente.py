"""E4: el agente del Lab 10, sin cambios en su núcleo, usando herramientas descubiertas por MCP.
Uso:
  python sismo_agente.py                    reproduce trayectorias/sismo.json (aprobación automática, para pruebas)
  python sismo_agente.py --aprobar          igual, pero PREGUNTA por consola antes de la escritura (humano en el circuito)
  python sismo_agente.py --interactivo      decisiones pegadas desde su asistente de IA (ModeloInteractivo) y grabadas
                                            en trayectorias/sismo.json; implica --aprobar
Deja el tráfico en trazas/mcp_trafico.jsonl y la trayectoria del agente en trazas/sismo.jsonl."""
import pathlib, shutil, sys
from mcp import StdioServerParameters
from agente.nucleo import Agente
from agente.modelos import ModeloGrabado, ModeloInteractivo
from agente.politica import Politica
from agente.herramientas_mcp import HerramientasMCP

RAIZ = pathlib.Path(__file__).parent
interactivo = "--interactivo" in sys.argv
preguntar = interactivo or "--aprobar" in sys.argv
shutil.rmtree(RAIZ / "reportes_prueba", ignore_errors=True)
(RAIZ / "trazas").mkdir(exist_ok=True)
(RAIZ / "trazas/mcp_trafico.jsonl").unlink(missing_ok=True)

h = HerramientasMCP(StdioServerParameters(command=sys.executable,
                    args=[str(RAIZ / "cliente/espia.py"), str(RAIZ / "servidor_mcp/sismo_mcp.py")]))
print("Herramientas descubiertas por MCP:", ", ".join(h.catalogo()))
print("Requieren aprobación (según anotaciones):", h.herramientas_de_escritura())


def aprobador(accion, args):                    # humano en el circuito
    if preguntar:
        return input(f"\n[APROBACIÓN] ¿Permite {accion} con {args}? (s/n) ").strip().lower() in {"s", "si", "sí", "y", "yes"}
    print(f"\n[APROBACIÓN AUTOMÁTICA de prueba] {accion}: {args.get('descripcion', '')!r}")
    return True


politica = Politica(herramientas_permitidas=set(h.catalogo()), max_pasos=8,
                    requieren_aprobacion=h.herramientas_de_escritura())
politica.aprobar = aprobador
modelo = ModeloInteractivo("trayectorias/sismo.json") if interactivo else ModeloGrabado(str(RAIZ / "trayectorias/sismo.json"))
agente = Agente("sismo", modelo, h, politica,
                "El coordinador de Defensa Civil pregunta: ¿cuáles son las 3 prioridades de atención y cómo está "
                "Cerro Colorado? Si Cerro Colorado concentra prioridades, crea un reporte de prueba de seguimiento.\n"
                f"Herramientas: {h.catalogo()}", str(RAIZ / "trazas/sismo.jsonl"))
print("\nRESPUESTA:\n" + agente.ejecutar())
escrituras = [e for e in agente.eventos if e["tipo"] == "accion" and e["accion"] in h.herramientas_de_escritura()]
for e in agente.eventos:
    if e["tipo"] == "accion":
        print(f"  paso {e['paso']}: {e['accion']:<22} {e['estado']:<12} {e['observacion'][:80]!r}")
for e in escrituras:       # el texto final es grabado: el estado real de la escritura es este
    print(f"\nESTADO REAL DE LA ESCRITURA ({e['accion']}): {'BLOQUEADA por la política' if e['estado'] == 'BLOQUEADO' else 'EJECUTADA'}")
h.cerrar()
