# Lab09 — Copiar al repositorio

## Instalación

Estas instrucciones corresponden a la distribución inicial. En este repositorio
los archivos ya están integrados. La [guía del Lab09](README-Lab09.md) recoge
los resultados de los lotes posteriores y su procedimiento de reproducción.

1. Abre tu clon de `cs-2026b-lab04-SismoReportaAQP-` en VS Code.
2. Copia **el contenido** de esta carpeta a la raíz de ese clon. No copies la
   carpeta contenedora como un subdirectorio del repositorio.
3. Se añaden archivos nuevos. No se incluyen reemplazos de `README.md`,
   `.gitignore`, código histórico ni pruebas históricas.
   El repositorio revisado no tenía `package.json` ni `package-lock.json`.
   Si tú los agregaste después, combina sus dependencias en vez de reemplazarlos.
   Si ya tienes `.gitattributes`, añade únicamente la regla `prompts/** -text`: conserva los bytes y hashes de las grabaciones entre Windows y CI.
4. Ejecuta desde la raíz:

```bash
git switch -c lab09-prompts
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Linux / WSL:

```bash
source .venv/bin/activate
```

Después:

```bash
python -m pip install -r requirements-lab09.txt
npm ci
python tools/instalar_lab09.py
python -m pytest tests/test_lab09_prompts.py -v
```

Python 3.12 y Node.js 20 son las versiones configuradas en CI.
`instalar_lab09.py` añade un enlace al README y exclusiones a `.gitignore`
conservando su contenido anterior.

## Qué está listo

- Dos tareas con contratos, datasets de ocho casos y cuatro aserciones.
- v1, v2 y v3 de cada tarea; propuesta v3.1 para seguridad de la tarea B.
- Proveedor grabado con hashes de entradas y respuestas.
- Generador conectado al puerto ProveedorLLM del Lab07 y pruebas unitarias.
- CLI para preparar prompts, registrar respuestas, evaluar y graficar.
- Workflow de GitHub Actions, guía, cuestionario, bitácora y tablas de seguridad.

## Qué requiere trabajo experimental del equipo

- Contrastar las seis historias propuestas con su backlog Scrum real.
- Ejecutar los prompts en un asistente y registrar respuestas completas.
- Justificar las iteraciones con los fallos observados.
- Ejecutar los cinco ataques antes/después y nueve ejecuciones de variación.
- Completar métricas, bitácora, conclusiones empíricas, PR y revisión cruzada.

No se incluyen respuestas supuestamente generadas por un LLM ni tasas inventadas.
Las fixtures de pruebas unitarias son datos construidos y están identificadas
como tales. Una prueba unitaria aprobada no es evidencia de aprobación del prompt.

El workflow verifica infraestructura. Mientras falten grabaciones, omite el
trabajo de evaluación y lo indica explícitamente en el resumen de Actions.
Esto **no cumple todavía** el requisito E7 de evaluación ejecutada del laboratorio.

## Publicar el avance

Antes de agregar archivos, revisa `git status`. No incluyas entornos ni node_modules.

```bash
git add LEEME_LAB09.md README-Lab09.md requirements-lab09.txt package.json package-lock.json
git add prompts tools/lab09.py tools/instalar_lab09.py tools/demo_lab09.py tools/no_determinismo_lab09.py
git add src/reportes/generador_prompts_lab09.py tests/test_lab09_prompts.py
git add .github/workflows/prompts.yml docs/lab09 resultados/lab09 README.md .gitignore .gitattributes
git commit -m "feat(lab09): agregar contratos prompts y evaluacion grabada"
git push -u origin lab09-prompts
```

No crees la etiqueta final todavía si la evidencia está pendiente.
Para la entrega final, cada integrante debe abrir su PR con una versión de
prompt y el compañero revisarlo desde su propia cuenta. Después de integrar:

```bash
git switch main
git pull --ff-only
git tag v0.9-prompts
git push origin v0.9-prompts
```

Consulta [README-Lab09.md](README-Lab09.md) para todo el procedimiento.
