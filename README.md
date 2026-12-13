<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logos/snsi-horizontal-blanco.png">
    <img src="docs/logos/snsi-horizontal-color.png" alt="SNSI – San Nicolás Servicios de Ingeniería" width="420">
  </picture>
</p>

# Cloud Run Job con Python y Docker

Curso práctico, en **ejercicios paso a paso**, para empaquetar un programa Python en una **imagen Docker**, probarlo en tu equipo y ejecutarlo en Google Cloud como un **Cloud Run Job**. Empieza con un "Hola Mundo" y llega a reintentos, tareas en paralelo, secretos y ejecución programada.

| Pieza | Para qué |
| --- | --- |
| **Python** | El programa que se ejecuta |
| **Docker** | Empaqueta el programa en una imagen y lo ejecuta en un contenedor |
| **Artifact Registry** | Guarda las imágenes en Google Cloud |
| **Cloud Run Jobs** | Ejecuta la imagen en Google Cloud cuando se le pide, o según un horario |
| **PowerShell** + **gcloud** | Los scripts que lo automatizan |
| **pytest** | Los tests que verifican cada ejercicio |

```text
app.py ──▶ Dockerfile ──docker build──▶ imagen ──docker run──▶ contenedor (tu equipo)
                                          │
                                     docker push
                                          ▼
                              Artifact Registry ──gcloud run jobs deploy──▶ Cloud Run Job ──▶ logs
```

## Contenido

La guía completa está en **[How-To-Cloud-Run-Job.md](How-To-Cloud-Run-Job.md)**:

- **Parte 1 – Preparar el entorno:** Python, Docker Desktop, PowerShell y la copia del proyecto.
- **Parte 2 – Conceptos:** imagen y contenedor, Dockerfile y capas, variables de entorno, código de salida, y Google Cloud (proyecto, Artifact Registry, Cloud Run Jobs, permisos y costos).
- **Parte 3 – Docker en tu equipo:** niveles 1 a 4.
- **Parte 4 – Google Cloud:** niveles 5 a 7.
- **Parte 5 – Más allá del hola mundo:** niveles 8 a 11.
- **Parte 6 – Limpieza:** nivel 12.
- **Parte 7 – Solución de problemas.**

## Cómo se usa

```text
ejercicios/   ← aquí trabajas: una carpeta por nivel, con huecos marcados TODO [1], TODO [2]…
solucion/     ← las mismas carpetas, resueltas y probadas
tests/        ← un test de verificación por nivel: te dice qué TODO falta o está mal
```

**¿Qué es un TODO?** TODO (*to-do*) no es una sigla: es el inglés *"to do"* ("por hacer"), escrito junto y en mayúsculas, la marca que usan los programadores en sus comentarios para señalar lo pendiente. En este curso es cada hueco que hay que completar en un ejercicio, numerado `TODO [1]`, `TODO [2]`… Cada uno trae un comentario con lo que hay que hacer y una pista. Hay huecos en programas Python, en Dockerfiles y en scripts de PowerShell. Se completan en orden y sin cambiar los nombres de funciones, variables y archivos, porque los tests los buscan por su nombre. Cuando un test falla, su mensaje empieza por el número del TODO que hay que revisar.

Para cada nivel:

1. Lee el nivel en [la guía](How-To-Cloud-Run-Job.md) y abre su carpeta en `ejercicios/`. La sección *Ejercicio* del final de cada nivel resume qué completar.
2. Completa los `TODO` en orden. Cada uno trae una pista.
3. Comprueba tu trabajo: `pytest tests/test_nivel_02.py -v`. Cada fallo indica el TODO que hay que revisar. Cuando pase, guarda el avance con un commit (ver *Trabaja con git*).
4. Ejecútalo de verdad: `docker build -t hola-mundo:basico ejercicios/nivel_02` y `docker run --rm hola-mundo:basico`.
5. Compara con `solucion/nivel_02/`.

Ejemplo con el `TODO [1]` del nivel 2 (`ejercicios/nivel_02/Dockerfile`). Antes:

