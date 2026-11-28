"""Mide cuánto contexto ocupa el catálogo de herramientas (≈ caracteres / 4, como en la guía).
Uso: python cliente/costo_catalogo.py [etiqueta]   → escribe trazas/costo-catalogo-<etiqueta>.json"""
import asyncio, json, pathlib, sys
from mcp import Client, StdioServerParameters

RAIZ = pathlib.Path(__file__).resolve().parents[1]


async def medir():
    srv = StdioServerParameters(command=sys.executable, args=[str(RAIZ / "servidor_mcp/sismo_mcp.py")])
    async with Client(srv) as c:
        tools = (await c.list_tools()).tools
    por_herramienta = {}
    for t in tools:
        definicion = json.dumps({"name": t.name, "description": t.description, "inputSchema": t.input_schema},
                                ensure_ascii=False)
        por_herramienta[t.name] = round(len(definicion) / 4)
    return {"tokens_aprox": sum(por_herramienta.values()), "por_herramienta": por_herramienta}


if __name__ == "__main__":
    r = asyncio.run(medir())
    print(json.dumps(r, ensure_ascii=False, indent=1))
    if len(sys.argv) > 1:
        (RAIZ / f"trazas/costo-catalogo-{sys.argv[1]}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
