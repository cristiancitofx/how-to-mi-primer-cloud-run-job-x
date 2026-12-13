<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logos/snsi-horizontal-blanco.png">
    <img src="docs/logos/snsi-horizontal-color.png" alt="SNSI – San Nicolás Servicios de Ingeniería" width="420">
  </picture>
</p>

# HOWTO: Mi primer Cloud Run Job con Python y Docker

## Objetivo

Empaquetar un programa Python en una **imagen Docker**, probarla en tu equipo y ejecutarla en Google Cloud como un **Cloud Run Job**: un programa que arranca, hace su trabajo y termina, sin servidores que administrar. Se usan:

- **Python**: el programa que se ejecuta.
- **Docker**: empaqueta el programa con todo lo que necesita (una *imagen*) y lo ejecuta (un *contenedor*).
- **Artifact Registry**: el almacén de imágenes de Google Cloud.
- **Cloud Run Jobs**: ejecuta la imagen en Google Cloud cuando se le pide, o según un horario.
- **PowerShell** y **gcloud**: los comandos que lo automatizan.

Recorrido:

```text
app.py ──▶ Dockerfile ──docker build──▶ imagen ──docker run──▶ contenedor (tu equipo)
                                          │
                                     docker push
                                          ▼
                              Artifact Registry (Google Cloud)
                                          │
                                gcloud run jobs deploy
                                          ▼
                     Cloud Run Job ──execute──▶ ejecución ──▶ tareas ──▶ logs
```

## Contenido

- **Parte 1 – Preparar el entorno:** Python, Docker Desktop, PowerShell, la copia del proyecto y el nivel 0.
- **Parte 2 – Conceptos:** imagen y contenedor, Dockerfile y capas, variables de entorno, código de salida, y los conceptos de Google Cloud (proyecto, APIs, Artifact Registry, Cloud Run Jobs, cuentas de servicio y costos).
- **Parte 3 – Docker en tu equipo (niveles 1 a 4):** el programa, el Dockerfile, las variables de entorno y la administración de contenedores.
- **Parte 4 – Google Cloud (niveles 5 a 7):** preparar el proyecto, subir la imagen y crear y ejecutar el Cloud Run Job.
- **Parte 5 – Más allá del hola mundo (niveles 8 a 11):** reintentos y códigos de salida, tareas en paralelo, secretos y ejecución programada.
- **Parte 6 – Limpieza (nivel 12):** borrar lo creado en Google Cloud para no pagar por lo que no se usa.
- **Parte 7 – Solución de problemas.**

## Cómo usar esta guía: ejercicios y solución

Cada nivel se aprende en dos pasos: primero se **lee** en esta guía (idea, código completo, resultados y lecciones) y después se **practica** con su ejercicio, al final del nivel.

```text
ejercicios/   ← aquí trabajas: una carpeta por nivel, con huecos marcados TODO [1], TODO [2]…
solucion/     ← las mismas carpetas, resueltas y probadas (el código de esta guía)
tests/        ← un test de verificación por nivel: dice qué TODO falta o está mal
```

Cada nivel tiene su propia carpeta (`nivel_02/`, `nivel_03/`…) porque Docker construye la imagen con lo que hay en una carpeta: el Dockerfile, el programa y sus dependencias van juntos.

### Qué es un TODO

TODO (*to-do*) no es una sigla: es el inglés *"to do"* ("por hacer"), escrito junto y en mayúsculas. Es la marca que usan los programadores en sus comentarios para señalar lo pendiente, y editores como VS Code la resaltan. En este curso, es cada **hueco** que hay que completar en un ejercicio. Los huecos están numerados (`TODO [1]`, `TODO [2]`…) y cada uno trae un comentario con lo que hay que hacer y una pista. En este curso hay huecos en tres tipos de archivo:

| Archivo | Lo que hay en el hueco | Qué hacer |
| --- | --- | --- |
| Python (`.py`) | `raise NotImplementedError("Completa el TODO [n]")` | Sustituir esa línea por el código |
| Python (`.py`) | Código provisional (por ejemplo, `main()` sin `sys.exit`) | Cambiarlo por lo que pide el comentario |
| `Dockerfile` | Solo el comentario del TODO | Escribir la instrucción debajo del comentario |
| PowerShell (`.ps1`) | `throw "Completa el TODO [n]"` | Sustituir esa línea por el comando |

Tres reglas:

- **No cambiar los nombres** de funciones, variables y archivos: los tests los buscan por su nombre.
- **Completar en orden:** un TODO puede usar el anterior.
- Los comentarios del TODO se pueden dejar o borrar: no cambian nada.

Cuando un test falla, su mensaje empieza por el número del TODO que hay que revisar (ver el ejemplo, más abajo).

### Los pasos de cada nivel

