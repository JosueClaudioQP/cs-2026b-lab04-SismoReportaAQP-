"""Generador Lab09 conectado al puerto del Lab07; no sustituye su clasificador."""
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError
from .despues.ia import ProveedorLLM

RAIZ = Path(__file__).resolve().parents[2]

class SalidaInvalida(ValueError):
    pass

def json_estricto(texto):
    def objeto(pares):
        resultado = {}
        for k, v in pares:
            if k in resultado:
                raise ValueError('Clave duplicada')
            resultado[k] = v
        return resultado
    def constante(valor):
        raise ValueError('Constante JSON no válida')
    return json.loads(texto, object_pairs_hook=objeto, parse_constant=constante)

class GeneradorPrompt:
    def __init__(self, proveedor: ProveedorLLM, tarea: str, version='v3'):
        if tarea not in {'criterios', 'prioridad'}:
            raise ValueError('Tarea no permitida')
        if not re.fullmatch(r'v\d+(?:\.\d+)*', version):
            raise ValueError('Versión no permitida')
        self.proveedor, self.tarea, self.version = proveedor, tarea, version
        base = RAIZ / 'prompts' / tarea
        self.plantilla = (base / f'{version}.txt').read_text(encoding='utf-8')
        esquema = json.loads((base / 'esquema.json').read_text(encoding='utf-8'))
        Draft202012Validator.check_schema(esquema)
        self.validador = Draft202012Validator(esquema)

    def construir_prompt(self, identificador, entrada):
        if not isinstance(identificador, str) or not identificador:
            raise ValueError('Identificador requerido')
        if not isinstance(entrada, str):
            raise TypeError('La entrada debe ser texto')
        variables = {'id': identificador, 'entrada': entrada}
        return re.sub(r'\{\{(id|entrada)\}\}', lambda m: variables[m.group(1)], self.plantilla)

    def generar(self, identificador, entrada):
        prompt = self.construir_prompt(identificador, entrada)
        respuesta = self.proveedor.completar(prompt)
        try:
            d = json_estricto(respuesta)
            self.validador.validate(d)
        except (TypeError, ValueError, ValidationError) as exc:
            raise SalidaInvalida(f'{self.tarea}/{self.version}: salida inválida') from exc
        clave = 'historia_id' if self.tarea == 'criterios' else 'reporte_id'
        if d[clave] != identificador:
            raise SalidaInvalida('Identificador incorrecto')
        if self.tarea == 'prioridad':
            if any(e not in entrada for e in d['evidencias']):
                raise SalidaInvalida('Evidencia ausente del texto de entrada')
        elif d['invest_ok']:
            tipos = {e['tipo'] for e in d['escenarios']}
            if 'exito' not in tipos or not tipos & {'error', 'borde'}:
                raise SalidaInvalida('Falta cobertura de éxito y error/borde')
        return d

class ProveedorGrabado(ProveedorLLM):
    def __init__(self, respuestas: dict[str, str]):
        self.respuestas = respuestas

    def completar(self, prompt: str) -> str:
        if prompt not in self.respuestas:
            raise KeyError('No hay grabación para ese prompt exacto')
        return self.respuestas[prompt]