```dockerfile
# TODO [1] Imagen base: Python 3.13 en su versión slim.
#   Pista: FROM imagen:etiqueta   (la etiqueta es 3.13-slim)
```

Después: se escribe la instrucción debajo del comentario:

```dockerfile
# TODO [1] Imagen base: Python 3.13 en su versión slim.
#   Pista: FROM imagen:etiqueta   (la etiqueta es 3.13-slim)
FROM python:3.13-slim
```

Para comprobar solo ese TODO: `pytest tests/test_nivel_02.py -v -k todo_1`. La guía tiene un ejemplo completo, con la salida de pytest antes y después (*Cómo usar esta guía → Ejemplo: cómo completar un TODO*).

Cada ejercicio es **independiente**: lo de los niveles anteriores ya viene resuelto en su carpeta y solo tienes que completar lo nuevo. La excepción es Google Cloud: lo que creas en un nivel (el repositorio, la imagen, el job) se usa en los siguientes.

Hay tres tipos de test:

| Tipo | Qué revisa | Necesita |
| --- | --- | --- |
| Sin marca | El código Python, y el Dockerfile o el script leídos como texto | Solo Python |
| `docker` | Construye la imagen y comprueba lo que escribe el contenedor | Docker en marcha; si no, se salta (*skip*) |
| `gcp` | Consulta Google Cloud: que exista el repositorio, la imagen, el job… | `gcloud` con sesión y proyecto; si no, se salta |

Para ejecutar solo los rápidos: `pytest -m "not docker and not gcp"`.

## Los niveles

| Nivel | Carpeta | Concepto nuevo | TODO |
| --- | --- | --- | --- |
| 0 | `nivel_00/` | Verificar el entorno: Python, git y Docker en marcha | 4 |
| 1 | `nivel_01/` | Un programa listo para un contenedor: salida y código de salida | 3 |
| 2 | `nivel_02/` | El primer Dockerfile: imagen base, capas, caché y `ENTRYPOINT` | 6 |
| 3 | `nivel_03/` | Variables de entorno: `os.getenv`, `ENV`, `-e` y `--env-file` | 3 |
| 4 | `nivel_04/` | Administrar contenedores e imágenes con un script de PowerShell | 5 |
| 5 | `nivel_05/` | Preparar Google Cloud: facturación, región, APIs y cuenta de servicio | 4 |
| 6 | `nivel_06/` | Artifact Registry: subir la imagen | 4 |
| 7 | `nivel_07/` | **Cloud Run Job**: crear, ejecutar, variables y logs | 5 |
| 8 | `nivel_08/` | Reintentos y códigos de salida | 5 |
| 9 | `nivel_09/` | Tareas en paralelo | 5 |
| 10 | `nivel_10/` | Secretos con Secret Manager: permiso de lectura solo para el job | 6 |
| 11 | `nivel_11/` | Ejecución programada con Cloud Scheduler | 5 |
| 12 | `nivel_12/` | Limpieza: borrar lo creado en Google Cloud | 4 |

Los niveles 5 a 12 usan una configuración común, `config.ps1`: el proyecto (el activo en `gcloud`), la región y los nombres de los recursos.

## Requisitos

- **Python 3.10 o superior** y **git**
- **Docker Desktop** (Windows y macOS) o Docker Engine (Linux)
- **PowerShell** (viene con Windows). En Linux y macOS: PowerShell 7, o los scripts `.sh` equivalentes de `solucion/`
- Desde el nivel 5: una **cuenta de Google Cloud** con facturación activada y la **Google Cloud CLI** (`gcloud`). Lo que hace el curso cabe en la capa gratuita, y el nivel 12 lo borra todo. Cómo activarla y crear una alerta de presupuesto: [docs/guia-de-facturacion-y-alertas.md](docs/guia-de-facturacion-y-alertas.md)
- **8 GB de RAM** y unos **5 GB libres en disco**

## Empieza ahora

**1. Consigue tu copia del repositorio.** Elige un camino:

