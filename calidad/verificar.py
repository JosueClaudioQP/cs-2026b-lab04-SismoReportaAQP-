"""Evalúa el archivo seleccionado y ejecuta sus escenarios a través de pytest."""
import argparse
import ast
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def ejecutar(*args, env=None):
    return subprocess.run(
        [sys.executable, "-m", *args], cwd=RAIZ, env=env,
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )


def comprobar(archivo, pruebas):
    fuente = archivo.read_text(encoding="utf-8")
    permitidas = (RAIZ / "calidad/dependencias_aprobadas.txt").read_text(encoding="utf-8").splitlines()
    imports = set()
    for nodo in ast.walk(ast.parse(fuente)):
        if isinstance(nodo, ast.Import):
            imports.update(alias.name.split(".")[0] for alias in nodo.names)
        if isinstance(nodo, ast.ImportFrom) and not nodo.level:
            imports.add(nodo.module.split(".")[0])
    extras = sorted(imports.difference(permitidas))
    resultados = {"Dependencias": (not extras, ", ".join(extras) or "aprobadas")}
    with tempfile.TemporaryDirectory() as carpeta:
        env = {**os.environ, "COVERAGE_FILE": str(Path(carpeta) / ".coverage"), "PYTHONUTF8": "1"}
        destino = Path(carpeta) / "cov.json"
        corrida = ejecutar("coverage", "run", "--branch", "--include", archivo.relative_to(RAIZ).as_posix(),
                           "-m", "pytest", "-q", *pruebas, env=env)
        resultados["Pruebas"] = (corrida.returncode == 0, (corrida.stdout or corrida.stderr).strip()[-800:])
        informe = ejecutar("coverage", "json", "-o", str(destino), env=env)
        resumen = {}
        if informe.returncode == 0:
            datos = json.loads(destino.read_text(encoding="utf-8"))
            resumen = next((v["summary"] for k, v in datos["files"].items() if (RAIZ / k).resolve() == archivo), {})
        for nombre, total, cubiertas in [("Líneas", "num_statements", "covered_lines"),
                                         ("Ramas", "num_branches", "covered_branches")]:
            n = resumen.get(total, 0)
            k = resumen.get(cubiertas, 0)
            ok = bool(resumen) and (k / n >= .85 if n else nombre == "Ramas")
            resultados[nombre] = (ok, f"{k}/{n}; mínimo 85 %" if resumen else "sin medición")
    for nombre, args in [("Ruff", ["ruff", "check"]), ("Bandit", ["bandit", "-q"])]:
        proceso = ejecutar(*args, str(archivo))
        resultados[nombre] = (proceso.returncode == 0, (proceso.stdout or proceso.stderr).strip()[-750:] or "OK")
    radon = ejecutar("radon", "cc", "-j", str(archivo))
    bloques = next(iter(json.loads(radon.stdout).values()), []) if radon.returncode == 0 else []
    if isinstance(bloques, list):
        peor = max((b["rank"] for b in bloques), default="A")
        resultados["Radon"] = (radon.returncode == 0 and peor in "AB", peor if radon.returncode == 0 else radon.stderr)
    else:
        resultados["Radon"] = (False, str(bloques))
    patron = r"(?:sk-[\w-]{16,}|AKIA[0-9A-Z]{16}|(?:api[_-]?key|password)\s*=\s*['\"][^'\"]+)"
    hallazgos = len(re.findall(patron, fuente, re.I))
    resultados["Secretos"] = (hallazgos == 0, f"{hallazgos} coincidencias")
    return resultados


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archivo", default="src/reportes/priorizacion.py")
    parser.add_argument("--pruebas", nargs="+", default=["tests/test_priorizacion.py"])
    parser.add_argument("--salida", type=Path)
    args = parser.parse_args()
    resultados = comprobar((RAIZ / args.archivo).resolve(), args.pruebas)
    for nombre, (ok, detalle) in resultados.items():
        print(f"[{'PASA' if ok else 'FALLA'}] {nombre}: {detalle}")
    if args.salida:
        args.salida.write_text(json.dumps(resultados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return int(not all(ok for ok, _ in resultados.values()))


if __name__ == "__main__":
    sys.exit(main())
