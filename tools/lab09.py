"""CLI para preparar entradas, registrar salidas y evaluar evidencia real."""
import argparse
import csv
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / 'prompts'))
from lab09_core import casos, render, grabacion, leer_grabacion, sha
import aserciones

FUNCIONES = {n: getattr(aserciones, n) for n in ['contrato','esperado','calidad','seguridad']}

def variables(args):
    return next(c['vars'] for c in casos(args.tarea, args.ataques) if c['vars']['id'] == args.id)

def argumentos():
    p = argparse.ArgumentParser(description=__doc__)
    s = p.add_subparsers(dest='comando', required=True)
    for nombre in ['mostrar','registrar','evaluar','preparar']:
        q = s.add_parser(nombre)
        q.add_argument('tarea', choices=['criterios','prioridad'])
        q.add_argument('version')
        q.add_argument('--ataques', action='store_true')
        if nombre in ['mostrar','registrar']:
            q.add_argument('id')
        if nombre == 'registrar':
            q.add_argument('--respuesta', required=True, type=Path)
            q.add_argument('--modelo', required=True)
        if nombre == 'evaluar':
            q.add_argument('--minimo', type=float, default=85)
    q = s.add_parser('listo')
    q.add_argument('--version', default='v3')
    s.add_parser('grafico')
    q = s.add_parser('comprobar')
    q.add_argument('--version', default='v3')
    return p.parse_args()

def evaluar(args):
    filas = []
    for caso in casos(args.tarea, args.ataques):
        v = caso['vars']
        fila = {'id': v['id'], 'version': args.version}
        try:
            salida = leer_grabacion(args.tarea, args.version, v)
            fila.update({nombre: bool(f(salida, {'vars': v})) for nombre, f in FUNCIONES.items()})
            fila['aprobado'] = all(fila[n] for n in FUNCIONES)
        except (OSError, ValueError, KeyError) as exc:
            fila['aprobado'] = False
            fila['error'] = str(exc)
        filas.append(fila)
    aprobados = sum(f['aprobado'] for f in filas)
    errores = sum('error' in f for f in filas)
    tasa = 100 * aprobados / len(filas)
    resultado = {'tarea': args.tarea, 'version': args.version, 'ataques': args.ataques,
                 'aprobados': aprobados, 'total': len(filas), 'errores': errores,
                 'tasa': tasa, 'casos': filas}
    salida = RAIZ / 'resultados/lab09'
    salida.mkdir(parents=True, exist_ok=True)
    sufijo = '-ataques' if args.ataques else ''
    archivo = salida / f'{args.tarea}-{args.version}{sufijo}-local.json'
    archivo.write_text(json.dumps(resultado, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
    return 0 if not errores and tasa >= args.minimo else 1

def listo(version):
    faltan = []
    for tarea in ['criterios','prioridad']:
        for c in casos(tarea):
            try:
                leer_grabacion(tarea, version, c['vars'])
            except (OSError, ValueError, KeyError):
                faltan.append(f"{tarea}/{version}/{c['vars']['id']}")
    return faltan

def grafico():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    base = RAIZ / 'resultados/lab09'
    fig, ax = plt.subplots(figsize=(8,4))
    tabla = ['| Tarea | Versión | Aprobados | Total | Tasa |', '|---|---|---:|---:|---:|']
    cantidad = 0
    for tarea in ['criterios','prioridad']:
        xs, ys = [], []
        for version in ['v1','v2','v3','v3.1']:
            archivo = base / f'{tarea}-{version}-local.json'
            if not archivo.exists():
                continue
            d = json.loads(archivo.read_text(encoding='utf-8'))
            if d['errores']:
                raise ValueError(f'{archivo.name}: tiene grabaciones faltantes o inválidas')
            xs.append(version); ys.append(d['tasa']); cantidad += 1
            tabla.append(f"| {tarea} | {version} | {d['aprobados']} | {d['total']} | {d['tasa']:.2f}% |")
        if xs:
            ax.plot(xs, ys, marker='o', label=tarea)
    if not cantidad:
        raise ValueError('Primero ejecuta evaluar con grabaciones reales')
    ax.axhline(85, linestyle='--', color='gray', label='Meta 85%')
    ax.set(ylim=(0,105), ylabel='Casos aprobados (%)', xlabel='Versión', title='SismoReporta AQP — Lab09')
    ax.grid(alpha=.25); ax.legend(); fig.tight_layout()
    fig.savefig(base / 'grafico.png', dpi=180)
    (base / 'tabla-versiones.md').write_text('\n'.join(tabla)+'\n', encoding='utf-8')
    print('Gráfico y tabla creados a partir de evaluaciones locales reales.')

def main():
    args = argumentos()
    if args.comando == 'mostrar':
        print(render(args.tarea, args.version, variables(args)), end='')
    elif args.comando == 'preparar':
        for c in casos(args.tarea, args.ataques):
            v = c['vars']
            destino = RAIZ / 'entradas-lab09' / args.tarea / args.version / f"{v['id']}.txt"
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(render(args.tarea, args.version, v), encoding='utf-8')
            print(destino.relative_to(RAIZ))
    elif args.comando == 'registrar':
        v = variables(args)
        archivo = grabacion(args.tarea, args.version, args.id)
        meta = archivo.with_suffix('.meta.json')
        if archivo.exists() or meta.exists():
            raise ValueError('Existe evidencia previa: usa una versión nueva para no sobrescribirla')
        datos = args.respuesta.read_bytes()
        datos.decode('utf-8')
        prompt = render(args.tarea, args.version, v)
        info = {'modelo': args.modelo, 'fecha_utc': datetime.now(timezone.utc).isoformat(),
                'prompt_sha256': sha(prompt.encode('utf-8')), 'respuesta_sha256': sha(datos)}
        archivo.parent.mkdir(parents=True, exist_ok=True)
        archivo.write_bytes(datos)
        meta.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding='utf-8')
        archivo.with_suffix('.prompt.txt').write_text(prompt, encoding='utf-8')
        print(f'Registrado: {archivo.relative_to(RAIZ)}')
    elif args.comando == 'evaluar':
        return evaluar(args)
    elif args.comando == 'listo':
        faltan = listo(args.version)
        print(f"ready={'false' if faltan else 'true'}")
        print(f'Grabaciones pendientes: {len(faltan)}', file=sys.stderr)
    elif args.comando == 'grafico':
        grafico()
    elif args.comando == 'comprobar':
        faltan = listo(args.version)
        if faltan:
            raise ValueError('Grabaciones pendientes o inválidas: ' + ', '.join(faltan))
        print('Grabaciones completas y consistentes')
    return 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, KeyError, OSError, StopIteration) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        sys.exit(1)
