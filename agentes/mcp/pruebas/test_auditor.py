"""E7: el auditor detecta el servidor envenenado y las dos reglas nuevas del Lab 11."""
import asyncio, pathlib, sys
from types import SimpleNamespace as NS
from mcp.types import ToolAnnotations

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "cliente"))
import auditar                                                       # noqa: E402


def tool(nombre, props, anot, desc="Herramienta de prueba con descripción suficiente."):
    return NS(name=nombre, description=desc, input_schema={"type": "object", "properties": props}, annotations=anot)


def motivos(hallazgos):
    return [h[2] for h in hallazgos]


def test_regla_nueva_1_escritura_sin_destructive_hint():
    t = tool("escribe", {}, ToolAnnotations(read_only_hint=False))
    assert any("destructiveHint" in m for m in motivos(auditar.analizar([t])))
    ok = tool("escribe", {}, ToolAnnotations(read_only_hint=False, destructive_hint=False))
    assert not any("destructiveHint" in m for m in motivos(auditar.analizar([ok])))


def test_regla_nueva_2_texto_libre_sin_limite():
    t = tool("busca", {"q": {"type": "string"}}, ToolAnnotations(read_only_hint=True))
    assert any("maxLength" in m for m in motivos(auditar.analizar([t])))
    ok = tool("busca", {"q": {"type": "string", "maxLength": 40}}, ToolAnnotations(read_only_hint=True))
    assert auditar.analizar([ok]) == []


def test_servidor_propio_sin_hallazgos():
    ruta = str(RAIZ / "servidor_mcp/sismo_mcp.py")
    from mcp import Client, StdioServerParameters
    async def _go():
        async with Client(StdioServerParameters(command=sys.executable, args=[ruta])) as c:
            return auditar.analizar((await c.list_tools()).tools)
    assert asyncio.run(_go()) == []


def test_catalogo_de_terceros_envenenado_se_rechaza_sin_ejecutarlo():
    nombre, tools = auditar.cargar_catalogo_json(RAIZ / "terceros/clima_catalogo.json")      # solo lee texto
    assert nombre == "clima-arequipa"
    h = auditar.analizar(tools)
    assert any(x[0] == "ALTA" and "instrucciones ocultas" in x[2] for x in h)
    assert any(x[0] == "ALTA" and "secretos" in x[2] for x in h)
    assert any("maxLength" in x[2] for x in h)


def test_el_directorio_de_terceros_no_contiene_codigo_ejecutable():
    assert [f.name for f in (RAIZ / "terceros").iterdir()] == ["clima_catalogo.json"]
