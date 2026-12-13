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
| `nivel_05` a `nivel_07` | 5 a 7 | Google Cloud: proyecto, Artifact Registry y Cloud Run Job | Parte 4 |
| `nivel_08` a `nivel_11` | 8 a 11 | Reintentos, tareas en paralelo, secretos y ejecución programada | Parte 5 |
| `nivel_12` | 12 | Limpieza de Google Cloud | Parte 6 |
| `requirements.txt` y `.dockerignore` de cada nivel | – | Dependencias de la imagen y archivos que no se envían a Docker | Nivel 2 |
| `*.sh` (solo en `solucion/`) | 4 a 12 | Los mismos scripts para Linux y macOS (bash) | – |
| `pytest.ini` | – | Configuración de pytest (carpeta `tests/` y marcas `docker` y `gcp`) | – |
| `tests/conftest.py` | – | Carga tu archivo, lee Dockerfiles y scripts, y salta los tests que no se pueden ejecutar | – |
| `AGENTS.md` y `CLAUDE.md` | – | Instrucciones para que los asistentes de IA actúen como tutores | Usar un asistente de IA como tutor |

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
| **Clonar directamente** | Solo quieres practicar en tu computador | `git clone https://github.com/cristiancitofx/wks-how-to-mi-primer-cloud-run-job-x.git` |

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
| Cloud Run Jobs | Un cupo de vCPU-segundos y GiB-segundos | Unas pocas ejecuciones de segundos |
| Artifact Registry | 0,5 GB de almacenamiento | Una imagen de ~50 MB comprimida |
| Secret Manager | Unas pocas versiones de secreto activas y miles de accesos | Un secreto |
| Cloud Scheduler | 3 jobs programados por cuenta de facturación | Un job |

Las cifras exactas cambian: revisar la página de precios de cada servicio. En todo caso, **la Parte 6 borra lo creado**, y conviene crear una **alerta de presupuesto** en la consola (*Facturación → Presupuestos y alertas*).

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
# para saber si terminó bien (0) o con un error (distinto de 0)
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

> 🚧 **En construcción (etapa 3 del curso).** Niveles 5 (preparar el proyecto), 6 (Artifact Registry) y 7 (Cloud Run Job).

# Parte 5 – Más allá del hola mundo

> 🚧 **En construcción (etapa 4 del curso).** Niveles 8 (reintentos y códigos de salida), 9 (tareas en paralelo), 10 (Secret Manager) y 11 (Cloud Scheduler).

# Parte 6 – Limpieza

> 🚧 **En construcción.** Nivel 12: borrar lo creado en Google Cloud.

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