| Camino | Para quién | Cómo |
| --- | --- | --- |
| **Plantilla** (recomendado) | Tienes cuenta en GitHub y quieres guardar tu progreso en la nube | En la [página del repositorio](https://github.com/cristiancitofx/wks-how-to-mi-primer-cloud-run-job-x), pulsa **Use this template → Create a new repository**, ponle un nombre y clona tu copia: `git clone https://github.com/<tu-usuario>/<tu-repositorio>.git` |
| **Clonar directamente** | Solo quieres practicar en tu computador | `git clone https://github.com/cristiancitofx/wks-how-to-mi-primer-cloud-run-job-x.git` |

Con la plantilla, tu copia es un **repositorio nuevo e independiente**: tus cambios no afectan al original, y puedes subirlos a tu cuenta.

**2. Prepara el entorno y crea tu rama de trabajo**, desde la carpeta de tu copia:

```bash
cd <tu-repositorio>
python -m venv venv
venv\Scripts\activate          # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
git switch -c mi-solucion
```

**3. Comprueba el entorno y empieza el primer ejercicio**, con Docker Desktop abierto:

```bash
python solucion/nivel_00/verificar_entorno.py
pytest tests/test_nivel_00.py -v
```

Los tests del ejercicio empiezan **fallando**: tu misión es completar los `TODO` hasta que pasen.

## Trabaja con git

Guarda tu progreso en tu rama y deja `main` intacta como punto de partida. Todos los comandos se ejecutan desde la carpeta de tu copia.

**1. Tu rama de trabajo.** Si no la creaste al empezar: `git switch -c mi-solucion` (una sola vez).

**2. Por cada TODO:** complétalo, compruébalo y guarda el avance con un commit:

```bash
pytest tests/test_nivel_02.py -v -k todo_1
git commit -am "nivel 2: TODO [1] imagen base"
```

Un commit por TODO te deja un historial de tu progreso (`git log --oneline`). Si usaste la plantilla, súbelo a tu cuenta con `git push -u origin mi-solucion` (la primera vez; después basta `git push`).

**3. Compara con la solución** cuando termines un nivel o si te quedas atascado:

```bash
git diff --no-index ejercicios/nivel_02 solucion/nivel_02   # un nivel
git diff --no-index ejercicios solucion                     # todos
```

Además de tu código, aparecen como diferencias la cabecera del ejercicio y los comentarios de los `TODO`, que la solución no tiene.

**¿Quieres empezar de nuevo?** Tienes dos opciones:

```bash
# Opción A: un solo archivo vuelve a su estado original
git restore --source main ejercicios/nivel_02/Dockerfile

# Opción B: una rama nueva desde cero (tu rama anterior se conserva)
git switch -c intento-2 main
```

Antes de la opción B, guarda tus cambios con un commit (o descártalos con `git restore .`): git no cambia de rama si hay cambios sin guardar que se perderían.

`venv/` y los archivos `.env` no se guardan en git: están en `.gitignore`.

## Cómo usar un asistente de IA para aprender

Puedes resolver los ejercicios con ayuda de Claude, Copilot u otro asistente. Úsalo como **tutor**, no para que complete los `TODO` por ti: si los completa él, los tests quedan en verde, pero no habrás aprendido a construir la imagen ni el job.

El repositorio incluye un [`AGENTS.md`](AGENTS.md) (y un [`CLAUDE.md`](CLAUDE.md) que lo carga, para Claude Code) que les indica a los asistentes que te guíen con pistas en lugar de darte la solución.

**Una buena forma de trabajar:**

1. Intenta el `TODO` por tu cuenta, con su comentario y su pista.
2. Si te trabas, pide una **pista**, no la solución.
3. Cuando pase el test, pide una **revisión** de tu trabajo.
4. Ejecútalo de verdad: construye la imagen, corre el contenedor o el job.
5. Al final, compara con `solucion/` (ver *Trabaja con git*).

La guía tiene una tabla con ejemplos de qué pedirle (*Cómo usar esta guía → Usar un asistente de IA como tutor*).

## Licencia

El código y los textos están bajo licencia [MIT](LICENSE). Los logos de SNSI (`docs/logos/`) no están incluidos en la licencia.
