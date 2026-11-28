"""Proveedor promptfoo: reproduce archivos; no genera respuestas."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lab09_core import leer_grabacion, carpeta, render

def call_api(prompt, options, context):
    try:
        v = context['vars']
        # Identificar por el prompt completo también admite una línea base
        # sin cabecera VERSION, como la que realmente ejecutó el usuario.
        versiones = []
        for plantilla in carpeta(v['tarea']).glob('v*.txt'):
            if not re.fullmatch(r'v\d+(?:\.\d+)*', plantilla.stem):
                continue
            original = render(v['tarea'], plantilla.stem, v)
            # El lector de plantillas de promptfoo omite el LF final.
            if prompt == original or original == prompt + '\n':
                versiones.append(plantilla.stem)
        if len(versiones) != 1:
            raise ValueError('El prompt no coincide con una única plantilla versionada')
        return {'output': leer_grabacion(v['tarea'], versiones[0], v)}
    except (OSError, ValueError, KeyError) as exc:
        return {'error': f'Grabación no disponible o inválida: {exc}'}
