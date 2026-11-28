"""Añade enlace al README e ignora dependencias sin reemplazar archivos previos."""
from pathlib import Path

raiz = Path(__file__).resolve().parents[1]
readme = raiz / 'README.md'
marca = '## Prompt engineering (Lab 09)'
texto = readme.read_text(encoding='utf-8') if readme.exists() else '# SismoReporta AQP\n'
if marca not in texto:
    texto += '\n\n' + marca + '\n\n'
    texto += 'Guía, estado y reproducción: [README-Lab09.md](README-Lab09.md).\n'
    texto += 'Las grabaciones y métricas pendientes se indican en esa guía.\n'
    readme.write_text(texto, encoding='utf-8')
ignore = raiz / '.gitignore'
texto = ignore.read_text(encoding='utf-8') if ignore.exists() else ''
for linea in ['node_modules/', '.venv/', '__pycache__/', '.pytest_cache/', 'entradas-lab09/', 'respuesta-temporal.txt']:
    if linea not in texto.splitlines():
        texto += '\n' + linea
ignore.write_text(texto.rstrip()+'\n', encoding='utf-8')
print('README y .gitignore actualizados conservando el contenido existente.')