| Paso | Qué hacer | Comando (ejemplo del nivel 2) |
| --- | --- | --- |
| **[1]** | Leer el nivel en esta guía | – |
| **[2]** | Completar los `TODO` del ejercicio, en orden | – |
| **[3]** | Comprobar. Cada fallo indica qué TODO revisar. Cuando pase, guardar el avance con un commit | `pytest tests/test_nivel_02.py -v` y `git commit -am "nivel 2: TODO [1]"` (ver [Trabajar con git](#trabajar-con-git-guardar-comparar-y-empezar-de-nuevo)) |
| **[4]** | Ejecutarlo de verdad | `docker build -t hola-mundo:basico ejercicios/nivel_02` y `docker run --rm hola-mundo:basico` |
| **[5]** | Comparar con la solución | `solucion/nivel_02/Dockerfile` |

- Cada ejercicio es **independiente**: lo de los niveles anteriores ya viene resuelto en su carpeta y solo se completa lo nuevo. En la Parte 4 hay una excepción: lo que se crea en Google Cloud (el repositorio, la imagen, el job) se usa en los niveles siguientes.
- Hay tres tipos de test:

| Tipo | Qué revisa | Necesita |
| --- | --- | --- |
| Sin marca | El código Python, y el Dockerfile o el script leídos como texto | Solo Python |
| `docker` | Construye la imagen y comprueba lo que escribe el contenedor | Docker en marcha; si no, se salta (`SKIPPED`) |
| `gcp` | Consulta Google Cloud: que exista el repositorio, la imagen, el job… | `gcloud` con sesión y proyecto; si no, se salta |

- Para ejecutar solo los rápidos: `pytest -m "not docker and not gcp"`.
- `pytest -v --solucion` ejecuta los mismos tests sobre `solucion/`: sirve para comprobar que el entorno funciona.

### Ejemplo: cómo completar un TODO

Los pasos [2] y [3] con los dos primeros TODO del nivel 1 (`ejercicios/nivel_01/app.py`). Se puede leer ahora y practicar cuando el entorno esté listo (*Parte 1*).

**TODO [1], antes:**

```python
# TODO [1] El texto que muestra el programa.
#   Devuelve exactamente:  Hola Mundo Docker
def crear_saludo():
    raise NotImplementedError("Completa el TODO [1]")
```

**TODO [1], después:** se sustituye la línea `raise ...` por el código que pide el comentario:

```python
def crear_saludo():
    return "Hola Mundo Docker"
```

**TODO [2], antes:**

```python
# TODO [2] Programa principal.
#   - Escribe en pantalla (print) el texto de crear_saludo().
#   - Devuelve 0, el código de salida que significa "todo bien".
def main():
    raise NotImplementedError("Completa el TODO [2]")
```

**TODO [2], después:**

```python
def main():
    print(crear_saludo())
    return 0
```

**Comprobar solo esos TODO.** Con `-k` se ejecutan solo los tests cuyo nombre contiene ese texto:

```bash
pytest tests/test_nivel_01.py -v -k "todo_1 or todo_2"
```

Antes de completarlos:

```text
tests/test_nivel_01.py::test_todo_1_saludo FAILED                        [ 33%]
tests/test_nivel_01.py::test_todo_2_main_escribe_el_saludo FAILED        [ 66%]
tests/test_nivel_01.py::test_todo_2_main_devuelve_cero FAILED            [100%]
...
E       NotImplementedError: Completa el TODO [1]
E       NotImplementedError: Completa el TODO [2]
...
======================= 3 failed, 2 deselected in 0.11s =======================
```

Después:

```text
tests/test_nivel_01.py::test_todo_1_saludo PASSED                        [ 33%]
tests/test_nivel_01.py::test_todo_2_main_escribe_el_saludo PASSED        [ 66%]
tests/test_nivel_01.py::test_todo_2_main_devuelve_cero PASSED            [100%]
======================= 3 passed, 2 deselected in 0.04s =======================
```

(`2 deselected` son los tests del TODO [3], que `-k` dejó fuera). Sin `-k`, el nivel completo da `1 failed, 4 passed`: el fallo es el del TODO [3], y es lo esperado hasta completarlo.

### Trabajar con git: guardar, comparar y empezar de nuevo

El progreso se guarda en la rama de trabajo `mi-solucion` (se crea en el Paso 4) y `main` queda intacta como punto de partida. Todos los comandos se ejecutan desde la carpeta de la copia.

| Paso | Qué hacer | Comando |
| --- | --- | --- |
| **[1]** | Crear la rama de trabajo (una sola vez, si no se creó en el Paso 4) | `git switch -c mi-solucion` |
| **[2]** | Por cada TODO: completarlo, comprobarlo y guardar el avance | ver el ejemplo de abajo |
| **[3]** | Subir la rama a GitHub (solo si la copia se hizo con la plantilla) | `git push -u origin mi-solucion` la primera vez; después basta `git push` |
| **[4]** | Comparar con la solución, al terminar un nivel o si hay un atasco | `git diff --no-index ...` (ver abajo) |

**Ejemplo del paso [2]**, con el TODO [1] del nivel 1:

```bash
pytest tests/test_nivel_01.py -v -k todo_1
git commit -am "nivel 1: TODO [1] saludo"
```

El commit se hace solo cuando los tests del TODO pasan. Un commit por TODO deja un historial del progreso, que se ve con `git log --oneline`.

**Comparar con la solución** (paso [4]):

```bash
git diff --no-index ejercicios/nivel_02 solucion/nivel_02   # un nivel
git diff --no-index ejercicios solucion                     # todos
```

Las líneas con `-` son del ejercicio y las líneas con `+` son de la solución. Además del código, aparecen como diferencias la cabecera del ejercicio y los comentarios de los `TODO`, que la solución no tiene.

**Empezar de nuevo.** Hay dos opciones:

```bash
# Opción A: un solo archivo vuelve a su estado original
git restore --source main ejercicios/nivel_02/Dockerfile

# Opción B: una rama nueva desde cero (la rama anterior se conserva)
git switch -c intento-2 main
```

Antes de la opción B, hay que guardar los cambios con un commit (o descartarlos con `git restore .`): git no cambia de rama si hay cambios sin guardar que se perderían.

`venv/` y los archivos `.env` no se guardan en git: están en `.gitignore`.

### Usar un asistente de IA como tutor

Los ejercicios se pueden resolver con ayuda de Claude, Copilot u otro asistente, usándolo como **tutor**: que dé pistas, no que complete los `TODO`. Si los completa él, los tests quedan en verde, pero no se aprende a construir la imagen ni el job.

El repositorio incluye un archivo `AGENTS.md` (y un `CLAUDE.md` que lo carga, para Claude Code) que les indica a los asistentes que guíen con pistas en lugar de dar la solución.

| Paso | Qué hacer |
| --- | --- |
| **[1]** | Intentar el `TODO` sin ayuda, con su comentario y su pista |
| **[2]** | Si hay un atasco, pedir una **pista**, no la solución |
| **[3]** | Cuando pase el test, pedir una **revisión** del código |
| **[4]** | Ejecutarlo de verdad: construir la imagen, correr el contenedor o el job |
| **[5]** | Al final, comparar con `solucion/` (ver *Trabajar con git*) |

**Ejemplos de lo que se le puede pedir:**

| Para… | Pídele algo como… |
| --- | --- |
| Resolver un error de entorno | *"`docker info` me dice `open //./pipe/dockerDesktopLinuxEngine`, ¿qué pasa?"* |
| Entender un TODO | *"¿Qué me pide el `TODO [4]` del nivel 2? Explícamelo sin darme el código"* |
| Destrabarte | *"Dame una pista para el `TODO [1]` del nivel 3, sin la solución"* |
| Leer un fallo | *"Explícame esta salida de `pytest tests/test_nivel_02.py`: ¿qué significa la línea con `E`?"* |
| Entender un concepto | *"¿Por qué se copia `requirements.txt` antes que `app.py`?"* |
| Revisar tu trabajo | *"Revisa mi Dockerfile del nivel 2: ¿qué mejorarías?"* |
| Comparar con la solución | *"Explícame las diferencias de `git diff --no-index ejercicios/nivel_03 solucion/nivel_03`"* |

**Evitar:** pedir "completa todos los TODO del nivel", aceptar código que no se sabría explicar línea por línea, o pedir que copie el archivo de `solucion/`.

## Archivos del proyecto

Cada nivel tiene una carpeta, con el mismo contenido en `solucion/` (resuelto) y en `ejercicios/` (con huecos); su test de verificación es `tests/test_nivel_XX.py`:

| Carpeta / archivo | Nivel | Para qué sirve | Sección |
| --- | --- | --- | --- |
| `requirements.txt` | – | Librerías de Python del entorno de trabajo (pytest, PyYAML) | Paso 4 |
| `nivel_00/verificar_entorno.py` | 0 | Comprueba Python, git y Docker | Paso 5 |
| `nivel_01/app.py` | 1 | El programa: escribe un saludo y termina con un código de salida | Parte 3 |
| `nivel_02/Dockerfile` | 2 | **La primera imagen**: la receta para empaquetar `app.py` | Parte 3 |
| `nivel_03/app.py`, `Dockerfile`, `.env.ejemplo` | 3 | El saludo cambia con la variable de entorno `NOMBRE` | Parte 3 |
| `nivel_04/administrar.ps1` | 4 | Ciclo de vida de un contenedor: ejecutar, ver, leer logs, eliminar | Parte 3 |
| `config.ps1` | 5 a 12 | Configuración común de Google Cloud: proyecto, región, nombres y funciones de ayuda | Parte 4 |
| `nivel_05/preparar_gcp.ps1` | 5 | Facturación, región, APIs y cuenta de servicio de los jobs | Parte 4 |
| `nivel_06/subir_imagen.ps1` | 6 | Repositorio de Artifact Registry e imagen `linux/amd64` | Parte 4 |
| `nivel_07/crear_job.ps1`, `variables.yaml` | 7 | **El Cloud Run Job**: crear, ejecutar, variables y logs | Parte 4 |
| `nivel_08/app.py`, `reintentos.ps1` | 8 | Reintentos y códigos de salida | Parte 5 |
| `nivel_09/app.py`, `paralelo.ps1` | 9 | Tareas en paralelo | Parte 5 |
| `nivel_10/app.py`, `secreto.ps1` | 10 | Secretos con Secret Manager | Parte 5 |
| `nivel_11/programar.ps1` | 11 | Ejecución programada con Cloud Scheduler | Parte 5 |
| `nivel_12/limpiar.ps1` | 12 | Borrar lo creado en Google Cloud | Parte 6 |
| `requirements.txt` y `.dockerignore` de cada nivel | – | Dependencias de la imagen y archivos que no se envían a Docker | Nivel 2 |
| `*.sh` (solo en `solucion/`) | 4 a 12 | Los mismos scripts para Linux y macOS (bash) | – |
| `pytest.ini` | – | Configuración de pytest (carpeta `tests/` y marcas `docker` y `gcp`) | – |
| `tests/conftest.py` | – | Carga tu archivo, lee Dockerfiles y scripts, y salta los tests que no se pueden ejecutar | – |
| `AGENTS.md` y `CLAUDE.md` | – | Instrucciones para que los asistentes de IA actúen como tutores | Usar un asistente de IA como tutor |
| `docs/guia-de-facturacion-y-alertas.md` | 5 | Activar la facturación, crear una alerta de presupuesto y verificarlo | Paso 7 |

---

# Parte 1 – Preparar el entorno

## Requisitos

| Necesitas | Para | Nivel |
| --- | --- | --- |
| **Python 3.10 o superior** | Los programas y los tests | 0 en adelante |
| **git** | Copiar el proyecto y guardar tu avance | 0 en adelante |
| **Docker Desktop** (o Docker Engine en Linux) | Construir y ejecutar imágenes | 0 en adelante |
| **PowerShell** (viene con Windows; en Linux y macOS, PowerShell 7 o los scripts `.sh` de la solución) | Los scripts de los niveles 4 a 12 | 4 en adelante |
| **Una cuenta de Google Cloud** con facturación activada | Artifact Registry y Cloud Run | 5 en adelante |
| **Google Cloud CLI** (`gcloud`) | Los comandos de Google Cloud | 5 en adelante |

**Hardware:** 8 GB de RAM alcanzan (Docker Desktop usa unos 2 GB) y unos **5 GB libres en disco** para Docker Desktop, la imagen base de Python y las imágenes del curso.

**Costo de Google Cloud:** lo que hace el curso cabe en la capa gratuita de Cloud Run y Artifact Registry, pero se necesita una cuenta de facturación activa. La Parte 6 borra todo al final (ver *Concepto 9*).

## Paso 1 – Instalar Python y git

- **Python:** descargarlo de [python.org](https://www.python.org/downloads/). En Windows, marcar **Add python.exe to PATH** en el instalador.
- **git:** descargarlo de [git-scm.com](https://git-scm.com/downloads).

Comprobar en una terminal nueva:

```bash
python --version
git --version
```

## Paso 2 – Instalar Docker Desktop

1. Descargar Docker Desktop de [docker.com](https://www.docker.com/products/docker-desktop/) e instalarlo. En Windows usa **WSL 2** (el instalador lo activa si hace falta, y puede pedir reiniciar).
2. Abrir **Docker Desktop** y esperar a que diga **Engine running** (abajo a la izquierda).
3. Comprobar en una terminal:

```bash
docker --version
docker run --rm hello-world
```

`hello-world` es una imagen mínima de prueba: si se ve `Hello from Docker!`, Docker funciona.

> Docker Desktop tiene que estar **abierto** para usar Docker: los comandos `docker` hablan con su motor. Si está cerrado, `docker info` da un error como `open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified`.

## Paso 3 – Permitir scripts de PowerShell

Windows no ejecuta scripts `.ps1` por defecto. Hay dos opciones:

```powershell
# Opción A: permitirlo para tu usuario (una sola vez)
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

# Opción B: permitirlo solo al ejecutar cada script
powershell -ExecutionPolicy Bypass -File ejercicios/nivel_04/administrar.ps1
```

La guía usa la opción B en los ejemplos, porque funciona sin cambiar nada del sistema. En Linux y macOS, los scripts `.sh` de `solucion/` hacen lo mismo con bash.

## Paso 4 – Copiar el proyecto y crear el entorno virtual

Elegir un camino:

| Camino | Para quién | Cómo |
| --- | --- | --- |
| **Plantilla** (recomendado) | Tienes cuenta en GitHub y quieres guardar tu progreso en la nube | En la página del repositorio, pulsa **Use this template → Create a new repository** y clona tu copia: `git clone https://github.com/<tu-usuario>/<tu-repositorio>.git` |
| **Clonar directamente** | Solo quieres practicar en tu computador | `git clone https://github.com/cristiancitofx/how-to-mi-primer-cloud-run-job-x.git` |

Después, desde la carpeta de la copia:

```bash
cd <tu-repositorio>
python -m venv venv
venv\Scripts\activate          # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
git switch -c mi-solucion
```

`requirements.txt` instala lo que usan **los tests en tu equipo** (`pytest` y `PyYAML`). Los programas del curso solo usan la librería estándar de Python, y cada imagen tiene su propio `requirements.txt` en la carpeta del nivel.

**En VS Code:** abrir la carpeta, elegir el intérprete de `venv` (`Ctrl+Shift+P` → *Python: Select Interpreter*) y, si se quiere, instalar la extensión **Container Tools** (o **Docker**) para ver imágenes y contenedores en el panel lateral.

## Paso 5 – Verificar el entorno (nivel 0)

El nivel 0 es un programa que comprueba lo anterior. Archivo `solucion/nivel_00/verificar_entorno.py`:

```python
import shutil
import subprocess
import sys


# Versión mínima de Python para los tests y scripts del curso
VERSION_MINIMA = (3, 10)


# La versión de Python que ejecuta este programa, como texto: "3.13.1"
def version_python():
    return ".".join(str(numero) for numero in sys.version_info[:3])


# True si la versión (mayor, menor) alcanza la mínima
def python_compatible(version=sys.version_info):
    return tuple(version[:2]) >= VERSION_MINIMA


# True si el programa existe en el PATH del sistema
def comando_disponible(nombre):
    return shutil.which(nombre) is not None


# True si el motor de Docker responde (Docker Desktop iniciado)
def docker_en_marcha():
    if not comando_disponible("docker"):
        return False
    try:
        resultado = subprocess.run(["docker", "info"], capture_output=True, timeout=30)
    except subprocess.TimeoutExpired:
        return False
    return resultado.returncode == 0


def main():
    comprobaciones = [
        (f"Python {version_python()} (mínimo 3.10)", python_compatible()),
        ("git instalado", comando_disponible("git")),
        ("Docker instalado", comando_disponible("docker")),
        ("Docker en marcha", docker_en_marcha()),
    ]

    for descripcion, correcto in comprobaciones:
        print(("[OK]    " if correcto else "[FALTA] ") + descripcion)

    # gcloud solo se necesita desde el nivel 5 (Google Cloud): no cuenta para el resultado
    estado = "[OK]    " if comando_disponible("gcloud") else "[NIVEL 5] "
    print(estado + "gcloud instalado (se necesita desde el nivel 5)")

    if all(correcto for _, correcto in comprobaciones):
        print("\nEntorno listo para la Parte 3 (Docker en tu equipo).")
        return 0

    print("\nFalta algo: revisa la Parte 1 de la guía.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
```

Puntos clave:

- `shutil.which("docker")` busca el programa en el `PATH`, igual que la terminal cuando se escribe `docker`.
- **Instalado no es lo mismo que en marcha:** `docker --version` funciona con Docker Desktop cerrado, pero `docker info` necesita hablar con el motor. Por eso hay dos comprobaciones.
- `returncode` es el **código de salida** del comando: `0` significa que terminó bien. Se usa en todo el curso (ver *Concepto 4*).

Ejecutar:

```bash
python solucion/nivel_00/verificar_entorno.py
```

Resultado real, antes de instalar `gcloud`:

```text
[OK]    Python 3.14.7 (mínimo 3.10)
[OK]    git instalado
[OK]    Docker instalado
[OK]    Docker en marcha
[NIVEL 5] gcloud instalado (se necesita desde el nivel 5)

Entorno listo para la Parte 3 (Docker en tu equipo).
```

Con Docker Desktop cerrado, la cuarta línea es `[FALTA] Docker en marcha` y el programa termina con código `1`.

### Ejercicio del nivel 0

Archivo: `ejercicios/nivel_00/verificar_entorno.py`. `main()` ya viene resuelto: se completan las funciones que usa.

| TODO | Qué completar |
| --- | --- |
| **[1]** | `version_python`: la versión como texto, `"3.13.1"` |
| **[2]** | `python_compatible`: `True` si los dos primeros números alcanzan `VERSION_MINIMA` |
| **[3]** | `comando_disponible`: `True` si `shutil.which` encuentra el programa |
| **[4]** | `docker_en_marcha`: ejecutar `docker info` y responder según su código de salida, sin fallar si Docker no está instalado o no contesta |

```bash
pytest tests/test_nivel_00.py -v     # comprueba los TODO; cada fallo dice cuál revisar
python ejercicios/nivel_00/verificar_entorno.py
```

Los tests **simulan** Docker (sustituyen `shutil.which` y `subprocess.run` por versiones falsas), así que pasan aunque Docker esté cerrado: comprueban la lógica, no tu instalación. Para eso está el programa.

## Paso 6 – Instalar Google Cloud CLI e iniciar sesión

Solo se necesita para la Parte 4 en adelante.

1. Instalar la CLI. En Windows: `winget install --id Google.CloudSDK -e` (o el instalador de [cloud.google.com/sdk](https://cloud.google.com/sdk/docs/install)). Después, **abrir una terminal nueva** para que tome el `PATH` actualizado.
2. Iniciar sesión y elegir el proyecto:

```bash
gcloud init
```

`gcloud init` abre el navegador para iniciar sesión con tu cuenta de Google y después pregunta qué proyecto usar (o permite crear uno). Al final, intenta fijar una zona por defecto de **Compute Engine** (máquinas virtuales). En un proyecto nuevo esa API no está activa, y aparece un error como este (resultado real):

```text
Your current project has been set to: [how-to-mi-primer-cloud-run-job].

ERROR: (gcloud.compute.project-info.describe) [...] does not have permission to access projects instance
[how-to-mi-primer-cloud-run-job] (or it may not exist): Compute Engine API has not been used in project
how-to-mi-primer-cloud-run-job before or it is disabled. [...]
Not setting default zone/region (this feature makes it easier to use
[gcloud compute] by setting an appropriate default value for the
--zone and --region flag).
```

**No es un problema:** la sesión y el proyecto quedaron configurados, y el curso no usa Compute Engine. Se comprueba con:

```bash
gcloud config list
```

```text
[core]
account = tu-correo@gmail.com
project = how-to-mi-primer-cloud-run-job
```

Si hay que cambiar de proyecto más adelante: `gcloud config set project <ID_DEL_PROYECTO>`. Los scripts del curso usan siempre el proyecto activo de `gcloud`.

## Paso 7 – Activar la facturación del proyecto

Cloud Run y Artifact Registry solo se pueden activar en un proyecto con una **cuenta de facturación abierta** vinculada, aunque el uso quede en la capa gratuita (ver *Concepto 9*).

Comprobarlo:

```bash
gcloud billing projects describe how-to-mi-primer-cloud-run-job --format="value(billingEnabled)"
gcloud billing accounts list
```

Resultado real de un proyecto sin facturación, cuya única cuenta de facturación estaba cerrada (`OPEN = False`; el ID de la cuenta está cambiado):

```text
False
ACCOUNT_ID            NAME                      OPEN   MASTER_ACCOUNT_ID
012345-6789AB-CDEF01  Mi cuenta de facturación  False
```

Para resolverlo, en la consola: [console.cloud.google.com/billing](https://console.cloud.google.com/billing):

1. Reactivar la cuenta cerrada o crear una nueva (pide un medio de pago).
2. Vincularla al proyecto: *Facturación → Administrar proyectos de facturación*, o desde la terminal, con la cuenta ya abierta:

```bash
gcloud billing projects link <ID_DEL_PROYECTO> --billing-account=<ID_DE_LA_CUENTA>
```

3. Crear una **alerta de presupuesto** baja (por ejemplo, 1 USD o 1.000 CLP) en *Facturación → Presupuestos y alertas*: avisa por correo si el gasto pasa de esa cifra.

Los tres pasos, con lo que muestra cada comando, el cálculo de costos del curso y cómo crear el presupuesto desde la terminal, están en [docs/guia-de-facturacion-y-alertas.md](docs/guia-de-facturacion-y-alertas.md).

El script del nivel 5 comprueba la facturación antes de hacer nada y se detiene con un mensaje claro si no está activa.

---

# Parte 2 – Conceptos

## Concepto 1: Imagen y contenedor

| | Qué es | Analogía | Comando |
| --- | --- | --- | --- |
| **Imagen** | Un paquete de solo lectura con el sistema base, Python, las dependencias y tu programa | La receta ya preparada y congelada | `docker build` la crea |
| **Contenedor** | Una ejecución de una imagen: un proceso aislado con su propio sistema de archivos | Un plato servido de esa receta | `docker run` lo crea |

- De una imagen salen **muchos contenedores**, todos iguales al arrancar.
- Un contenedor **termina cuando termina su programa**. El de este curso escribe un saludo y termina: es justo lo que hace un *job*.
- La imagen se identifica por **repositorio:etiqueta**, por ejemplo `hola-mundo:basico`. Si no se indica etiqueta, Docker usa `latest`.

**¿Por qué un contenedor y no solo `python app.py`?** Porque la imagen lleva **todo** lo que el programa necesita (la versión exacta de Python, las librerías, la configuración). Se ejecuta igual en tu equipo, en el de un compañero y en Google Cloud.

## Concepto 2: Dockerfile y capas

El **Dockerfile** es la receta de la imagen: una instrucción por línea, que se ejecutan en orden.

| Instrucción | Qué hace |
| --- | --- |
| `FROM` | La imagen base de la que se parte (por ejemplo, `python:3.13-slim`) |
| `ENV` | Define variables de entorno dentro de la imagen |
| `WORKDIR` | La carpeta de trabajo: los comandos siguientes se ejecutan allí |
| `COPY` | Copia archivos de tu equipo a la imagen |
| `RUN` | Ejecuta un comando **al construir** la imagen (por ejemplo, instalar dependencias) |
| `ENTRYPOINT` | El programa que se ejecuta **al iniciar** cada contenedor |

**Capas y caché.** Cada instrucción crea una **capa**. Al reconstruir, Docker reutiliza las capas que no cambiaron (`CACHED`) hasta la primera que sí cambió; desde ahí, rehace todas. Por eso se copian primero las dependencias, que cambian poco, y al final el código, que cambia a menudo (ver el resultado real en el *Nivel 2*).

**El contexto de construcción.** En `docker build -t hola-mundo:basico solucion/nivel_02`, la carpeta del final es el **contexto**: lo único que `COPY` puede ver. El archivo `.dockerignore` excluye lo que no debe entrar (cachés de Python, archivos `.env`).

## Concepto 3: Variables de entorno

Una **variable de entorno** es un par `NOMBRE=valor` que el sistema le entrega a un programa al iniciarlo. Sirven para **configurar sin cambiar el código**: la misma imagen se comporta distinto según las variables.

| Dónde se define | Ejemplo | Cuándo se usa |
| --- | --- | --- |
| En la imagen (Dockerfile) | `ENV NOMBRE=PERICLES` | Valor por defecto, si nadie da otro |
| Al ejecutar el contenedor | `docker run -e NOMBRE="Juan Pérez" ...` | Sustituye al de la imagen |
| En un archivo | `docker run --env-file .env ...` | Varias variables a la vez |
| En el Cloud Run Job | `gcloud run jobs deploy ... --set-env-vars NOMBRE=Ana` | En Google Cloud (Parte 4) |

En Python se leen con `os.getenv("NOMBRE", "valor por defecto")`.

> **Las variables de entorno no son secretas.** Se ven con `docker inspect` y en la consola de Google Cloud. Las contraseñas y claves van en **Secret Manager** (nivel 10), y los archivos `.env` no se suben a git.

## Concepto 4: Código de salida

Todo programa termina con un número, su **código de salida**: `0` significa "terminó bien" y cualquier otro, "hubo un error". En Python, `sys.exit(n)` lo fija.

| Quién lo lee | Para qué |
| --- | --- |
| La terminal | `$LASTEXITCODE` (PowerShell) o `$?` (bash) |
| Docker | `docker ps -a` muestra `Exited (0)` o `Exited (1)` |
| Cloud Run Jobs | Si es distinto de 0, la tarea **falló** y Cloud Run la **reintenta** (nivel 8) |

Un programa que escribe "error" pero termina con `0` engaña a Cloud Run: la ejecución aparece como correcta.

## Concepto 5: Google Cloud: proyecto, facturación, APIs y región

| Pieza | Qué es |
| --- | --- |
| **Proyecto** | El contenedor de todo lo que creas en Google Cloud. Tiene un **ID** único (por ejemplo `mi-curso-cloud-run`) |
| **Cuenta de facturación** | Paga el uso del proyecto. Es obligatoria aunque el uso quede en la capa gratuita |
| **API** | Cada servicio (Cloud Run, Artifact Registry…) se **activa** por proyecto antes de usarlo |
| **Región** | El lugar donde se ejecuta y guarda cada recurso, por ejemplo `us-central1` o `southamerica-west1` (Santiago) |
| **gcloud** | La herramienta de línea de comandos de Google Cloud: lo que se hace en la consola web se puede hacer con `gcloud` |

## Concepto 6: Artifact Registry

El almacén privado de imágenes de tu proyecto. Una imagen subida a Artifact Registry tiene un nombre completo:

```text
us-central1-docker.pkg.dev / mi-proyecto / curso-cloud-run / hola-mundo : v1
└──── región + servicio ───┘ └─ proyecto ┘ └─ repositorio ─┘ └─ imagen ─┘ └ etiqueta
```

`docker push` la sube y Cloud Run la descarga desde allí al ejecutar el job.

## Concepto 7: Cloud Run: servicios y jobs

Cloud Run ejecuta contenedores sin que tengas que administrar servidores. Tiene dos modalidades:

| | **Servicio** (*Cloud Run service*) | **Job** (*Cloud Run job*) |
| --- | --- | --- |
| Para qué | Responder peticiones HTTP (una web, una API) | Ejecutar un trabajo que **termina**: un proceso por lotes, un informe, una migración |
| El programa | Escucha en un puerto y sigue en marcha | Hace su trabajo y termina con un código de salida |
| Se inicia | Cuando llega una petición | Cuando se ejecuta (`gcloud run jobs execute`), o según un horario |

Este curso usa **jobs**. Sus piezas:

```text
Job  (la definición: imagen, variables, número de tareas, reintentos…)
 └── Ejecución  (cada vez que se ejecuta el job)
      ├── Tarea 0   ← un contenedor
      ├── Tarea 1   ← otro contenedor, en paralelo (nivel 9)
      └── ...
```

## Concepto 8: Cuentas de servicio y permisos (IAM)

Una **cuenta de servicio** es una identidad para programas, no para personas. El job se ejecuta con una de ellas, y **IAM** decide qué puede hacer: leer un secreto, ejecutar otro job… En la Parte 5 se crea una cuenta propia para el job, con solo los permisos que necesita (*mínimo privilegio*).

## Concepto 9: Costos y capa gratuita

| Servicio | Capa gratuita (mensual, aproximada) | Uso del curso |
| --- | --- | --- |
| Cloud Run Jobs | 240.000 vCPU-segundos y 450.000 GiB-segundos | 9 ejecuciones con 16 tareas. Cada tarea se cobra con un mínimo de 1 minuto: menos del 1 % de la capa |
| Artifact Registry | 0,5 GB de almacenamiento | 4 imágenes que comparten la base `python:3.13-slim`: unos 43 MB en total |
| Secret Manager | Unas pocas versiones de secreto activas y miles de accesos | Un secreto |
| Cloud Scheduler | 3 jobs programados por cuenta de facturación | Una programación |

Las cifras exactas cambian: revisar la página de precios de cada servicio. En todo caso, **la Parte 6 borra lo creado**, y conviene crear una **alerta de presupuesto** en la consola (*Facturación → Presupuestos y alertas*). El cálculo detallado está en [docs/guia-de-facturacion-y-alertas.md](docs/guia-de-facturacion-y-alertas.md).

---

# Parte 3 – Docker en tu equipo

## Nivel 1 – Un programa Python listo para un contenedor

**Idea:** el programa que ejecutará el contenedor. Escribe un saludo y termina con un **código de salida**, que Docker y Cloud Run leen para saber si terminó bien.

Archivo `solucion/nivel_01/app.py`:

```python
import sys


# El texto que muestra el programa
def crear_saludo():
    return "Hola Mundo Docker"


# Programa principal: escribe el saludo y devuelve el código de salida (0 = todo bien)
def main():
    print(crear_saludo())
    return 0


# sys.exit entrega el código de salida al sistema: Docker y Cloud Run lo leen
# para saber si el programa terminó bien (0) o con un error (distinto de 0)
if __name__ == "__main__":
    sys.exit(main())
```

Puntos clave:

- **`main()` devuelve el código y `sys.exit()` lo entrega.** Si se escribe solo `main()`, el resultado se pierde y el programa termina siempre con `0`.
- **Funciones pequeñas:** `crear_saludo()` se puede probar sin ejecutar el programa entero, que es lo que hacen los tests.
- `if __name__ == "__main__":` hace que `main()` se ejecute al correr el archivo (`python app.py`), pero no cuando los tests lo importan.

Ejecutar (PowerShell):

```powershell
python solucion/nivel_01/app.py
$LASTEXITCODE
```

```text
Hola Mundo Docker
0
```

En bash, el código de salida se ve con `echo $?`.

### Lecciones del nivel 1

- **El código de salida es parte de la respuesta del programa.** Para Cloud Run es más importante que lo que se escribe en pantalla: decide si la tarea terminó bien o hay que reintentarla.
- **Lo que se escribe con `print` son los logs.** En el contenedor se ven con `docker logs`, y en Cloud Run, en Cloud Logging.

### Ejercicio del nivel 1

Archivo: `ejercicios/nivel_01/app.py`.

| TODO | Qué completar |
| --- | --- |
| **[1]** | `crear_saludo`: devolver `"Hola Mundo Docker"` |
| **[2]** | `main`: escribir el saludo y devolver `0` |
| **[3]** | Entregar el código de salida con `sys.exit(main())` |

```bash
pytest tests/test_nivel_01.py -v
python ejercicios/nivel_01/app.py
```

## Nivel 2 – El primer Dockerfile

**Idea:** la receta para empaquetar `app.py` en una imagen. La carpeta `nivel_02/` tiene el programa del nivel 1 ya resuelto, un `requirements.txt` sin dependencias y un `.dockerignore`.

Archivo `solucion/nivel_02/Dockerfile`:

```dockerfile
# Imagen base: Python 3.13 en su versión slim (Debian reducido, ~45 MB comprimida)
FROM python:3.13-slim

# 1. No generar archivos .pyc dentro del contenedor.
# 2. Escribir la salida al momento, sin búfer: los logs aparecen en tiempo real.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Carpeta de trabajo dentro de la imagen: los comandos siguientes se ejecutan aquí
WORKDIR /app

# Primero las dependencias: esta capa se reutiliza mientras requirements.txt no cambie
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Después el código, que cambia más a menudo
COPY app.py .

# El programa que se ejecuta al iniciar el contenedor (forma exec: una lista JSON)
ENTRYPOINT ["python", "app.py"]
```

Puntos clave:

- **`python:3.13-slim`**: Python oficial sobre un Debian reducido. La variante `slim` pesa mucho menos que la completa y basta para programas en Python puro.
- **`PYTHONUNBUFFERED=1`**: sin esta variable, Python guarda la salida en un búfer cuando no escribe en una terminal, y los logs pueden aparecer tarde o perderse si el contenedor termina con un error.
- **`--no-cache-dir`**: pip no guarda los paquetes descargados dentro de la imagen, que así pesa menos.
- **Forma exec** (`["python", "app.py"]`): Docker ejecuta `python` directamente, sin una terminal intermedia. Así el programa recibe las señales de parada y su código de salida llega intacto. La otra forma, `ENTRYPOINT python app.py`, pasa por `/bin/sh -c`.

Construir y ejecutar:

```bash
docker build -t hola-mundo:basico solucion/nivel_02
docker run --rm hola-mundo:basico
```

```text
Hola Mundo Docker
```

`--rm` elimina el contenedor al terminar: sin esa opción, cada ejecución deja un contenedor detenido (ver el *Nivel 4*).

**La caché, en la práctica.** Resultado real de `docker build` después de cambiar solo `app.py`:

```text
#6 [3/5] COPY requirements.txt .
#6 CACHED
#7 [2/5] WORKDIR /app
#7 CACHED
#8 [4/5] RUN pip install --no-cache-dir -r requirements.txt
#8 CACHED
#9 [5/5] COPY app.py .
#9 DONE 0.0s
```

Solo se rehízo el último paso. Si `COPY app.py` estuviera antes que `pip install`, cada cambio en el código volvería a instalar todas las dependencias.

En la primera construcción, pip muestra un aviso:

```text
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour
with the system package manager ...
```

Dentro de un contenedor no hay otros programas que se puedan romper, así que se puede ignorar.

### Resultados de las pruebas

| Prueba | Resultado |
| --- | --- |
| `docker build` la primera vez | ✅ Descarga `python:3.13-slim` y crea la imagen |
| `docker build` sin cambios | ✅ Todas las capas `CACHED`, en menos de un segundo |
| `docker build` tras cambiar `app.py` | ✅ Solo se rehace `COPY app.py` |
| `docker run --rm hola-mundo:basico` | ✅ `Hola Mundo Docker`, código de salida 0 |
| `docker image ls hola-mundo` | La imagen ocupa ~200 MB en el disco (~45 MB comprimida al subirla) |

### Lecciones del nivel 2

- **El orden del Dockerfile importa:** lo que cambia poco va arriba y lo que cambia a menudo, abajo.
- **La imagen es reproducible:** la misma receta produce la misma imagen en cualquier equipo con Docker.
- **El `.dockerignore` protege la imagen:** sin él, un `.env` con claves podría acabar copiado dentro.

### Ejercicio del nivel 2

Archivo: `ejercicios/nivel_02/Dockerfile`. Cada instrucción se escribe debajo de su comentario `TODO`.

| TODO | Qué completar |
| --- | --- |
| **[1]** | `FROM` con la imagen base `python:3.13-slim` |
| **[2]** | `ENV` con `PYTHONDONTWRITEBYTECODE=1` y `PYTHONUNBUFFERED=1` |
| **[3]** | `WORKDIR /app` |
| **[4]** | `COPY` de `requirements.txt` y `RUN pip install --no-cache-dir -r requirements.txt` |
| **[5]** | `COPY` de `app.py` |
| **[6]** | `ENTRYPOINT` en forma exec: `["python", "app.py"]` |

```bash
pytest tests/test_nivel_02.py -v
docker build -t hola-mundo:basico ejercicios/nivel_02
docker run --rm hola-mundo:basico
```

Los tests sin marca leen el Dockerfile como texto (qué instrucciones hay y en qué orden). El test `docker` construye la imagen y comprueba que el contenedor escribe `Hola Mundo Docker`.

## Nivel 3 – Variables de entorno

**Idea:** la misma imagen saluda a quien se le indique, con la variable de entorno `NOMBRE`. Si no se indica, usa el valor de la imagen; y si tampoco hay, `Mundo`.

Archivo `solucion/nivel_03/app.py`:

```python
import os
import sys


# El nombre que se usa si la variable de entorno NOMBRE no existe o está vacía
NOMBRE_POR_DEFECTO = "Mundo"


# Lee el nombre de la variable de entorno NOMBRE.
# strip() quita los espacios: "   " cuenta como vacía y se usa el valor por defecto.
def obtener_nombre():
    nombre = os.getenv("NOMBRE", "").strip()
    return nombre or NOMBRE_POR_DEFECTO


# El texto que muestra el programa
def crear_saludo(nombre):
    return f"Hola {nombre} al Mundo Docker con Variables de Entorno"


def main():
    print(crear_saludo(obtener_nombre()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

El Dockerfile (`solucion/nivel_03/Dockerfile`) es el del nivel 2 con una línea más:

```dockerfile
# Valor por defecto de NOMBRE dentro de la imagen.
# docker run -e NOMBRE=... (o --env-file) lo sustituye al ejecutar el contenedor.
ENV NOMBRE=PERICLES
```

Y `solucion/nivel_03/.env.ejemplo`, un archivo de variables:

```text
# Formato: una variable por línea, NOMBRE=valor, sin comillas ni espacios alrededor del =.
NOMBRE=María José
```

Puntos clave:

- **¿Por qué `strip()` y `or`?** `os.getenv("NOMBRE", "Mundo")` solo usa `"Mundo"` si la variable **no existe**. Con `-e NOMBRE=` la variable existe pero está vacía, y el saludo saldría como `Hola  al Mundo...`. Con `strip()` y `or`, vacía y ausente se tratan igual.
- **Tres niveles de valor:** el de `docker run -e`, si no el de la imagen (`ENV`), y si no el del código (`NOMBRE_POR_DEFECTO`).

Construir y ejecutar:

```bash
docker build -t hola-mundo:variables-env solucion/nivel_03
```

| Comando | Resultado real |
| --- | --- |
| `docker run --rm hola-mundo:variables-env` | `Hola PERICLES al Mundo Docker con Variables de Entorno` |
| `docker run --rm -e NOMBRE="Juan Pérez" hola-mundo:variables-env` | `Hola Juan Pérez al Mundo Docker con Variables de Entorno` |
| `docker run --rm --env-file solucion/nivel_03/.env.ejemplo hola-mundo:variables-env` | `Hola María José al Mundo Docker con Variables de Entorno` |
| `docker run --rm -e NOMBRE= hola-mundo:variables-env` | `Hola Mundo al Mundo Docker con Variables de Entorno` |
| `docker run --rm -e NOMBRE=Juan Perez hola-mundo:variables-env` | ❌ `docker: invalid reference format: repository name (library/Perez) must be lowercase` |

El último caso es un error típico: **sin comillas**, la terminal separa `Juan` y `Perez`, y Docker toma `Perez` como el nombre de la imagen. Un valor con espacios siempre va entre comillas.

También funciona sin Docker, porque `app.py` es Python normal:

```powershell
$env:NOMBRE = "Ana"
python solucion/nivel_03/app.py         # Hola Ana al Mundo Docker con Variables de Entorno
Remove-Item Env:NOMBRE
python solucion/nivel_03/app.py         # Hola Mundo al Mundo Docker con Variables de Entorno
```

### Lecciones del nivel 3

- **Una imagen, muchas configuraciones.** No hace falta reconstruir para cambiar el saludo: basta otra variable al ejecutar. En la Parte 4, el mismo mecanismo configura el Cloud Run Job.
- **Valor vacío y valor ausente no son lo mismo** para `os.getenv`: hay que decidir qué hacer con cada uno.
- **El archivo `.env` es local:** está en `.gitignore`. Por eso el repositorio trae `.env.ejemplo`, sin valores reales.

### Ejercicio del nivel 3

Archivos: `ejercicios/nivel_03/app.py` (TODO [1] y [2]) y `ejercicios/nivel_03/Dockerfile` (TODO [3]).

| TODO | Qué completar |
| --- | --- |
| **[1]** | `obtener_nombre`: leer `NOMBRE`; si no existe, está vacía o solo tiene espacios, devolver `NOMBRE_POR_DEFECTO` |
| **[2]** | `crear_saludo`: el texto con el nombre |
| **[3]** | En el Dockerfile: `ENV NOMBRE=PERICLES` |

```bash
pytest tests/test_nivel_03.py -v
docker build -t hola-mundo:variables-env ejercicios/nivel_03
docker run --rm -e NOMBRE="Tu Nombre" hola-mundo:variables-env
```

## Nivel 4 – Administrar contenedores e imágenes

**Idea:** un script de PowerShell que recorre el **ciclo de vida** de un contenedor. Es también el primer script del curso: los niveles 5 a 12 usan el mismo formato para los comandos de Google Cloud.

```text
docker build ──▶ imagen ──docker run (sin --rm)──▶ contenedor terminado (Exited)
                                                     │  docker ps -a: sigue existiendo
                                                     │  docker logs:  su salida, otra vez
                                                     ▼
                                                 docker rm ──▶ eliminado (la imagen se conserva)
```

La carpeta `nivel_04/` trae el programa y el Dockerfile del nivel 3, ya resueltos. Archivo `solucion/nivel_04/administrar.ps1`:

```powershell
$IMAGEN     = "hola-mundo:nivel4"
$CONTENEDOR = "hola-nivel4"

# Detiene el script si el último comando (docker, gcloud...) terminó con error
function Comprobar-Paso($descripcion) {
    if ($LASTEXITCODE -ne 0) { throw "Falló: $descripcion (código de salida $LASTEXITCODE)" }
}

# Si quedó un contenedor de una ejecución anterior, se elimina para poder reutilizar el nombre
if (docker ps -aq --filter "name=^$CONTENEDOR$") { docker rm -f $CONTENEDOR | Out-Null }

Write-Host "`n== 1. Construir la imagen $IMAGEN"
docker build -q -t $IMAGEN $PSScriptRoot
Comprobar-Paso "docker build"

Write-Host "`n== 2. Ejecutar un contenedor con nombre, sin --rm"
docker run --name $CONTENEDOR -e NOMBRE="Ana" $IMAGEN
Comprobar-Paso "docker run"

Write-Host "`n== 3. El contenedor terminó, pero sigue existiendo (Exited)"
docker ps -a --filter "name=$CONTENEDOR"
Comprobar-Paso "docker ps"

Write-Host "`n== 4. Su salida se puede leer otra vez"
docker logs $CONTENEDOR
Comprobar-Paso "docker logs"

Write-Host "`n== 5. Eliminar el contenedor (la imagen se conserva)"
docker rm $CONTENEDOR
Comprobar-Paso "docker rm"

Write-Host "`n== 6. Imágenes del curso y espacio que ocupa Docker"
docker image ls hola-mundo
Comprobar-Paso "docker image ls"
docker system df
Comprobar-Paso "docker system df"
```

Puntos clave:

- **`Comprobar-Paso`:** PowerShell **no se detiene** cuando un programa externo como `docker` o `gcloud` falla; solo deja el código de salida en `$LASTEXITCODE`. Esta función lo revisa después de cada comando y detiene el script con un mensaje claro. La versión bash (`administrar.sh`) usa `set -euo pipefail` para lo mismo.
- **`$PSScriptRoot`:** la carpeta del script. Así funciona desde cualquier carpeta en la que esté la terminal.
- **Sin `--rm`:** el contenedor sigue existiendo al terminar, y por eso se puede ver con `docker ps -a` y leer con `docker logs`.

Ejecutar:

```bash
powershell -ExecutionPolicy Bypass -File solucion/nivel_04/administrar.ps1
```

Resultado real:

```text
== 1. Construir la imagen hola-mundo:nivel4
sha256:6a8a8de03d2d3be984e64e31cb99c912c113bbe070fb99473e22ed7356351229

== 2. Ejecutar un contenedor con nombre, sin --rm
Hola Ana al Mundo Docker con Variables de Entorno

== 3. El contenedor terminó, pero sigue existiendo (Exited)
CONTAINER ID   IMAGE               COMMAND           CREATED                  STATUS                              PORTS     NAMES
1c8016cc399e   hola-mundo:nivel4   "python app.py"   Less than a second ago   Exited (0) Less than a second ago             hola-nivel4

== 4. Su salida se puede leer otra vez
Hola Ana al Mundo Docker con Variables de Entorno

== 5. Eliminar el contenedor (la imagen se conserva)
hola-nivel4

== 6. Imágenes del curso y espacio que ocupa Docker
REPOSITORY   TAG             IMAGE ID       CREATED              SIZE
hola-mundo   basico          5e2e445fd2de   12 seconds ago       202MB
hola-mundo   nivel4          6a8a8de03d2d   About a minute ago   202MB
hola-mundo   variables-env   b2eb233e05ac   About a minute ago   202MB
TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          4         1         1.935GB   247.3MB (12%)
...
```

`Exited (0)` es el código de salida del *Concepto 4*: el contenedor terminó bien.

**Otros comandos útiles:**

| Comando | Para qué |
| --- | --- |
| `docker ps` | Contenedores **en ejecución** (los de este curso terminan enseguida, así que casi nunca aparecen) |
| `docker ps -a` | Todos, también los terminados |
| `docker stop <nombre>` | Detener un contenedor que sigue en marcha |
| `docker container prune` | Eliminar **todos** los contenedores detenidos |
| `docker image rm hola-mundo:basico` | Eliminar una imagen (no se puede si un contenedor la usa) |
| `docker image prune` | Eliminar las imágenes sin etiqueta (`<none>`), restos de construcciones anteriores |
| `docker run --rm -it --entrypoint sh hola-mundo:basico` | Entrar al contenedor con una terminal, para mirar sus archivos (`exit` para salir) |

### Lecciones del nivel 4

- **Un contenedor terminado no desaparece solo.** Sin `--rm` se acumulan y ocupan disco: `docker ps -a` los muestra y `docker container prune` los limpia.
- **Los logs viven con el contenedor:** `docker logs` funciona hasta que se elimina. En Cloud Run, los logs se guardan aparte, en Cloud Logging.
- **En un script, cada comando externo se comprueba:** sin `Comprobar-Paso`, un `docker build` fallido dejaría seguir al script con una imagen antigua.

### Ejercicio del nivel 4

Archivo: `ejercicios/nivel_04/administrar.ps1`. Cada `throw "Completa el TODO [n]"` se sustituye por el comando.

| TODO | Qué completar |
| --- | --- |
| **[1]** | `docker run` con `--name $CONTENEDOR`, `-e NOMBRE="Ana"` y **sin** `--rm` |
| **[2]** | `docker ps -a --filter "name=$CONTENEDOR"` |
| **[3]** | `docker logs $CONTENEDOR` |
| **[4]** | `docker rm $CONTENEDOR` |
| **[5]** | `docker image ls hola-mundo` y `docker system df`, cada uno con su `Comprobar-Paso` |

```bash
pytest tests/test_nivel_04.py -v
powershell -ExecutionPolicy Bypass -File ejercicios/nivel_04/administrar.ps1
```

Los tests sin marca buscan cada comando en el script (sin contar los comentarios). El test `docker` ejecuta el script completo y comprueba que el saludo aparece dos veces (paso 2 y paso 4) y que al final el contenedor ya no existe.

---

# Parte 4 – Google Cloud

Los niveles 5 a 12 son scripts de PowerShell que llaman a `gcloud` y a `docker`. Todos empiezan cargando la configuración común, `config.ps1` (en la carpeta `solucion/` y en `ejercicios/`):

```powershell
$env:CLOUDSDK_CORE_DISABLE_PROMPTS = "1"

$PROYECTO    = (gcloud config get-value project 2>$null)
$REGION      = "us-central1"                    # o southamerica-west1 (Santiago)
$REPOSITORIO = "curso-cloud-run"                # repositorio de Artifact Registry
$REGISTRO    = "$REGION-docker.pkg.dev/$PROYECTO/$REPOSITORIO"
$VERSION     = "v1"                             # etiqueta de las imágenes

# El job del nivel 7 (lo usan también los niveles 11 y 12)
$JOB = "hola-mundo-job"

# Cuenta de servicio con la que se ejecutan los jobs (se crea en el nivel 5)
$CUENTA_JOB = "job-curso@$PROYECTO.iam.gserviceaccount.com"

# Detiene el script si el último comando (docker, gcloud...) terminó con error
function Comprobar-Paso($descripcion) {
    if ($LASTEXITCODE -ne 0) { throw "Falló: $descripcion (código de salida $LASTEXITCODE)" }
}

# True si el comando termina bien. Sirve para preguntar si un recurso ya existe:
#   if (-not (Existe-Recurso { gcloud run jobs describe $JOB --region $REGION })) { ...crearlo... }
# Así un script se puede ejecutar varias veces sin fallar porque algo "ya existe".
function Existe-Recurso([scriptblock]$comando) {
    & $comando *> $null
    return ($LASTEXITCODE -eq 0)
}

# Construye la imagen de una carpeta para linux/amd64 y la sube a Artifact Registry
# (lo que hace el nivel 6, en una función). Devuelve el nombre completo de la imagen.
#   $IMAGEN = Publicar-Imagen "reintentos" $PSScriptRoot
function Publicar-Imagen($nombre, $carpeta) {
    $imagen = "$REGISTRO/${nombre}:$VERSION"
    docker build -q --platform linux/amd64 -t $imagen $carpeta | Out-Host
    Comprobar-Paso "docker build $nombre"
    docker push -q $imagen | Out-Host
    Comprobar-Paso "docker push $nombre"
    return $imagen
}

if (-not $PROYECTO) {
    throw "gcloud no tiene proyecto: ejecuta  gcloud config set project <ID_DEL_PROYECTO>"
}
```

Puntos clave:

- **El proyecto sale de `gcloud`** (`gcloud config get-value project`), no está escrito en el archivo: así el curso funciona igual en cualquier proyecto.
- **`CLOUDSDK_CORE_DISABLE_PROMPTS=1`**: `gcloud` a veces pregunta (*"¿activar la API? (y/N)"*). Un script no puede contestar y se quedaría esperando, así que se desactivan las preguntas. Es como añadir `--quiet` a cada comando: **lo que se borra, se borra sin confirmar**.
- **`Existe-Recurso`**: ejecuta un comando en silencio y responde si terminó bien. Se usa para preguntar si algo ya existe antes de crearlo, y así cada script se puede **ejecutar varias veces** sin fallar con *"already exists"*.
- **`Publicar-Imagen`**: lo que enseña el nivel 6 (construir para `linux/amd64` y subir), en una función. La usan los niveles 8 a 10.
- La versión bash (`solucion/config.sh`) hace lo mismo para los scripts `.sh`.

> **Salidas reales.** Los resultados de los niveles 5 a 12 se obtuvieron ejecutando los scripts de `solucion/` en un proyecto nuevo, con `gcloud` 595 y Docker Desktop 29, el 13 de diciembre de 2026. Se cambiaron el número del proyecto, el ID de la cuenta de facturación y el correo; las líneas largas de progreso están acortadas con `[...]`.

## Nivel 5 – Preparar Google Cloud

**Idea:** dejar el proyecto listo para el resto del curso, en un script que se puede repetir: comprobar la facturación, fijar la región de Cloud Run, activar las APIs y crear la **cuenta de servicio** con la que se ejecutarán los jobs (*Concepto 8*).

Archivo `solucion/nivel_05/preparar_gcp.ps1`:

```powershell
. "$PSScriptRoot/../config.ps1"

Write-Host "`n== Proyecto: $PROYECTO   Región: $REGION"

Write-Host "`n== 1. ¿Tiene el proyecto la facturación activa?"
$facturacion = gcloud billing projects describe $PROYECTO --format="value(billingEnabled)"
Comprobar-Paso "gcloud billing projects describe"
if ($facturacion -ne "True") {
    throw "El proyecto $PROYECTO no tiene facturación activa: vincúlalo a una cuenta de facturación (Paso 7 de la guía)"
}
Write-Host "Facturación activa"

Write-Host "`n== 2. Región por defecto de Cloud Run"
gcloud config set run/region $REGION
Comprobar-Paso "gcloud config set run/region"

Write-Host "`n== 3. Activar las APIs del curso (la primera vez tarda hasta un minuto)"
gcloud services enable run.googleapis.com artifactregistry.googleapis.com iam.googleapis.com
Comprobar-Paso "gcloud services enable"

Write-Host "`n== 4. Cuenta de servicio con la que se ejecutarán los jobs"
if (-not (Existe-Recurso { gcloud iam service-accounts describe $CUENTA_JOB })) {
    gcloud iam service-accounts create job-curso --display-name="Jobs del curso Cloud Run"
    Comprobar-Paso "gcloud iam service-accounts create"
}
gcloud iam service-accounts describe $CUENTA_JOB --format="value(email)"
Comprobar-Paso "gcloud iam service-accounts describe"

Write-Host "`n== 5. APIs activas"
gcloud services list --enabled --format="value(config.name)" `
    --filter="config.name=(run.googleapis.com artifactregistry.googleapis.com iam.googleapis.com)"
Comprobar-Paso "gcloud services list"
```

Puntos clave:

- **Primero la facturación.** Sin ella, `gcloud services enable` falla con un error poco claro; el script lo detecta antes y lo explica.
- **`gcloud config set run/region`**: los comandos `gcloud run` usan esa región si no se indica `--region`. Aun así, los scripts la indican siempre, para que se lean sin depender de la configuración.
- **Tres APIs:** `run` (Cloud Run), `artifactregistry` (las imágenes) e `iam` (las cuentas de servicio). Los niveles 10 y 11 activan las suyas.
- **Una cuenta de servicio propia, `job-curso`, sin permisos.** Para escribir logs no necesita ninguno; en el nivel 10 recibe solo el permiso para leer **un** secreto. Si no se indica, Cloud Run usa la cuenta por defecto de Compute Engine, que suele tener permisos de editor sobre todo el proyecto.
- **El filtro `config.name=(a b c)`** compara de forma exacta. Con `:` en lugar de `=` la comparación es parcial: `storage.googleapis.com` también encontraría `bigquerystorage.googleapis.com` (comprobado).

Ejecutar:

```bash
powershell -ExecutionPolicy Bypass -File solucion/nivel_05/preparar_gcp.ps1
```

Resultado real **sin facturación**: el script se detiene en el paso 1, sin tocar nada.

```text
== Proyecto: how-to-mi-primer-cloud-run-job   Región: us-central1

== 1. ¿Tiene el proyecto la facturación activa?
El proyecto how-to-mi-primer-cloud-run-job no tiene facturación activa: vincúlalo a una cuenta de facturación (Paso 7 de la guía)
```

Resultado real **con la facturación activa** (primera ejecución):

```text
== Proyecto: how-to-mi-primer-cloud-run-job   Región: us-central1

== 1. ¿Tiene el proyecto la facturación activa?
Facturación activa

== 2. Región por defecto de Cloud Run
Updated property [run/region].

== 3. Activar las APIs del curso (la primera vez tarda hasta un minuto)
Operation "operations/acf.p2-123456789012-1d7148c4-0717-4e1d-98a2-811bccc939d0" finished successfully.

== 4. Cuenta de servicio con la que se ejecutarán los jobs
Created service account [job-curso].
Service account email: job-curso@how-to-mi-primer-cloud-run-job.iam.gserviceaccount.com
job-curso@how-to-mi-primer-cloud-run-job.iam.gserviceaccount.com

== 5. APIs activas
artifactregistry.googleapis.com
iam.googleapis.com
run.googleapis.com
```

El correo de la cuenta aparece dos veces: la primera la escribe `create` al crearla, y la segunda, el `describe` que viene después. Si ejecutas el script otra vez, el paso 4 ya no la crea (`Existe-Recurso`) y solo aparece la segunda línea. Los tests del nivel 5 (`pytest tests/test_nivel_05.py -v`) comprueban lo mismo que el paso 5: facturación, región, APIs y cuenta de servicio.

### Lecciones del nivel 5

- **Un script que se puede repetir** es mejor que una lista de comandos sueltos: si algo falla a medias, se corrige y se vuelve a ejecutar.
- **Comprobar las condiciones antes de actuar** (la facturación) da mensajes de error que se entienden.
- **Mínimo privilegio desde el principio:** cada job con una cuenta propia, con solo los permisos que necesita.

### Ejercicio del nivel 5

Archivo: `ejercicios/nivel_05/preparar_gcp.ps1`. Antes: Pasos 6 y 7 (sesión, proyecto y facturación).

| TODO | Qué completar |
| --- | --- |
| **[1]** | Guardar en `$facturacion` el resultado de `gcloud billing projects describe` y detener el script si no es `True` |
| **[2]** | `gcloud config set run/region $REGION` |
| **[3]** | `gcloud services enable` con las tres APIs |
| **[4]** | Crear la cuenta `job-curso` solo si no existe (`Existe-Recurso`) |

```bash
pytest tests/test_nivel_05.py -v
powershell -ExecutionPolicy Bypass -File ejercicios/nivel_05/preparar_gcp.ps1
pytest tests/test_nivel_05.py -v -m gcp      # después de ejecutarlo: comprueba el proyecto
```

## Nivel 6 – Subir la imagen a Artifact Registry

**Idea:** Cloud Run no puede leer las imágenes de tu equipo: hay que subirlas a un **repositorio** de Artifact Registry (*Concepto 6*). La carpeta `nivel_06/` trae el programa y el Dockerfile del nivel 3.

Archivo `solucion/nivel_06/subir_imagen.ps1`:

```powershell
. "$PSScriptRoot/../config.ps1"

# Nombre completo de la imagen: región-docker.pkg.dev/proyecto/repositorio/imagen:etiqueta
$IMAGEN = "$REGISTRO/hola-mundo:$VERSION"

Write-Host "`n== 1. Repositorio $REPOSITORIO en Artifact Registry"
if (-not (Existe-Recurso { gcloud artifacts repositories describe $REPOSITORIO --location=$REGION })) {
    gcloud artifacts repositories create $REPOSITORIO --repository-format=docker `
        --location=$REGION --description="Imagenes del curso Cloud Run Job"
    Comprobar-Paso "gcloud artifacts repositories create"
}
gcloud artifacts repositories describe $REPOSITORIO --location=$REGION --format="value(name)"
Comprobar-Paso "gcloud artifacts repositories describe"

Write-Host "`n== 2. Docker usa las credenciales de gcloud para $REGION-docker.pkg.dev"
gcloud auth configure-docker "$REGION-docker.pkg.dev"
Comprobar-Paso "gcloud auth configure-docker"

Write-Host "`n== 3. Construir la imagen para linux/amd64 (la arquitectura de Cloud Run)"
docker build --platform linux/amd64 -t $IMAGEN $PSScriptRoot
Comprobar-Paso "docker build"

Write-Host "`n== 4. Subir la imagen"
docker push $IMAGEN
Comprobar-Paso "docker push"

Write-Host "`n== 5. Imágenes del repositorio"
gcloud artifacts docker images list "$REGISTRO/hola-mundo" --include-tags
Comprobar-Paso "gcloud artifacts docker images list"
```

Puntos clave:

- **El nombre de la imagen dice adónde va:** `us-central1-docker.pkg.dev/<proyecto>/curso-cloud-run/hola-mundo:v1`. `docker push` la sube al servidor que aparece al principio del nombre.
- **`gcloud auth configure-docker`** registra a `gcloud` como *ayudante de credenciales* de Docker para ese servidor (en `~/.docker/config.json`). Sin esto, `docker push` responde `unauthenticated` o `denied`.
- **`--platform linux/amd64`**: Cloud Run ejecuta las imágenes en procesadores x86-64. Un equipo con procesador ARM (Mac con chip Apple, o un Windows ARM como el que se usó para escribir este curso) construye por defecto imágenes `arm64`, que Cloud Run no puede ejecutar. Docker Desktop construye la versión `amd64` emulando el procesador (resultado real en un equipo ARM64):

```text
> docker build --platform linux/amd64 -t prueba-amd64:v1 solucion/nivel_06
> docker image inspect prueba-amd64:v1 --format '{{.Os}}/{{.Architecture}}'
linux/amd64
> docker run --rm --platform linux/amd64 --entrypoint uname prueba-amd64:v1 -m
x86_64
```

Ejecutar (con Docker Desktop abierto):

```bash
powershell -ExecutionPolicy Bypass -File solucion/nivel_06/subir_imagen.ps1
```

Resultado real (primera ejecución; `[...]` marca líneas omitidas: el `build` muestra cada capa, y el `push`, cientos de líneas `Waiting` mientras sube):

```text
== 1. Repositorio curso-cloud-run en Artifact Registry
Create request issued for: [curso-cloud-run]
Waiting for operation [projects/how-to-mi-primer-cloud-run-job/locations/us-central1/operations/af525741-...] to complete...
...................................................done.
Created repository [curso-cloud-run].
Encryption: Google-managed key
Repository Size: 0.000MB
projects/how-to-mi-primer-cloud-run-job/locations/us-central1/repositories/curso-cloud-run

== 2. Docker usa las credenciales de gcloud para us-central1-docker.pkg.dev
Adding credentials for: us-central1-docker.pkg.dev
Docker configuration file updated.

== 3. Construir la imagen para linux/amd64 (la arquitectura de Cloud Run)
#0 building with "desktop-linux" instance using docker driver
[...]
#11 exporting to image
#11 exporting layers done
#11 exporting manifest sha256:b13bfd1230c8873e85696cf6d7bd001109016c68736d41141948b9cd2af58b14 done
#11 exporting config sha256:ffc5d7776eb98312ef6c7405637ac2b33e5bf9bef5aa38d4dcde956496ecd90d done
#11 exporting attestation manifest sha256:02311b466b238c213ac00161f03095d1d60fb44d29ffb1e2703da3018d75f3df 0.0s done
#11 exporting manifest list sha256:ab1f75046ae782e0b717b362b2f69f0152633b91d937f37576a7f0cec4b368b8 0.0s done
#11 naming to us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/hola-mundo:v1 done
#11 DONE 0.1s

== 4. Subir la imagen
The push refers to repository [us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/hola-mundo]
0a69011ed158: Waiting
[...]
a505ab2f84b6: Pushed
44136fa355b3: Pushed
[...]
4f4fb700ef54: Layer already exists
[...]
3b257888febe: Pushed
v1: digest: sha256:ab1f75046ae782e0b717b362b2f69f0152633b91d937f37576a7f0cec4b368b8 size: 856

== 5. Imágenes del repositorio
Listing items under project how-to-mi-primer-cloud-run-job, location us-central1, repository curso-cloud-run.

IMAGE                                                                                 DIGEST                                                                   TAGS  CREATE_TIME          UPDATE_TIME          SIZE
us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/hola-mundo  sha256:02311b466b238c213ac00161f03095d1d60fb44d29ffb1e2703da3018d75f3df        2026-12-13T19:10:33  2026-12-13T19:10:33  1557
us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/hola-mundo  sha256:ab1f75046ae782e0b717b362b2f69f0152633b91d937f37576a7f0cec4b368b8  v1    2026-12-13T19:10:35  2026-12-13T19:10:35
us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/hola-mundo  sha256:b13bfd1230c8873e85696cf6d7bd001109016c68736d41141948b9cd2af58b14        2026-12-13T19:10:33  2026-12-13T19:10:33  43064564
```

**¿Por qué tres filas, si se subió una sola imagen?** Docker Desktop guarda la imagen como un pequeño **índice** que apunta a sus partes, y `push` sube las tres. Se reconocen por el *digest* que mostró el `build`:

| Fila | Digest | Qué es | Tamaño |
| --- | --- | --- | --- |
| Con la etiqueta `v1` | `ab1f75…` (*manifest list*) | El **índice**: la lista de lo que contiene la imagen. Es lo que se descarga al pedir `hola-mundo:v1` | (no se muestra) |
| Sin etiqueta, ~43 MB | `b13bfd…` (*manifest*) | La imagen de verdad, para `linux/amd64`: las capas de `python:3.13-slim` y del programa | 43.064.564 bytes |
| Sin etiqueta, 1.557 bytes | `02311b…` (*attestation manifest*) | Una **constancia de construcción** (*provenance*): cómo y con qué se construyó la imagen | 1.557 bytes |

Las dos filas sin etiqueta no son imágenes viejas ni repetidas: forman parte de `v1`. El espacio ocupado en el repositorio es el de las capas, unos 43 MB, lejos de los 0,5 GB de la capa gratuita.

### Lecciones del nivel 6

- **Una imagen tiene arquitectura.** "Funciona en mi equipo" no garantiza que funcione en Cloud Run si el procesador es distinto.
- **Las etiquetas identifican versiones.** Subir otra vez `v1` la reemplaza; para conservar la anterior se usa otra etiqueta (`v2`).
- **El repositorio es privado:** solo las cuentas con permiso pueden descargar sus imágenes. Cloud Run las descarga con su propio *agente de servicio*, que ya tiene permiso dentro del mismo proyecto.

### Ejercicio del nivel 6

Archivo: `ejercicios/nivel_06/subir_imagen.ps1`. Antes: el nivel 5.

| TODO | Qué completar |
| --- | --- |
| **[1]** | Crear el repositorio `$REPOSITORIO` (formato `docker`, en `$REGION`) solo si no existe |
| **[2]** | `gcloud auth configure-docker "$REGION-docker.pkg.dev"` |
| **[3]** | `docker build --platform linux/amd64 -t $IMAGEN $PSScriptRoot` |
| **[4]** | `docker push $IMAGEN` |

```bash
pytest tests/test_nivel_06.py -v
powershell -ExecutionPolicy Bypass -File ejercicios/nivel_06/subir_imagen.ps1
```

## Nivel 7 – Crear y ejecutar el Cloud Run Job

**Idea:** el job es la **definición** (qué imagen, con qué variables, con qué cuenta); cada **ejecución** lo pone en marcha (*Concepto 7*). Se crea, se ejecuta, se le cambian las variables y se leen sus logs.

Archivo `solucion/nivel_07/crear_job.ps1`:

```powershell
. "$PSScriptRoot/../config.ps1"

$IMAGEN = "$REGISTRO/hola-mundo:$VERSION"

Write-Host "`n== 1. Crear (o actualizar) el job $JOB"
gcloud run jobs deploy $JOB --image=$IMAGEN --region=$REGION `
    --service-account=$CUENTA_JOB --set-env-vars="NOMBRE=Cloud Run"
Comprobar-Paso "gcloud run jobs deploy"

Write-Host "`n== 2. Ejecutarlo y esperar a que termine"
gcloud run jobs execute $JOB --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"

Write-Host "`n== 3. Cambiar las variables del job con variables.yaml, y ejecutarlo"
gcloud run jobs update $JOB --region=$REGION --env-vars-file="$PSScriptRoot/variables.yaml"
Comprobar-Paso "gcloud run jobs update"
gcloud run jobs execute $JOB --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"

Write-Host "`n== 4. Una ejecución con otro valor, sin cambiar el job"
gcloud run jobs execute $JOB --region=$REGION --update-env-vars="NOMBRE=Ejecucion puntual" --wait
Comprobar-Paso "gcloud run jobs execute --update-env-vars"

Write-Host "`n== 5. Las ejecuciones del job"
gcloud run jobs executions list --job=$JOB --region=$REGION --limit=5
Comprobar-Paso "gcloud run jobs executions list"

Write-Host "`n== 6. Los logs (Cloud Logging tarda unos segundos en recibirlos)"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB AND textPayload:*" `
    --freshness=15m --limit=10 --format="value(timestamp,textPayload)"
Comprobar-Paso "gcloud logging read"
```

Y `solucion/nivel_07/variables.yaml`:

```yaml
# Variables de entorno del job, para:
#   gcloud run jobs update <job> --env-vars-file variables.yaml
# Sustituye TODAS las variables del job: las que no estén aquí se borran.
# Formato YAML: una variable por línea,  NOMBRE: valor
NOMBRE: Alumnos del curso
```

Puntos clave:

- **`deploy` crea o actualiza** el job: el script se puede repetir. (`gcloud run jobs create` falla si el job ya existe.)
- **`--wait`**: sin esta opción, `execute` vuelve en cuanto la ejecución **empieza**, y su código de salida no dice si el programa terminó bien. Con `--wait`, `gcloud` termina con error si la ejecución falla.
- **Tres formas de dar variables:**

| Opción | Efecto |
| --- | --- |
| `deploy --set-env-vars="NOMBRE=..."` | Fija las variables del job (sustituye todas) |
| `update --env-vars-file=variables.yaml` | Igual, desde un archivo YAML. Las variables que no están en el archivo **se borran** |
| `execute --update-env-vars="NOMBRE=..."` | Cambia una variable **solo para esa ejecución**; el job no cambia |

- **Los logs están en Cloud Logging**, no en el contenedor (que ya no existe). El filtro `resource.type=cloud_run_job AND resource.labels.job_name=...` selecciona los del job, y `textPayload:*` deja solo los que tienen texto: sin él aparecen además líneas vacías, que son registros de auditoría de Google (`system_event`), y con `--limit=10` pueden desplazar a los saludos. Tardan unos segundos en llegar: por eso la pausa de 20 segundos.

Ejecutar:

```bash
powershell -ExecutionPolicy Bypass -File solucion/nivel_07/crear_job.ps1
```

Resultado real (primera ejecución; `[...]` marca líneas omitidas, y las filas de puntos de *Starting execution*, que son cientos de caracteres, están acortadas):

```text
== 1. Crear (o actualizar) el job hola-mundo-job
Deploying container to Cloud Run job [hola-mundo-job] in project [how-to-mi-primer-cloud-run-job] region [us-central1]
Creating job...
Done.
Job [hola-mundo-job] has successfully been deployed.

To execute this job, use:
gcloud run jobs execute hola-mundo-job

== 2. Ejecutarlo y esperar a que termine
Creating execution...
Provisioning resources..................done
Starting execution.................................[...]...done
Running execution.............................................done
Done.
Execution [hola-mundo-job-4xhbr] has successfully completed.

View details about this execution by running:
gcloud run jobs executions describe hola-mundo-job-4xhbr

Or visit https://console.cloud.google.com/run/jobs/executions/details/us-central1/hola-mundo-job-4xhbr?project=123456789012

== 3. Cambiar las variables del job con variables.yaml, y ejecutarlo
Updating Cloud Run job [hola-mundo-job] in project [how-to-mi-primer-cloud-run-job] region [us-central1]
Updating job...
Done.
Job [hola-mundo-job] has successfully been updated.
[...]
Execution [hola-mundo-job-9pt5h] has successfully completed.
[...]

== 4. Una ejecución con otro valor, sin cambiar el job
Creating execution...
[...]
Execution [hola-mundo-job-ps6q8] has successfully completed.
[...]

== 5. Las ejecuciones del job
   JOB             EXECUTION             REGION       RUNNING  COMPLETE  CREATED                  RUN BY
✔  hola-mundo-job  hola-mundo-job-ps6q8  us-central1  0        1 / 1     2026-12-13 22:14:32 UTC  tu-correo@gmail.com
✔  hola-mundo-job  hola-mundo-job-9pt5h  us-central1  0        1 / 1     2026-12-13 22:13:09 UTC  tu-correo@gmail.com
✔  hola-mundo-job  hola-mundo-job-4xhbr  us-central1  0        1 / 1     2026-12-13 22:12:04 UTC  tu-correo@gmail.com

== 6. Los logs (Cloud Logging tarda unos segundos en recibirlos)
2026-12-13T22:15:51.702706Z	Container called exit(0).
2026-12-13T22:15:51.636533Z	Hola Ejecucion puntual al Mundo Docker con Variables de Entorno
2026-12-13T22:14:22.171522Z	Container called exit(0).
2026-12-13T22:14:22.139469Z	Hola Alumnos del curso al Mundo Docker con Variables de Entorno
2026-12-13T22:12:55.080129Z	Container called exit(0).
2026-12-13T22:12:55.037269Z	Hola Cloud Run al Mundo Docker con Variables de Entorno
```

Cómo leerlo:

- **Cada ejecución tardó entre uno y dos minutos**, casi todo en *Starting execution*: Cloud Run prepara una máquina y descarga la imagen. El programa en sí corre en menos de un segundo. Por eso los jobs convienen para tareas que se lanzan de vez en cuando, no para responder al instante (eso es un *servicio*, *Concepto 7*).
- **Las tres variables funcionaron:** `Cloud Run` (de `--set-env-vars`), `Alumnos del curso` (de `variables.yaml`) y `Ejecucion puntual` (de `--update-env-vars`, solo en esa ejecución).
- **`Container called exit(0).`** es la línea que escribe Cloud Run al terminar el contenedor: el código de salida 0 del *Concepto 4*. Por eso la columna `COMPLETE` dice `1 / 1`.
- **Los logs salen del más nuevo al más antiguo.**
- La imagen subida en el nivel 6 incluye un índice y una *attestation* (las tres filas del listado), y Cloud Run la ejecuta sin problemas.

**En la consola web:** *Cloud Run → Jobs → hola-mundo-job* muestra las ejecuciones, sus tareas y sus logs. Lo que hace el script se puede hacer también desde allí.

### Lecciones del nivel 7

- **La misma imagen del nivel 3**, sin cambios, ahora corre en Google Cloud: las variables de entorno la configuran.
- **Definición y ejecución son cosas distintas:** se puede ejecutar muchas veces el mismo job, y cada ejecución queda registrada con su resultado.
- **`--env-vars-file` reemplaza, `--update-env-vars` añade o cambia:** confundirlos borra variables sin querer.

### Ejercicio del nivel 7

Archivos: `ejercicios/nivel_07/crear_job.ps1` (TODO [1], [2], [4] y [5]) y `ejercicios/nivel_07/variables.yaml` (TODO [3]). Antes: el nivel 6.

| TODO | Qué completar |
| --- | --- |
| **[1]** | `gcloud run jobs deploy` con la imagen, la región, la cuenta `$CUENTA_JOB` y `NOMBRE=Cloud Run` |
| **[2]** | `gcloud run jobs execute ... --wait` |
| **[3]** | En `variables.yaml`: `NOMBRE: Alumnos del curso` |
| **[4]** | `gcloud run jobs update ... --env-vars-file=...` y otra ejecución |
| **[5]** | `gcloud logging read` con el filtro del job |

```bash
pytest tests/test_nivel_07.py -v
powershell -ExecutionPolicy Bypass -File ejercicios/nivel_07/crear_job.ps1
```

---

# Parte 5 – Más allá del hola mundo

Cada nivel de esta parte tiene su propio programa (`app.py`, con TODO) y su propio job. Los programas se pueden probar en tu equipo con Docker, **simulando** las variables que pone Cloud Run; después, el script los sube y los ejecuta en Google Cloud.

## Nivel 8 – Reintentos y códigos de salida

**Idea:** si una tarea termina con un código distinto de 0 (*Concepto 4*), Cloud Run la **reintenta**, hasta `--max-retries` veces. El programa de este nivel falla a propósito en los primeros intentos para verlo.

Cloud Run le dice a cada intento qué número es en la variable `CLOUD_RUN_TASK_ATTEMPT` (0, 1, 2...). `FALLOS_SIMULADOS` dice cuántos intentos deben fallar.

Archivo `solucion/nivel_08/app.py`:

```python
import os
import sys


# Lee una variable de entorno como número entero.
# Si no existe, está vacía o no es un número, devuelve el valor por defecto.
def leer_entero(nombre, por_defecto=0):
    valor = os.getenv(nombre, "").strip()
    try:
        return int(valor) if valor else por_defecto
    except ValueError:
        return por_defecto


# True si este intento debe fallar: los primeros `fallos_simulados` intentos fallan.
# Los intentos se cuentan desde 0: con 2 fallos simulados, fallan el 0 y el 1.
def debe_fallar(intento, fallos_simulados):
    return intento < fallos_simulados


def main():
    # Cloud Run indica en CLOUD_RUN_TASK_ATTEMPT el número de intento de la tarea (0, 1, 2...)
    intento = leer_entero("CLOUD_RUN_TASK_ATTEMPT")
    fallos = leer_entero("FALLOS_SIMULADOS")

    if debe_fallar(intento, fallos):
        # Los errores van a stderr: Cloud Run los guarda aparte, en el log run.googleapis.com/stderr
        print(f"Intento {intento}: error simulado ({fallos} fallos programados)", file=sys.stderr)
        return 1

    print(f"Intento {intento}: trabajo terminado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

Probarlo con Docker, simulando tres intentos con 2 fallos (resultado real):

```bash
docker build -t curso-nivel08 solucion/nivel_08
docker run --rm -e CLOUD_RUN_TASK_ATTEMPT=0 -e FALLOS_SIMULADOS=2 curso-nivel08
```

| `CLOUD_RUN_TASK_ATTEMPT` | Salida | Código |
| --- | --- | --- |
| 0 | `Intento 0: error simulado (2 fallos programados)` (en stderr) | 1 |
| 1 | `Intento 1: error simulado (2 fallos programados)` (en stderr) | 1 |
| 2 | `Intento 2: trabajo terminado` | 0 |

Archivo `solucion/nivel_08/reintentos.ps1`:

```powershell
. "$PSScriptRoot/../config.ps1"

$JOB_REINTENTOS = "reintentos-job"

Write-Host "`n== 1. Construir y subir la imagen reintentos:$VERSION"
$IMAGEN = Publicar-Imagen "reintentos" $PSScriptRoot

Write-Host "`n== 2. Crear el job: hasta 3 reintentos por tarea, 2 fallos simulados"
gcloud run jobs deploy $JOB_REINTENTOS --image=$IMAGEN --region=$REGION `
    --service-account=$CUENTA_JOB --max-retries=3 --task-timeout=60s `
    --set-env-vars="FALLOS_SIMULADOS=2"
Comprobar-Paso "gcloud run jobs deploy"

Write-Host "`n== 3. Ejecutarlo: los intentos 0 y 1 fallan, el 2 termina bien"
gcloud run jobs execute $JOB_REINTENTOS --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"

Write-Host "`n== 4. Una ejecución con 5 fallos: 1 intento + 3 reintentos no alcanzan"
gcloud run jobs execute $JOB_REINTENTOS --region=$REGION --update-env-vars="FALLOS_SIMULADOS=5" --wait
if ($LASTEXITCODE -ne 0) {
    Write-Host "La ejecución falló, como se esperaba: la tarea agotó sus reintentos (código $LASTEXITCODE)"
} else {
    throw "La ejecución debía fallar: revisa --max-retries y FALLOS_SIMULADOS"
}

Write-Host "`n== 5. Las ejecuciones del job"
gcloud run jobs executions list --job=$JOB_REINTENTOS --region=$REGION --limit=2
Comprobar-Paso "gcloud run jobs executions list"

Write-Host "`n== 6. Los logs de todos los intentos (del más nuevo al más antiguo)"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_REINTENTOS AND textPayload:*" `
    --freshness=15m --limit=14 --format="value(timestamp,severity,textPayload)"
Comprobar-Paso "gcloud logging read"
```

Puntos clave:

- **`--max-retries=3`**: cada tarea puede intentarse hasta 4 veces (1 + 3 reintentos). Con 2 fallos simulados, el intento 2 termina bien y la ejecución es correcta.
- **Con 5 fallos, los reintentos no alcanzan:** la ejecución falla, y `gcloud run jobs execute --wait` termina con error. El script lo **espera**: por eso, en ese paso, no usa `Comprobar-Paso`, sino que revisa `$LASTEXITCODE` al revés.
- **`--task-timeout=60s`**: un intento que tarda más se detiene y cuenta como fallido. Evita que un programa colgado consuma recursos sin fin (el valor por defecto es 10 minutos).
- **stdout y stderr van a logs distintos:** Cloud Run guarda lo que el programa escribe con `print(...)` en el log `run.googleapis.com/stdout`, y lo de `print(..., file=sys.stderr)`, en `run.googleapis.com/stderr`. Ninguno de los dos lleva gravedad (la columna sale vacía): la que sí la tiene es la línea que añade Cloud Run al terminar, `Container called exit(1).` como `WARNING` y `exit(0)` como `INFO`. Para ver solo los errores del programa se filtra por el nombre del log:

```bash
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=reintentos-job AND logName:stderr" --freshness=30m --format="value(timestamp,textPayload)"
```

- **`--limit=14`**: las dos ejecuciones suman 7 intentos (3 + 4), y cada intento deja 2 líneas.

Resultado real (primera ejecución; `[...]` marca líneas omitidas: el detalle del `push`, los avisos de `deploy` y `execute` iguales a los del nivel 7, y las filas de puntos acortadas). La ejecución con 5 fallos tardó unos 6 minutos: cada intento vuelve a arrancar el contenedor.

```text
== 1. Construir y subir la imagen reintentos:v1
sha256:219f4774a2ffdb69d5b41ddf78a7bdd65e15f69eeaae5ed0517e3a3d49d30cbf
us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/reintentos:v1

== 2. Crear el job: hasta 3 reintentos por tarea, 2 fallos simulados
Deploying container to Cloud Run job [reintentos-job] in project [how-to-mi-primer-cloud-run-job] region [us-central1]
Creating job...
Done.
Job [reintentos-job] has successfully been deployed.
[...]

== 3. Ejecutarlo: los intentos 0 y 1 fallan, el 2 termina bien
Creating execution...
Provisioning resources..............................done
Starting execution...........[...]
Running execution............[...]
Done.
Execution [reintentos-job-bvsjz] has successfully completed.
[...]

== 4. Una ejecución con 5 fallos: 1 intento + 3 reintentos no alcanzan
Creating execution...
Provisioning resources..................done
Starting execution...........[...]
Running execution............[...]
Executing job failed
ERROR: (gcloud.run.jobs.execute) The execution failed.

View details about this execution by running:
gcloud run jobs executions describe reintentos-job-7r4qs
[...]
La ejecución falló, como se esperaba: la tarea agotó sus reintentos (código 1)

== 5. Las ejecuciones del job
   JOB             EXECUTION             REGION       RUNNING  COMPLETE  CREATED                  RUN BY
X  reintentos-job  reintentos-job-7r4qs  us-central1  0        0 / 1     2026-12-13 22:23:41 UTC  tu-correo@gmail.com
✔  reintentos-job  reintentos-job-bvsjz  us-central1  0        1 / 1     2026-12-13 22:19:37 UTC  tu-correo@gmail.com

== 6. Los logs de todos los intentos (del más nuevo al más antiguo)
2026-12-13T22:29:13.971833Z	WARNING	Container called exit(1).
2026-12-13T22:29:13.954016Z		Intento 3: error simulado (5 fallos programados)
2026-12-13T22:27:47.323483Z	WARNING	Container called exit(1).
2026-12-13T22:27:47.262322Z		Intento 2: error simulado (5 fallos programados)
2026-12-13T22:26:16.551646Z	WARNING	Container called exit(1).
2026-12-13T22:26:16.497496Z		Intento 1: error simulado (5 fallos programados)
2026-12-13T22:24:50.497276Z	WARNING	Container called exit(1).
2026-12-13T22:24:50.472685Z		Intento 0: error simulado (5 fallos programados)
2026-12-13T22:23:23.604962Z	INFO	Container called exit(0).
2026-12-13T22:23:23.562396Z		Intento 2: trabajo terminado
2026-12-13T22:21:55.392831Z	WARNING	Container called exit(1).
2026-12-13T22:21:55.346841Z		Intento 1: error simulado (2 fallos programados)
2026-12-13T22:20:24.769510Z	WARNING	Container called exit(1).
2026-12-13T22:20:24.716116Z		Intento 0: error simulado (2 fallos programados)
```

Cómo leerlo:

- **El `ERROR` del paso 4 es el resultado esperado:** `gcloud` termina con código 1 porque la ejecución falló, y el script lo comprueba al revés (si **no** fallara, se detendría con un error).
- **`COMPLETE 0 / 1`** con una `X`: la única tarea de esa ejecución agotó sus 4 intentos.
- **Los intentos se ven en los logs:** `Intento 0, 1, 2…` es la variable `CLOUD_RUN_TASK_ATTEMPT`. Entre uno y otro pasa más de un minuto: Cloud Run arranca un contenedor nuevo para cada reintento.
- **La columna de gravedad está vacía en las líneas del programa** y tiene `WARNING`/`INFO` en las de Cloud Run (ver *Puntos clave*).

### Lecciones del nivel 8

- **El código de salida es la señal de fallo:** un programa que informa un error pero termina con 0 no se reintenta.
- **Los reintentos sirven para fallos pasajeros** (una red que no responde, un servicio ocupado). Si el error se repite siempre, reintentar solo gasta tiempo y dinero.
- **El programa debe poder repetirse sin efectos dobles** (*idempotencia*): si el intento 0 escribió la mitad de un archivo antes de fallar, el intento 1 no debe duplicarla.

### Ejercicio del nivel 8

Archivos: `ejercicios/nivel_08/app.py` (TODO [1] a [3]) y `ejercicios/nivel_08/reintentos.ps1` (TODO [4] y [5]).

| TODO | Qué completar |
| --- | --- |
| **[1]** | `leer_entero`: la variable como entero, con valor por defecto si no existe, está vacía o no es un número |
| **[2]** | `debe_fallar`: `True` para los primeros `fallos_simulados` intentos |
| **[3]** | `main`: el error en stderr con código 1, o el éxito en stdout con código 0 |
| **[4]** | `gcloud run jobs deploy` con `--max-retries=3`, `--task-timeout=60s` y `FALLOS_SIMULADOS=2` |
| **[5]** | La ejecución con `FALLOS_SIMULADOS=5`, que debe fallar, y la comprobación al revés |

```bash
pytest tests/test_nivel_08.py -v
powershell -ExecutionPolicy Bypass -File ejercicios/nivel_08/reintentos.ps1
```

## Nivel 9 – Tareas en paralelo

**Idea:** una ejecución puede tener **varias tareas** que corren a la vez, cada una en su contenedor. Es la forma de procesar mucho trabajo en menos tiempo: diez archivos repartidos entre tres tareas.

Cloud Run le dice a cada tarea quién es: `CLOUD_RUN_TASK_INDEX` (0, 1, 2...) y `CLOUD_RUN_TASK_COUNT` (el total). Con eso, cada una elige su parte.

Archivo `solucion/nivel_09/app.py`:

```python
import os
import sys


# El trabajo que se reparte: diez archivos de ejemplo
ARCHIVOS = [f"factura_{numero:03}.pdf" for numero in range(1, 11)]


# Qué tarea soy y cuántas hay. Cloud Run lo indica en dos variables:
#   CLOUD_RUN_TASK_INDEX: el número de esta tarea (0, 1, 2...)
#   CLOUD_RUN_TASK_COUNT: el número total de tareas de la ejecución
# Fuera de Cloud Run no existen: el programa se comporta como una única tarea.
def leer_tarea():
    indice = int(os.getenv("CLOUD_RUN_TASK_INDEX", "0"))
    total = int(os.getenv("CLOUD_RUN_TASK_COUNT", "1"))
    return indice, total


# Los elementos que le tocan a una tarea: uno de cada `total`, empezando por `indice`.
# Con 10 elementos y 3 tareas: la 0 recibe 4, la 1 recibe 3 y la 2 recibe 3.
def repartir(elementos, indice, total):
    return elementos[indice::total]


def main():
    indice, total = leer_tarea()
    mios = repartir(ARCHIVOS, indice, total)

    print(f"Tarea {indice + 1} de {total}: procesa {len(mios)} archivos")
    for archivo in mios:
        print(f"  Tarea {indice + 1}: {archivo} procesado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

Probarlo con Docker, simulando las tres tareas (resultado real):

```bash
docker build -t curso-nivel09 solucion/nivel_09
docker run --rm -e CLOUD_RUN_TASK_INDEX=0 -e CLOUD_RUN_TASK_COUNT=3 curso-nivel09
```

```text
Tarea 1 de 3: procesa 4 archivos
  Tarea 1: factura_001.pdf procesado
  Tarea 1: factura_004.pdf procesado
  Tarea 1: factura_007.pdf procesado
  Tarea 1: factura_010.pdf procesado
Tarea 2 de 3: procesa 3 archivos
  Tarea 2: factura_002.pdf procesado
  Tarea 2: factura_005.pdf procesado
  Tarea 2: factura_008.pdf procesado
Tarea 3 de 3: procesa 3 archivos
  Tarea 3: factura_003.pdf procesado
  Tarea 3: factura_006.pdf procesado
  Tarea 3: factura_009.pdf procesado
```

(las tres ejecuciones juntas, con `CLOUD_RUN_TASK_INDEX` = 0, 1 y 2). Sin las variables, una sola tarea procesa los 10 archivos.

Archivo `solucion/nivel_09/paralelo.ps1`:

```powershell
. "$PSScriptRoot/../config.ps1"

$JOB_PARALELO = "paralelo-job"

Write-Host "`n== 1. Construir y subir la imagen paralelo:$VERSION"
$IMAGEN = Publicar-Imagen "paralelo" $PSScriptRoot

Write-Host "`n== 2. Crear el job: 3 tareas por ejecución, las 3 a la vez"
gcloud run jobs deploy $JOB_PARALELO --image=$IMAGEN --region=$REGION `
    --service-account=$CUENTA_JOB --tasks=3 --parallelism=3
Comprobar-Paso "gcloud run jobs deploy"

Write-Host "`n== 3. Ejecutarlo y esperar a que terminen las 3 tareas"
gcloud run jobs execute $JOB_PARALELO --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"

Write-Host "`n== 4. Los logs de las tres tareas, en orden"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_PARALELO AND textPayload:*" `
    --freshness=15m --limit=20 --order=asc --format="value(textPayload)"
Comprobar-Paso "gcloud logging read"
```

Puntos clave:

- **`--tasks=3`**: cuántas tareas tiene cada ejecución. **`--parallelism=3`**: cuántas pueden correr a la vez (con `--parallelism=1`, irían una detrás de otra).
- **`elementos[indice::total]`** reparte sin coordinación: cada tarea calcula su parte por su cuenta, y entre todas cubren cada elemento exactamente una vez.
- **La ejecución termina bien solo si todas las tareas terminan bien.** Cada tarea se reintenta por separado (nivel 8).
- **`--order=asc`** muestra los logs del más antiguo al más nuevo. Como las tareas corren a la vez, sus líneas pueden aparecer mezcladas.

Resultado real (primera ejecución; `[...]` marca líneas omitidas y las filas de puntos acortadas):

```text
== 1. Construir y subir la imagen paralelo:v1
sha256:4fc34549b9e3458c6577cafbf7e0502ed48088cfcb36194fb015dcd2df181014
us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/paralelo:v1

== 2. Crear el job: 3 tareas por ejecución, las 3 a la vez
Deploying container to Cloud Run job [paralelo-job] in project [how-to-mi-primer-cloud-run-job] region [us-central1]
Creating job...
Done.
Job [paralelo-job] has successfully been deployed.
[...]

== 3. Ejecutarlo y esperar a que terminen las 3 tareas
Creating execution...
Provisioning resources.............................done
Starting execution...........[...]
Running execution.........................................................done
Done.
Execution [paralelo-job-4rkw8] has successfully completed.
[...]

== 4. Los logs de las tres tareas, en orden
Tarea 3 de 3: procesa 3 archivos
  Tarea 3: factura_003.pdf procesado
  Tarea 3: factura_006.pdf procesado
  Tarea 3: factura_009.pdf procesado
Tarea 2 de 3: procesa 3 archivos
  Tarea 2: factura_002.pdf procesado
  Tarea 2: factura_005.pdf procesado
  Tarea 2: factura_008.pdf procesado
Container called exit(0).
Container called exit(0).
Tarea 1 de 3: procesa 4 archivos
  Tarea 1: factura_001.pdf procesado
  Tarea 1: factura_004.pdf procesado
  Tarea 1: factura_007.pdf procesado
  Tarea 1: factura_010.pdf procesado
Container called exit(0).
```

Cómo leerlo:

- **Cada factura aparece una sola vez**, y entre las tres tareas están las diez: la 1 procesó cuatro (`001, 004, 007, 010`) y las otras dos, tres cada una.
- **Las tareas corrieron a la vez:** la tarea 3 terminó antes que la 1, aunque `--order=asc` ordena por hora. Con `--parallelism=1` correrían una detrás de otra, y cada una sumaría su propio arranque al tiempo total.
- **La ejecución entera tardó unos dos minutos**, casi lo mismo que una sola tarea del nivel 7: el paralelismo divide el trabajo sin sumar los tiempos de arranque.
- `gcloud run jobs executions list --job=paralelo-job` muestra `COMPLETE 3 / 3`: las tres tareas terminaron bien.

### Lecciones del nivel 9

- **Paralelizar es repartir bien:** el programa debe saber qué parte le toca sin hablar con las demás tareas.
- **Cada tarea es independiente:** no comparten memoria ni archivos. Si tienen que juntar resultados, los escriben en un lugar común (Cloud Storage, una base de datos).
- **Más tareas no siempre es mejor:** cada una arranca un contenedor, y eso lleva unos segundos.

### Ejercicio del nivel 9

Archivos: `ejercicios/nivel_09/app.py` (TODO [1] a [3]) y `ejercicios/nivel_09/paralelo.ps1` (TODO [4] y [5]).

| TODO | Qué completar |
| --- | --- |
| **[1]** | `leer_tarea`: `(indice, total)` de las variables, con `(0, 1)` si no existen |
| **[2]** | `repartir`: uno de cada `total`, empezando por `indice` |
| **[3]** | `main`: la línea de resumen y una línea por archivo |
| **[4]** | `gcloud run jobs deploy` con `--tasks=3` y `--parallelism=3` |
| **[5]** | `gcloud run jobs execute ... --wait` |

```bash
pytest tests/test_nivel_09.py -v
powershell -ExecutionPolicy Bypass -File ejercicios/nivel_09/paralelo.ps1
```

## Nivel 10 – Secretos con Secret Manager

**Idea:** una contraseña o clave de API **no** va en una variable de entorno normal (*Concepto 3*): se guarda en **Secret Manager**, solo la cuenta del job puede leerla, y Cloud Run se la entrega al programa al iniciar.

```text
Secret Manager: clave-api ──(permiso: secretAccessor para job-curso)──▶ Cloud Run
                                                                          │
                                                              variable CLAVE_API
                                                                          ▼
                                                                   app.py (la enmascara)
```

Archivo `solucion/nivel_10/app.py`:

```python
import os
import sys


# Oculta un valor secreto para poder mostrarlo en los logs:
# deja ver los dos primeros caracteres y cambia el resto por asteriscos.
# Los valores de 4 caracteres o menos se ocultan por completo.
def enmascarar(valor):
    if len(valor) <= 4:
        return "*" * len(valor)
    return valor[:2] + "*" * (len(valor) - 2)


def main():
    # Cloud Run entrega el secreto como una variable de entorno más (--set-secrets)
    clave = os.getenv("CLAVE_API", "").strip()

    if not clave:
        print("Falta la variable CLAVE_API: el job necesita el secreto", file=sys.stderr)
        return 1

    # Nunca se escribe el secreto completo: los logs los pueden leer otras personas
    print(f"Clave recibida: {enmascarar(clave)} ({len(clave)} caracteres)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

Probarlo con Docker (resultado real):

| Comando | Salida | Código |
| --- | --- | --- |
| `docker run --rm -e CLAVE_API=abcdef123 curso-nivel10` | `Clave recibida: ab******* (9 caracteres)` | 0 |
| `docker run --rm curso-nivel10` | `Falta la variable CLAVE_API: el job necesita el secreto` (en stderr) | 1 |

Archivo `solucion/nivel_10/secreto.ps1`:

```powershell
. "$PSScriptRoot/../config.ps1"

$JOB_SECRETO = "secreto-job"
$SECRETO     = "clave-api"

Write-Host "`n== 1. Construir y subir la imagen secreto:$VERSION"
$IMAGEN = Publicar-Imagen "secreto" $PSScriptRoot

Write-Host "`n== 2. Activar la API de Secret Manager"
gcloud services enable secretmanager.googleapis.com
Comprobar-Paso "gcloud services enable"

Write-Host "`n== 3. Crear el secreto $SECRETO con su primer valor (si no existe)"
if (-not (Existe-Recurso { gcloud secrets describe $SECRETO })) {
    gcloud secrets create $SECRETO --replication-policy=automatic
    Comprobar-Paso "gcloud secrets create"

    $valor = $env:CLAVE_API_CURSO
    if (-not $valor) { $valor = "curso-" + [guid]::NewGuid().ToString("N").Substring(0, 16) }
    # El valor va en un archivo temporal, sin salto de línea al final, que se borra enseguida
    $archivo = New-TemporaryFile
    [IO.File]::WriteAllText($archivo.FullName, $valor)
    gcloud secrets versions add $SECRETO --data-file=$($archivo.FullName)
    $codigo = $LASTEXITCODE
    Remove-Item $archivo.FullName
    if ($codigo -ne 0) { throw "Falló: gcloud secrets versions add" }
}

Write-Host "`n== 4. Permiso para que la cuenta del job lea el secreto (y nada más)"
gcloud secrets add-iam-policy-binding $SECRETO `
    --member="serviceAccount:$CUENTA_JOB" --role="roles/secretmanager.secretAccessor"
Comprobar-Paso "gcloud secrets add-iam-policy-binding"

Write-Host "`n== 5. Crear el job: el secreto llega como la variable CLAVE_API"
gcloud run jobs deploy $JOB_SECRETO --image=$IMAGEN --region=$REGION `
    --service-account=$CUENTA_JOB --set-secrets="CLAVE_API=${SECRETO}:latest"
Comprobar-Paso "gcloud run jobs deploy"

Write-Host "`n== 6. Ejecutarlo y ver sus logs (la clave aparece enmascarada)"
gcloud run jobs execute $JOB_SECRETO --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_SECRETO AND textPayload:*" `
    --freshness=15m --limit=5 --format="value(timestamp,textPayload)"
Comprobar-Paso "gcloud logging read"
```

Puntos clave:

- **Un secreto tiene versiones.** `gcloud secrets create` crea el contenedor y `gcloud secrets versions add`, cada valor. `:latest` usa siempre la última; para cambiar la clave se añade otra versión, sin tocar el job.
- **El valor nunca aparece en la línea de comandos ni en el historial:** se escribe en un archivo temporal **sin salto de línea al final** (un salto de línea formaría parte de la clave) y el archivo se borra enseguida. En bash, entra por la entrada estándar (`--data-file=-`).
- **El permiso se da sobre el secreto, no sobre el proyecto:** `job-curso` puede leer `clave-api` y ningún otro secreto.
- **`--set-secrets="CLAVE_API=clave-api:latest"`**: para el programa es una variable de entorno más; no necesita librerías de Google.
- **Nunca se escribe el secreto en los logs:** los puede leer cualquiera con acceso al proyecto. Por eso `enmascarar`.

Resultado real (primera ejecución, sin la variable `CLAVE_API_CURSO`: el script genera una clave al azar; `[...]` marca líneas omitidas):

```text
== 1. Construir y subir la imagen secreto:v1
sha256:ee74d97f6e02e9cdfcfc6c54929cdef621d61d0af72a6f6c3078360b0aca3671
us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/secreto:v1

== 2. Activar la API de Secret Manager
Operation "operations/acat.p2-123456789012-1c28d60c-2a51-4c28-9e3b-5ee406bcc512" finished successfully.

== 3. Crear el secreto clave-api con su primer valor (si no existe)
Created secret [clave-api].
Created version [1] of the secret [clave-api].

== 4. Permiso para que la cuenta del job lea el secreto (y nada más)
Updated IAM policy for secret [clave-api].
bindings:
- members:
  - serviceAccount:job-curso@how-to-mi-primer-cloud-run-job.iam.gserviceaccount.com
  role: roles/secretmanager.secretAccessor
etag: BwZii53gsrw=
version: 1

== 5. Crear el job: el secreto llega como la variable CLAVE_API
Deploying container to Cloud Run job [secreto-job] in project [how-to-mi-primer-cloud-run-job] region [us-central1]
Creating job...
Done.
Job [secreto-job] has successfully been deployed.
[...]

== 6. Ejecutarlo y ver sus logs (la clave aparece enmascarada)
Creating execution...
[...]
Execution [secreto-job-hbdsv] has successfully completed.
[...]
2026-12-13T22:41:13.954728Z	Container called exit(0).
2026-12-13T22:41:13.908894Z	Clave recibida: cu******************** (22 caracteres)
```

Cómo leerlo:

- **El paso 4 muestra la política del secreto:** un solo miembro, `job-curso`, con un solo rol, `secretAccessor`. Es todo lo que puede hacer esa cuenta en el proyecto.
- **La clave llegó al programa** como la variable `CLAVE_API`, y en los logs solo se ven sus dos primeras letras.
- **22 caracteres** es justo `curso-` (6) más 16 al azar: el archivo temporal no añadió un salto de línea (si lo hubiera hecho, serían 23 y la clave no coincidiría con la verdadera).
- Si ejecutas el script otra vez, el paso 3 no escribe nada (el secreto ya existe) y la clave sigue siendo la misma.

### Lecciones del nivel 10

- **Secretos fuera del código, de la imagen y de git:** la imagen se puede compartir sin exponer claves.
- **Mínimo privilegio, en la práctica:** una cuenta de servicio por job, con permiso solo sobre lo que usa.
- **Rotar una clave** es añadir una versión: la siguiente ejecución del job ya la usa.

### Ejercicio del nivel 10

Archivos: `ejercicios/nivel_10/app.py` (TODO [1] y [2]) y `ejercicios/nivel_10/secreto.ps1` (TODO [3] a [6]).

| TODO | Qué completar |
| --- | --- |
| **[1]** | `enmascarar`: los dos primeros caracteres y asteriscos (todo asteriscos si son 4 o menos) |
| **[2]** | `main`: leer `CLAVE_API`; error en stderr con código 1 si falta, o la confirmación enmascarada |
| **[3]** | Activar `secretmanager.googleapis.com` |
| **[4]** | Crear el secreto solo si no existe, y añadirle su valor (el bloque viene escrito como comentario) |
| **[5]** | `gcloud secrets add-iam-policy-binding` con `roles/secretmanager.secretAccessor` para `$CUENTA_JOB` |
| **[6]** | `gcloud run jobs deploy` con `--set-secrets="CLAVE_API=${SECRETO}:latest"` |

```bash
pytest tests/test_nivel_10.py -v
powershell -ExecutionPolicy Bypass -File ejercicios/nivel_10/secreto.ps1
```

## Nivel 11 – Ejecución programada con Cloud Scheduler

**Idea:** que el job del nivel 7 se ejecute **solo**, cada hora. **Cloud Scheduler** llama a la API de Cloud Run a la hora indicada, como lo haría `gcloud run jobs execute`, identificándose con una cuenta de servicio propia.

```text
Cloud Scheduler ──"0 * * * *"──▶ POST .../jobs/hola-mundo-job:run ──▶ Cloud Run: nueva ejecución
   (programador-curso, con roles/run.invoker sobre el job)
```

Archivo `solucion/nivel_11/programar.ps1`:

```powershell
. "$PSScriptRoot/../config.ps1"

$PROGRAMACION       = "hola-mundo-cada-hora"
$CUENTA_PROGRAMADOR = "programador-curso@$PROYECTO.iam.gserviceaccount.com"
# La dirección de la API de Cloud Run que ejecuta el job (lo mismo que gcloud run jobs execute)
$URI_EJECUTAR = "https://$REGION-run.googleapis.com/apis/run.googleapis.com/v1/namespaces/$PROYECTO/jobs/${JOB}:run"

Write-Host "`n== 1. Activar la API de Cloud Scheduler"
gcloud services enable cloudscheduler.googleapis.com
Comprobar-Paso "gcloud services enable"

Write-Host "`n== 2. Cuenta de servicio del programador (si no existe)"
if (-not (Existe-Recurso { gcloud iam service-accounts describe $CUENTA_PROGRAMADOR })) {
    gcloud iam service-accounts create programador-curso --display-name="Programador del curso Cloud Run"
    Comprobar-Paso "gcloud iam service-accounts create"
}

Write-Host "`n== 3. Permiso para ejecutar el job $JOB (y solo ese job)"
gcloud run jobs add-iam-policy-binding $JOB --region=$REGION `
    --member="serviceAccount:$CUENTA_PROGRAMADOR" --role="roles/run.invoker"
Comprobar-Paso "gcloud run jobs add-iam-policy-binding"

Write-Host "`n== 4. Programar el job: cada hora, en punto (hora de Chile)"
if (-not (Existe-Recurso { gcloud scheduler jobs describe $PROGRAMACION --location=$REGION })) {
    gcloud scheduler jobs create http $PROGRAMACION --location=$REGION `
        --schedule="0 * * * *" --time-zone="America/Santiago" `
        --uri=$URI_EJECUTAR --http-method=POST `
        --oauth-service-account-email=$CUENTA_PROGRAMADOR
    Comprobar-Paso "gcloud scheduler jobs create http"
}

Write-Host "`n== 5. Forzar una ejecución ahora, sin esperar a la hora en punto"
$antes = Get-Date
gcloud scheduler jobs run $PROGRAMACION --location=$REGION
Comprobar-Paso "gcloud scheduler jobs run"

Write-Host "`n== 6. Esperar a que el programador lance el job (puede tardar unos minutos)"
# Cada 15 segundos, hasta 5 minutos: ¿hizo el programador un intento después del run?
$lanzado = $false
for ($espera = 0; $espera -lt 300; $espera += 15) {
    Start-Sleep -Seconds 15
    $intento = gcloud scheduler jobs describe $PROGRAMACION --location=$REGION --format="value(lastAttemptTime)"
    if ($intento -and ([datetime]$intento -gt $antes)) { $lanzado = $true; break }
}
if ($lanzado) {
    Write-Host "El programador lanzó el job (a los $($espera + 15) segundos)"
} else {
    Write-Host "Todavía no lo lanza: revisa en unos minutos con  gcloud run jobs executions list --job=$JOB"
}

Write-Host "`n== 7. Las últimas ejecuciones del job"
gcloud run jobs executions list --job=$JOB --region=$REGION --limit=3
Comprobar-Paso "gcloud run jobs executions list"

Write-Host "`nPara pausar la programación:  gcloud scheduler jobs pause $PROGRAMACION --location=$REGION"
```

Puntos clave:

- **El horario es una expresión *cron*** de cinco campos: minuto, hora, día del mes, mes y día de la semana.

| Expresión | Significado |
| --- | --- |
| `0 * * * *` | Al minuto 0 de cada hora |
| `30 8 * * 1-5` | A las 8:30, de lunes a viernes |
| `0 3 1 * *` | A las 3:00 del día 1 de cada mes |

- **`--time-zone="America/Santiago"`**: sin zona horaria, el horario se interpreta en UTC, y el cambio de horario de verano lo desplazaría.
- **Otra cuenta de servicio, con un solo permiso:** `programador-curso` puede ejecutar `hola-mundo-job` (`roles/run.invoker` sobre ese job) y nada más. Es distinta de `job-curso`, la cuenta **con la que corre** el job.
- **`gcloud scheduler jobs run`** fuerza una ejecución ahora, para probar sin esperar a la hora en punto. Responde enseguida y sin escribir nada: solo **encarga** el intento. El programador lo hace después, a veces en segundos y a veces en unos minutos (la primera vez, recién creada la programación, tardó unos 4). Por eso el paso 6 no espera un tiempo fijo: pregunta cada 15 segundos por `lastAttemptTime`, la hora del último intento, hasta que sea posterior al `run`.
- **Para detenerlo** sin borrarlo: `gcloud scheduler jobs pause`; para reanudarlo: `gcloud scheduler jobs resume`.

Resultado real de la **primera ejecución**, pasos 1 a 4 (crea la programación):

```text
== 1. Activar la API de Cloud Scheduler
Operation "operations/acf.p2-123456789012-c52449fc-d5c1-46d1-8eae-719d4a013a90" finished successfully.

== 2. Cuenta de servicio del programador (si no existe)
Created service account [programador-curso].
Service account email: programador-curso@how-to-mi-primer-cloud-run-job.iam.gserviceaccount.com

== 3. Permiso para ejecutar el job hola-mundo-job (y solo ese job)
Updated IAM policy for job [hola-mundo-job].
bindings:
- members:
  - serviceAccount:programador-curso@how-to-mi-primer-cloud-run-job.iam.gserviceaccount.com
  role: roles/run.invoker
etag: BwZii6vVx9Y=
version: 1

== 4. Programar el job: cada hora, en punto (hora de Chile)
attemptDeadline: 180s
httpTarget:
  headers:
    User-Agent: Google-Cloud-Scheduler
  httpMethod: POST
  oauthToken:
    scope: https://www.googleapis.com/auth/cloud-platform
    serviceAccountEmail: programador-curso@how-to-mi-primer-cloud-run-job.iam.gserviceaccount.com
  uri: https://us-central1-run.googleapis.com/apis/run.googleapis.com/v1/namespaces/how-to-mi-primer-cloud-run-job/jobs/hola-mundo-job:run
name: projects/how-to-mi-primer-cloud-run-job/locations/us-central1/jobs/hola-mundo-cada-hora
retryConfig:
  maxBackoffDuration: 3600s
  maxDoublings: 5
  maxRetryDuration: 0s
  minBackoffDuration: 5s
schedule: 0 * * * *
scheduleTime: '2026-12-13T23:00:00Z'
state: ENABLED
status:
  code: -1
timeZone: America/Santiago
userUpdateTime: '2026-12-13T22:44:54.894407Z'
```

Resultado real de una **segunda ejecución**, pasos 5 a 7 (los pasos 1 a 4 ya no crean nada: los recursos existen):

```text
== 5. Forzar una ejecución ahora, sin esperar a la hora en punto

== 6. Esperar a que el programador lance el job (puede tardar unos minutos)
El programador lanzó el job (a los 15 segundos)

== 7. Las últimas ejecuciones del job
   JOB             EXECUTION             REGION       RUNNING  COMPLETE  CREATED                  RUN BY
…  hola-mundo-job  hola-mundo-job-7486j  us-central1  0        0 / 1     2026-12-13 22:50:41 UTC  programador-curso@how-to-mi-primer-cloud-run-job.iam.gserviceaccount.com
✔  hola-mundo-job  hola-mundo-job-sxfqt  us-central1  0        1 / 1     2026-12-13 22:48:56 UTC  programador-curso@how-to-mi-primer-cloud-run-job.iam.gserviceaccount.com
✔  hola-mundo-job  hola-mundo-job-ps6q8  us-central1  0        1 / 1     2026-12-13 22:14:32 UTC  tu-correo@gmail.com

Para pausar la programación:  gcloud scheduler jobs pause hola-mundo-cada-hora --location=us-central1
```

Cómo leerlo:

- **`scheduleTime`** es el próximo disparo: `23:00 UTC`, que son las 20:00 en Santiago en verano. **`status: code: -1`** significa que todavía no ha hecho ningún intento.
- **`uri`** es la dirección que llama el programador: la API de Cloud Run para **ejecutar** el job (`:run`). La llama con un token de `programador-curso` (`oauthToken`).
- **`RUN BY`** cambia: las ejecuciones del nivel 7 las lanzaste tú, y las nuevas, `programador-curso`. La de arriba todavía está corriendo (`…`, `0 / 1`).
- Lo que se ve en el paso 6 es el caso rápido. En la primera ejecución, el primer intento del programador llegó unos 4 minutos después del `run`.

### Lecciones del nivel 11

- **Un job + un horario = un proceso automático**, sin servidores encendidos esperando: entre ejecución y ejecución no hay nada corriendo ni cobrando.
- **Quién ejecuta y con qué permisos corre son dos identidades distintas:** el programador solo puede iniciar el job; el job, con su propia cuenta, hace el trabajo.
- **Una programación olvidada sigue ejecutándose.** La Parte 6 la borra.

### Ejercicio del nivel 11

Archivo: `ejercicios/nivel_11/programar.ps1`. Antes: el nivel 7.

| TODO | Qué completar |
| --- | --- |
| **[1]** | Activar `cloudscheduler.googleapis.com` |
| **[2]** | Crear la cuenta `programador-curso` solo si no existe |
| **[3]** | `gcloud run jobs add-iam-policy-binding` con `roles/run.invoker` para el programador |
| **[4]** | `gcloud scheduler jobs create http` con el horario, la zona horaria, la URI y la cuenta, solo si no existe |
| **[5]** | `gcloud scheduler jobs run` |

```bash
pytest tests/test_nivel_11.py -v
powershell -ExecutionPolicy Bypass -File ejercicios/nivel_11/programar.ps1
```

---

# Parte 6 – Limpieza

## Nivel 12 – Borrar lo creado en Google Cloud

**Idea:** al terminar el curso, borrar todo lo que se creó, en orden inverso: primero lo que **usa** otras cosas (la programación usa el job; el job usa la imagen y el secreto) y al final lo que **es usado**.

Archivo `solucion/nivel_12/limpiar.ps1`:

```powershell
. "$PSScriptRoot/../config.ps1"

$PROGRAMACION = "hola-mundo-cada-hora"
$JOBS         = @($JOB, "reintentos-job", "paralelo-job", "secreto-job")
$SECRETO      = "clave-api"
$CUENTAS      = @($CUENTA_JOB, "programador-curso@$PROYECTO.iam.gserviceaccount.com")

Write-Host "`n== Se borrará lo creado por el curso en el proyecto $PROYECTO ($REGION)"

Write-Host "`n== 1. La programación de Cloud Scheduler (nivel 11)"
if (Existe-Recurso { gcloud scheduler jobs describe $PROGRAMACION --location=$REGION }) {
    gcloud scheduler jobs delete $PROGRAMACION --location=$REGION
    Comprobar-Paso "gcloud scheduler jobs delete"
}

Write-Host "`n== 2. Los jobs de Cloud Run (niveles 7 a 10)"
foreach ($nombreJob in $JOBS) {
    if (Existe-Recurso { gcloud run jobs describe $nombreJob --region=$REGION }) {
        gcloud run jobs delete $nombreJob --region=$REGION
        Comprobar-Paso "gcloud run jobs delete $nombreJob"
    }
}

Write-Host "`n== 3. El secreto (nivel 10)"
if (Existe-Recurso { gcloud secrets describe $SECRETO }) {
    gcloud secrets delete $SECRETO
    Comprobar-Paso "gcloud secrets delete"
}

Write-Host "`n== 4. Las cuentas de servicio (niveles 5 y 11)"
foreach ($cuenta in $CUENTAS) {
    if (Existe-Recurso { gcloud iam service-accounts describe $cuenta }) {
        gcloud iam service-accounts delete $cuenta
        Comprobar-Paso "gcloud iam service-accounts delete $cuenta"
    }
}

Write-Host "`n== 5. El repositorio de Artifact Registry, con todas sus imágenes (nivel 6)"
if (Existe-Recurso { gcloud artifacts repositories describe $REPOSITORIO --location=$REGION }) {
    gcloud artifacts repositories delete $REPOSITORIO --location=$REGION
    Comprobar-Paso "gcloud artifacts repositories delete"
}

Write-Host "`n== 6. Las imágenes del curso en tu equipo"
$locales = docker image ls --format "{{.Repository}}:{{.Tag}}" |
    Where-Object { $_ -like "hola-mundo:*" -or $_ -like "$REGION-docker.pkg.dev/$PROYECTO/*" }
foreach ($imagen in $locales) { docker image rm $imagen | Out-Null; Write-Host "Borrada $imagen" }

Write-Host "`n== 7. Lo que queda: debería estar todo vacío"
gcloud run jobs list --region=$REGION
gcloud artifacts repositories list --location=$REGION

Write-Host "`nLas APIs activadas siguen activas, pero no cuestan nada si no se usan."
Write-Host "Para borrar el proyecto entero:  gcloud projects delete $PROYECTO"
```

Puntos clave:

- **Cada borrado comprueba antes si el recurso existe:** el script funciona aunque no se hayan hecho todos los niveles, y se puede repetir.
- **Sin confirmación:** `config.ps1` desactiva las preguntas de `gcloud`. Conviene leer el script antes de ejecutarlo.
- **`$nombreJob` y no `$job`:** en PowerShell las variables **no distinguen mayúsculas**, así que `$job` sería la misma variable que `$JOB` (el job del nivel 7) y la pisaría.
- **Borrar el repositorio borra sus imágenes.** Es lo único del curso que ocupa almacenamiento de forma permanente.
- **Las APIs quedan activas**, pero no cuestan nada si no se usan. Para no dejar rastro: `gcloud projects delete <proyecto>` borra el proyecto entero (se puede recuperar durante 30 días).

Ejecutar:

```bash
powershell -ExecutionPolicy Bypass -File solucion/nivel_12/limpiar.ps1
pytest tests/test_nivel_12.py -v -m gcp      # comprueba que no queda nada
```

Resultado real:

```text
== Se borrará lo creado por el curso en el proyecto how-to-mi-primer-cloud-run-job (us-central1)

== 1. La programación de Cloud Scheduler (nivel 11)
Deleted job [hola-mundo-cada-hora].

== 2. Los jobs de Cloud Run (niveles 7 a 10)
Deleting [hola-mundo-job]...
.........done.
Deleted job [hola-mundo-job].
Deleting [reintentos-job]...
..........[...]..........done.
Deleted job [reintentos-job].
Deleting [paralelo-job]...
.........done.
Deleted job [paralelo-job].
Deleting [secreto-job]...
.........done.
Deleted job [secreto-job].

== 3. El secreto (nivel 10)
Deleted secret [clave-api].

== 4. Las cuentas de servicio (niveles 5 y 11)
deleted service account [job-curso@how-to-mi-primer-cloud-run-job.iam.gserviceaccount.com]
deleted service account [programador-curso@how-to-mi-primer-cloud-run-job.iam.gserviceaccount.com]

== 5. El repositorio de Artifact Registry, con todas sus imágenes (nivel 6)
Delete request issued for: [curso-cloud-run]
Waiting for operation [projects/how-to-mi-primer-cloud-run-job/locations/us-central1/operations/d4a9541c-...] to complete...
..........done.
Deleted repository [curso-cloud-run].

== 6. Las imágenes del curso en tu equipo
Borrada us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/secreto:v1
Borrada us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/paralelo:v1
Borrada us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/reintentos:v1
Borrada us-central1-docker.pkg.dev/how-to-mi-primer-cloud-run-job/curso-cloud-run/hola-mundo:v1
Borrada hola-mundo:basico
Borrada hola-mundo:variables-env
Borrada hola-mundo:nivel4

== 7. Lo que queda: debería estar todo vacío
Listed 0 items.
Listing items under project how-to-mi-primer-cloud-run-job, location us-central1.

Listed 0 items.

Las APIs activadas siguen activas, pero no cuestan nada si no se usan.
Para borrar el proyecto entero:  gcloud projects delete how-to-mi-primer-cloud-run-job
```

Y los tests:

```text
tests/test_nivel_12.py::test_gcp_no_quedan_jobs PASSED
tests/test_nivel_12.py::test_gcp_no_queda_el_repositorio PASSED
tests/test_nivel_12.py::test_gcp_no_quedan_cuentas PASSED
```

Cómo leerlo:

- **El paso 6 borra también las imágenes de la Parte 3** (`hola-mundo:basico`, `variables-env`, `nivel4`). Después, `docker image ls` ya no muestra ninguna imagen del curso. Lo que sí queda es la **caché de construcción** (las capas de `python:3.13-slim` y de cada paso del Dockerfile, que hacen rápido el siguiente `build`); para liberar también ese espacio: `docker builder prune`.
- **`gcloud iam service-accounts list`** todavía muestra una cuenta, `<número>-compute@developer.gserviceaccount.com`. No la creó el curso: Google la crea al activar Cloud Run, y es la que usaría un job sin `--service-account`. No cuesta nada.
- **El presupuesto de la [guía de facturación](docs/guia-de-facturacion-y-alertas.md) sigue activo**, y no hace falta borrarlo: no cuesta nada y seguirá avisando si aparece un cargo.

> Después de la limpieza, los tests `gcp` de los niveles 5 a 11 fallan (lo que comprueban ya no existe), y los del nivel 12 pasan. Es lo esperado.

### Lecciones del nivel 12

- **Limpiar es parte del trabajo:** en la nube, lo que se olvida encendido o guardado se sigue pagando.
- **El orden importa:** borrar primero lo que depende de otras cosas evita errores y recursos huérfanos.
- **Una alerta de presupuesto** (Paso 7) avisa si algo se quedó sin borrar.

### Ejercicio del nivel 12

Archivo: `ejercicios/nivel_12/limpiar.ps1`.

| TODO | Qué completar |
| --- | --- |
| **[1]** | Recorrer `$JOBS` con `foreach ($nombreJob in $JOBS)` y borrar cada job que exista |
| **[2]** | Borrar el secreto si existe |
| **[3]** | Recorrer `$CUENTAS` y borrar cada cuenta de servicio que exista |
| **[4]** | Borrar el repositorio si existe |

```bash
pytest tests/test_nivel_12.py -v -m "not gcp"
powershell -ExecutionPolicy Bypass -File ejercicios/nivel_12/limpiar.ps1
pytest tests/test_nivel_12.py -v -m gcp
```

---

# Parte 7 – Solución de problemas

| Síntoma | Causa | Solución |
| --- | --- | --- |
| `open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified` | Docker Desktop está cerrado | Abrir Docker Desktop y esperar a **Engine running** |
| `invalid reference format: repository name (library/Perez) must be lowercase` | Un valor con espacios sin comillas en `-e` | `-e NOMBRE="Juan Perez"` |
| `docker: Error response from daemon: Conflict. The container name "/hola-nivel4" is already in use` | Quedó un contenedor con ese nombre | `docker rm -f hola-nivel4` (el script del nivel 4 ya lo hace al empezar) |
| `... cannot be loaded because running scripts is disabled on this system` | Windows no permite scripts `.ps1` | Ver *Paso 3* (`-ExecutionPolicy Bypass`) |
| Las tildes se ven mal en la consola (`TerminÃ³`) | La consola de Windows no usa UTF-8 | `$env:PYTHONUTF8=1` para Python; los `.ps1` del curso se guardan en UTF-8 con BOM |
| Un test `docker` aparece como `SKIPPED` | Docker no está en marcha | Abrir Docker Desktop; los tests sin marca no lo necesitan |
| `docker build` no ve un archivo (`COPY failed: file not found`) | El archivo está fuera de la carpeta de contexto, o en `.dockerignore` | Revisar la carpeta del final de `docker build` y el `.dockerignore` |
| `gcloud : El término 'gcloud' no se reconoce...` | La terminal se abrió antes de instalar `gcloud` | Abrir una terminal nueva |
| `ERROR: (gcloud.compute.project-info.describe) ... Compute Engine API has not been used` al final de `gcloud init` | `gcloud init` intenta fijar una zona de Compute Engine | Ignorarlo: la sesión y el proyecto quedaron configurados (Paso 6) |
| El nivel 5 dice `no tiene facturación activa`, o `gcloud services enable` falla con `FAILED_PRECONDITION` / `billing` | El proyecto no tiene una cuenta de facturación abierta | Paso 7 |
| `gcloud no tiene proyecto: ejecuta gcloud config set project ...` | No hay proyecto activo en `gcloud` | `gcloud config set project <ID>` |
| `docker push` responde `denied` o `Unauthenticated request` | Docker no tiene credenciales para Artifact Registry | `gcloud auth configure-docker <región>-docker.pkg.dev` (nivel 6) |
| La ejecución del job falla y sus logs dicen `exec format error` | La imagen es `arm64` (construida en un equipo ARM sin `--platform`) | Construir con `--platform linux/amd64` y volver a subirla (nivel 6) |
| `gcloud logging read` no muestra nada | Los logs tardan unos segundos en llegar, o `--freshness` es muy corto | Esperar y repetir; aumentar `--freshness` |
| `gcloud logging read` muestra líneas vacías | Son registros de auditoría de Google (`system_event`), sin texto | Añadir `AND textPayload:*` al filtro (nivel 7) |
| Mensajes normales de `gcloud` salen en rojo, con `NativeCommandError` | En PowerShell 5.1, redirigir con `2>&1` convierte en "error" lo que `gcloud` escribe en stderr (`Updated property`, `Listed 0 items`) | No es un error: ejecutar sin `2>&1`, o mirar el código de salida |
| `artifacts docker images list` muestra tres filas para una sola imagen | El índice `v1`, la imagen `amd64` y su *attestation* | Es lo normal (nivel 6) |
| Después de `gcloud scheduler jobs run` no aparece la ejecución | El programador hace el intento más tarde: la primera vez tardó unos 4 minutos | Esperar; el paso 6 del nivel 11 lo comprueba cada 15 segundos |
| El job del nivel 10 falla con `Permission denied on secret` | La cuenta del job no puede leer el secreto | Revisar el TODO [5] (`roles/secretmanager.secretAccessor` para `job-curso`) |
| Cloud Scheduler registra `PERMISSION_DENIED` al ejecutar | La cuenta del programador no puede ejecutar el job | Revisar el TODO [3] del nivel 11 (`roles/run.invoker`) |
| Los tests `gcp` fallan después del nivel 12 | La limpieza borró lo que comprueban | Es lo esperado (ver *Nivel 12*) |
