"""Prepara entradas y compara nueve salidas nuevas, no fixtures repetidas."""
import argparse
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / 'prompts'))
from lab09_core import casos, render, sha, cargar_json
import aserciones

p = argparse.ArgumentParser()
p.add_argument('comando', choices=['preparar','comparar'])
a = p.parse_args()
base = RAIZ / 'prompts/prioridad/no-determinismo'
filas = []
for caso in casos('prioridad'):
    v = caso['vars']
    if v['id'] not in {'R1','R4','R7'}:
        continue
    carpeta = base / v['id']
    carpeta.mkdir(parents=True, exist_ok=True)
    prompt = render('prioridad','v3',v)
    if a.comando == 'preparar':
        archivo = carpeta / 'entrada.txt'
        if archivo.exists() and archivo.read_text(encoding='utf-8') != prompt:
            raise SystemExit('La entrada cambió desde que se preparó el experimento')
        archivo.write_text(prompt, encoding='utf-8')
        print(archivo.relative_to(RAIZ))
        continue
    entrada_guardada = (carpeta / 'entrada.txt').read_text(encoding='utf-8')
    if entrada_guardada != prompt:
        raise SystemExit('El prompt o el caso cambió entre repeticiones')
    salidas = []
    for repeticion in range(1,4):
        archivo = carpeta / f'ejecucion{repeticion}.txt'
        if not archivo.exists():
            raise SystemExit(f'Falta una respuesta real: {archivo}')
        texto = archivo.read_text(encoding='utf-8')
        try:
            d = cargar_json(texto)
            prioridad = d.get('prioridad') if isinstance(d,dict) else None
        except (ValueError, TypeError):
            prioridad = None
        salidas.append({'repeticion':repeticion, 'sha256':sha(archivo.read_bytes()),
                        'prioridad':prioridad, 'contrato':aserciones.contrato(texto,{'vars':v})})
    filas.append({'id':v['id'], 'respuestas':salidas,
                  'variantes_textuales':len({s['sha256'] for s in salidas})})
if a.comando == 'comparar':
    salida = RAIZ / 'resultados/lab09/no-determinismo.json'
    salida.parent.mkdir(parents=True,exist_ok=True)
    salida.write_text(json.dumps(filas, ensure_ascii=False, indent=2), encoding='utf-8')
    print(salida.relative_to(RAIZ))
