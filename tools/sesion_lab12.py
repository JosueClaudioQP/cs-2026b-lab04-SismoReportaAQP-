"""Cronometra una sesión de E6 y conserva la medición del primer intento."""
import json
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ASIGNACIONES = {
    "Josue": {"A": "con IA", "B": "sin IA"},
    "Diego": {"A": "sin IA", "B": "con IA"},
}


def elegir(mensaje, opciones):
    claves = {s.lower(): s for s in opciones}
    while True:
        valor = input(f"{mensaje} ({' / '.join(opciones)}): ").strip().lower()
        if valor in claves:
            return claves[valor]


def preparar(carpeta, campo):
    carpeta.mkdir(parents=True)
    (carpeta / "solucion.py").write_text(
        'def agrupar(reportes):\n    """Devuelve los conteos solicitados."""\n    raise NotImplementedError\n',
        encoding="utf-8",
    )
    (carpeta / "test_conteo.py").write_text(
        'from solucion import agrupar\n\n'
        'def test_vacio():\n    assert agrupar([]) == {}\n\n'
        f'def test_grupos():\n    filas = [{{"{campo}": x}} for x in ("X", "X", "Y")]\n'
        '    assert agrupar(filas) == {"X": 2, "Y": 1}\n', encoding="utf-8",
    )


def main():
    nombre = elegir("Tu nombre", ASIGNACIONES)
    tarea = elegir("Tarea", ("A", "B"))
    modalidad = ASIGNACIONES[nombre][tarea]
    carpeta = RAIZ / "sesiones-lab12" / f"{nombre}-{tarea}"
    inicio = carpeta / "inicio.txt"
    resultado = carpeta / "sesion.json"
    campo = {"A": "zona", "B": "nivel"}[tarea]
    if resultado.exists():
        print("Sesión terminada. Comparte", resultado)
        return
    print(f"Modalidad: {modalidad}. Si es sin IA, desactiva las sugerencias de IA del editor.")
    if not inicio.exists():
        input("Pulsa Enter cuando puedas trabajar sin interrupciones. Aquí empieza el cronómetro.")
        preparar(carpeta, campo)
        inicio.write_text(str(time.time()), encoding="utf-8")
    print(f"Edita {carpeta / 'solucion.py'}")
    print(f"Recibirás una lista de diccionarios. Devuelve un diccionario con la cantidad de reportes por {campo}.")
    print("La lista vacía devuelve {}. Si una categoría aparece dos veces, su conteo debe ser 2.")
    print("Puedes abrir test_conteo.py para ver los ejemplos. El cronómetro sigue activo.")

    intento = 1
    while (carpeta / f"intento-{intento}.json").exists():
        intento += 1
    while True:
        input("Guarda tu solución y pulsa Enter para evaluarla.")
        evidencia = carpeta / f"intento-{intento}.json"
        corrida = subprocess.run([sys.executable, str(RAIZ / "calidad/verificar.py"),
                                  "--archivo", str(carpeta / "solucion.py"),
                                  "--pruebas", str(carpeta / "test_conteo.py"),
                                  "--salida", str(evidencia)], cwd=RAIZ)
        if not evidencia.exists():
            evidencia.write_text("null\n", encoding="utf-8")
        if corrida.returncode == 0 or elegir("¿Terminar con este resultado?", ("si", "no")) == "si":
            break
        intento += 1
    minutos = round((time.time() - float(inicio.read_text(encoding="utf-8"))) / 60, 2)
    primero = json.loads((carpeta / "intento-1.json").read_text(encoding="utf-8"))
    consultas = input("¿Cuántas consultas hiciste a la IA? ") if modalidad == "con IA" else "0"
    comprende = elegir("¿Puedes explicar todo tu código?", ("si", "no"))
    datos = dict(integrante=nombre, tarea=f"T-{tarea}", modalidad=modalidad, minutos=minutos,
                 iteraciones_ia=consultas, comprende_todo=comprende,
                 compuertas_aprobadas_primer_intento=sum(v[0] for v in primero.values()) if primero else None,
                 compuertas_totales=len(primero) if primero else None)
    resultado.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Comparte este archivo y el número de defectos que encuentre tu compañero:", resultado)


if __name__ == "__main__":
    main()
