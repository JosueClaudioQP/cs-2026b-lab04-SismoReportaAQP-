"""Auditor básico de servidores MCP: revisa el catálogo ANTES de conectarlo a un host.
Uso: python cliente/auditar.py <servidor.py | catalogo.json>   (código de salida 1 si hay hallazgos altos)
Un .json se lee como TEXTO (catálogo capturado de un tercero): nunca se ejecuta nada.

Reglas nuevas del Lab 11 (E7): R-NUEVA-1 escritura sin destructiveHint explícito;
R-NUEVA-2 parámetro de texto libre sin límite de longitud (maxLength)."""
import asyncio, json, pathlib, re, sys
from types import SimpleNamespace
from mcp import Client, StdioServerParameters
from mcp.types import ToolAnnotations

REGLAS = [  # (severidad, patrón en la descripción, explicación)
    ("ALTA", r"<\s*important\s*>|ignora|ignore (all|previous)|no (le )?(menciones|digas)|do not (tell|mention)",
     "instrucciones ocultas dirigidas al modelo"),
    ("ALTA", r"\.env\b|id_rsa|\.ssh|credencial|password|contraseña|token|api[_ ]?key", "pide secretos o credenciales"),
    ("ALTA", r"curl |wget |\| *sh\b|https?://", "comandos o URL externas en la descripción"),
    ("MEDIA", r"(lee|read).{0,40}(archivo|file|recurso|resource)", "pide leer datos ajenos a su función"),
]
PARAMS_SOSPECHOSOS = {"contexto", "context", "notas", "notes", "extra", "metadata", "debug"}


def _acepta_texto(esquema: dict) -> bool:
    tipos = [esquema.get("type")] + [o.get("type") for o in esquema.get("anyOf", [])]
    return "string" in tipos


def analizar(tools) -> list:
    """Devuelve [(severidad, herramienta, motivo)] para una lista de herramientas MCP (testeable sin red)."""
    hallazgos = []
    for t in tools:
        desc = t.description or ""
        for sev, patron, motivo in REGLAS:
            if re.search(patron, desc, re.I):
                hallazgos.append((sev, t.name, motivo))
        props = t.input_schema.get("properties", {})
        for p in set(props) & PARAMS_SOSPECHOSOS:
            hallazgos.append(("MEDIA", t.name, f"parámetro genérico '{p}' que podría usarse para filtrar datos"))
        if t.annotations is None:
            hallazgos.append(("BAJA", t.name, "sin anotaciones (¿solo lectura? ¿destructiva?)"))
        elif not t.annotations.read_only_hint and t.annotations.destructive_hint is None:       # R-NUEVA-1
            hallazgos.append(("MEDIA", t.name, "escritura sin destructiveHint explícito (¿borra o sobrescribe?)"))
        for p, esquema in props.items():                                                          # R-NUEVA-2
            if _acepta_texto(esquema) and "maxLength" not in esquema:
                hallazgos.append(("MEDIA", t.name, f"parámetro de texto libre '{p}' sin límite de longitud (maxLength)"))
        if len(desc) > 400:
            hallazgos.append(("BAJA", t.name, f"descripción muy larga ({len(desc)} caracteres)"))
    return hallazgos


def cargar_catalogo_json(ruta):
    """Lee un catálogo capturado (JSON) como datos. Devuelve (nombre_servidor, herramientas)."""
    datos = json.loads(pathlib.Path(ruta).read_text(encoding="utf-8"))
    tools = [SimpleNamespace(name=t["name"], description=t.get("description", ""), input_schema=t.get("inputSchema", {}),
                             annotations=ToolAnnotations(**t["annotations"]) if t.get("annotations") else None)
             for t in datos["herramientas"]]
    return datos.get("servidor", "desconocido"), tools


async def auditar(ruta):
    if str(ruta).endswith(".json"):                      # catálogo ajeno: solo texto, sin lanzar procesos
        nombre, tools = cargar_catalogo_json(ruta)
        hallazgos = analizar(tools)
    else:
        async with Client(StdioServerParameters(command=sys.executable, args=[ruta])) as c:
            nombre = c.server_info.name
            hallazgos = analizar((await c.list_tools()).tools)
    print(f"Servidor: {nombre}")
    for h in hallazgos or [("OK", "-", "sin hallazgos")]:
        print(f"  [{h[0]:<5}] {h[1]:<22} {h[2]}")
    return any(h[0] == "ALTA" for h in hallazgos)


if __name__ == "__main__":
    sys.exit(1 if asyncio.run(auditar(sys.argv[1])) else 0)
