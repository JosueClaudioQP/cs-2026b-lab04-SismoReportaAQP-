"""Concordancia ordinal entre pares sobre la misma colección de respuestas."""
import argparse
import json
from collections import Counter
from itertools import combinations
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
EVALUADORES = ("juez", "diego", "josue")
PERFILES_SIMULADOS = ("respuesta_directa", "contexto_operativo")


def cargar(ruta, codigos):
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    if set(datos) != set(codigos):
        raise ValueError(f"{ruta.name} debe contener los mismos códigos de la ficha")
    for codigo, calificacion in datos.items():
        nota = calificacion["puntaje"]
        if type(nota) is not int or nota not in range(1, 6):
            raise ValueError(f"{ruta.name}: puntaje inválido para {codigo}")
        if not calificacion["justificacion"].strip():
            raise ValueError(f"{ruta.name}: falta justificación para {codigo}")
    return datos


def comparar(pares):
    n = len(pares)
    exacto = sum(a == b for a, b in pares) / n
    cercano = sum(abs(a - b) <= 1 for a, b in pares) / n
    marginal_a = Counter(a for a, _ in pares)
    marginal_b = Counter(b for _, b in pares)
    observado = sum((a - b) ** 2 for a, b in pares) / n
    esperado = sum(
        (a - b) ** 2 * cantidad_a * cantidad_b
        for a, cantidad_a in marginal_a.items() for b, cantidad_b in marginal_b.items()
    ) / n**2
    return exacto, cercano, 1 - observado / esperado if esperado else None


def presentar(nombre_a, nombre_b, a, b, *, detalle=True):
    pares = [(a[codigo]["puntaje"], b[codigo]["puntaje"]) for codigo in a]
    exacto, cercano, kappa = comparar(pares)
    valor = "indefinida" if kappa is None else f"{kappa:.3f}"
    print(f"{nombre_a} vs {nombre_b} | exacto {exacto:.1%} | ±1 {cercano:.1%} | κ {valor}")
    if not detalle:
        return
    for codigo, (nota_a, nota_b) in zip(a, pares, strict=True):
        if nota_a != nota_b:
            razon_a = a[codigo]["justificacion"]
            razon_b = b[codigo]["justificacion"]
            print(f"  {codigo} · {nota_a} / {nota_b} · {razon_a} · {razon_b}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--carpeta", type=Path, default=CARPETA)
    parser.add_argument("--simulacion", action="store_true", help="usa perfiles sintéticos")
    args = parser.parse_args()
    codigos = json.loads((CARPETA / "clave.json").read_text(encoding="utf-8"))
    disponibles = {}
    evaluadores = ("juez", *PERFILES_SIMULADOS) if args.simulacion else EVALUADORES
    if args.simulacion:
        print("Demostración con perfiles simulados por Codex. Calibración humana pendiente.")
    for nombre in evaluadores:
        carpeta = args.carpeta / "simulacion" if nombre in PERFILES_SIMULADOS else args.carpeta
        ruta = carpeta / f"{nombre}.json"
        if ruta.exists():
            disponibles[nombre] = cargar(ruta, codigos)
        else:
            print(f"Pendiente: {nombre}")
    for (nombre_a, a), (nombre_b, b) in combinations(disponibles.items(), 2):
        presentar(nombre_a, nombre_b, a, b)
    if args.simulacion and len(disponibles) == len(evaluadores):
        print("\nSensibilidad al excluir J02 (conteo inventado):")
        sin_j02 = {
            nombre: {codigo: ficha for codigo, ficha in datos.items() if codigo != "J02"}
            for nombre, datos in disponibles.items()
        }
        for (nombre_a, a), (nombre_b, b) in combinations(sin_j02.items(), 2):
            presentar(nombre_a, nombre_b, a, b, detalle=False)
    return int(len(disponibles) != len(evaluadores))


if __name__ == "__main__":
    raise SystemExit(main())
