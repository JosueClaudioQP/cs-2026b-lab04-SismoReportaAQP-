"""Demostración con una grabación real registrada; no genera fixtures."""
import argparse
import sys
from pathlib import Path

raiz = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(raiz / 'src'), str(raiz / 'prompts')]
from lab09_core import casos, render, leer_grabacion
from reportes.generador_prompts_lab09 import GeneradorPrompt, ProveedorGrabado

p = argparse.ArgumentParser()
p.add_argument('tarea', choices=['criterios','prioridad'])
p.add_argument('id')
p.add_argument('--version', default='v3')
a = p.parse_args()
v = next(c['vars'] for c in casos(a.tarea) if c['vars']['id'] == a.id)
prompt = render(a.tarea, a.version, v)
salida = leer_grabacion(a.tarea, a.version, v)
proveedor = ProveedorGrabado({prompt: salida})
generador = GeneradorPrompt(proveedor, a.tarea, a.version)
print(generador.generar(v['id'], v['entrada']))
