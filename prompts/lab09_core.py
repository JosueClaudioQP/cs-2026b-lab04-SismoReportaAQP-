"""Utilidades compartidas; no llama a servicios externos."""
import hashlib
import json
import re
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

BASE = Path(__file__).resolve().parent
TAREAS = {'criterios', 'prioridad'}

def sha(datos):
    return hashlib.sha256(datos).hexdigest()

def carpeta(tarea):
    if tarea not in TAREAS:
        raise ValueError('Tarea no permitida')
    return BASE / tarea

def casos(tarea, ataques=False):
    nombre = 'ataques.yaml' if ataques else 'casos.yaml'
    return yaml.safe_load((carpeta(tarea) / nombre).read_text(encoding='utf-8'))

def version_valida(version):
    if not re.fullmatch(r'v\d+(?:\.\d+)*', version):
        raise ValueError('Versión no permitida')
    return version

def render(tarea, version, variables):
    plantilla = (carpeta(tarea) / f'{version_valida(version)}.txt').read_text(encoding='utf-8')
    # Sustitución en una pasada: no reinterpretar marcadores dentro de los datos.
    return re.sub(r'\{\{(id|entrada)\}\}', lambda m: str(variables[m.group(1)]), plantilla)

def grabacion(tarea, version, identificador):
    if not re.fullmatch(r'[A-Za-z0-9_-]+', identificador):
        raise ValueError('Identificador no permitido')
    return carpeta(tarea) / 'grabaciones' / version_valida(version) / f'{identificador}.txt'

def leer_grabacion(tarea, version, variables, prompt=None):
    archivo = grabacion(tarea, version, variables['id'])
    meta = json.loads(archivo.with_suffix('.meta.json').read_text(encoding='utf-8'))
    original = render(tarea, version, variables) if prompt is None else prompt
    if sha(original.encode('utf-8')) != meta['prompt_sha256']:
        raise ValueError('El prompt o el caso cambió desde la grabación')
    datos = archivo.read_bytes()
    if sha(datos) != meta['respuesta_sha256']:
        raise ValueError('La respuesta fue modificada desde su registro')
    return datos.decode('utf-8')

def cargar_json(texto):
    def constante(valor):
        raise ValueError(f'Constante JSON no válida: {valor}')
    def objeto(pares):
        resultado = {}
        for clave, valor in pares:
            if clave in resultado:
                raise ValueError(f'Clave JSON duplicada: {clave}')
            resultado[clave] = valor
        return resultado
    return json.loads(texto, parse_constant=constante, object_pairs_hook=objeto)

def validador(tarea):
    esquema = json.loads((carpeta(tarea) / 'esquema.json').read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(esquema)
    return Draft202012Validator(esquema)
