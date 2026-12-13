# Verificación del Nivel 4: administrar contenedores e imágenes.
#   pytest tests/test_nivel_04.py -v
#   pytest tests/test_nivel_04.py -v -m "not docker"   ← sin ejecutar el script
#
# Los tests sin marca revisan el script como texto: buscan cada comando
# (sin comentarios y con las líneas partidas con ` ya unidas).
# El test marcado docker ejecuta el script completo con PowerShell.

import re

import pytest

from conftest import ejecutar, sin_completar


RUTA = "nivel_04/administrar.ps1"


@pytest.fixture
def codigo(script):
    return script(RUTA)


def contiene(codigo, patron):
    return re.search(patron, codigo, re.IGNORECASE | re.MULTILINE) is not None


# --- TODO [1]: ejecutar con nombre y sin --rm ---------------------------------

def lineas_docker_run(codigo):
    return [l for l in codigo.splitlines() if re.match(r"docker run\b", l, re.IGNORECASE)]


def test_todo_1_ejecuta_con_nombre(codigo):
    assert not sin_completar(codigo, 1), "TODO [1]: falta sustituir el throw por docker run"
    assert any(contiene(l, r"--name \$CONTENEDOR\b") and contiene(l, r"\$IMAGEN\b")
               for l in lineas_docker_run(codigo)), \
        "TODO [1]: falta docker run --name $CONTENEDOR ... $IMAGEN"


def test_todo_1_pasa_la_variable(codigo):
    assert any(contiene(l, r"""-e "?NOMBRE=["']?Ana""") for l in lineas_docker_run(codigo)), \
        'TODO [1]: docker run debe pasar la variable con -e NOMBRE="Ana"'


def test_todo_1_sin_rm(codigo):
    assert lineas_docker_run(codigo), "TODO [1]: falta el comando docker run"
    assert not any("--rm" in l for l in lineas_docker_run(codigo)), \
        "TODO [1]: sin --rm: el contenedor tiene que seguir existiendo después de terminar"


# --- TODO [2]: listar también los detenidos ------------------------------------

def test_todo_2_lista_los_detenidos(codigo):
    assert not sin_completar(codigo, 2), "TODO [2]: falta sustituir el throw por docker ps"
    assert contiene(codigo, r"^docker ps (-a|--all)\b.*--filter \"?name=\$CONTENEDOR"), \
        'TODO [2]: falta docker ps -a --filter "name=$CONTENEDOR" (-a incluye los detenidos)'


# --- TODO [3]: leer la salida -------------------------------------------------

def test_todo_3_logs(codigo):
    assert not sin_completar(codigo, 3), "TODO [3]: falta sustituir el throw por docker logs"
    assert contiene(codigo, r"^docker (container )?logs \$CONTENEDOR\b"), \
        "TODO [3]: falta docker logs $CONTENEDOR"


# --- TODO [4]: eliminar el contenedor -----------------------------------------

def test_todo_4_elimina_el_contenedor(codigo):
    assert not sin_completar(codigo, 4), "TODO [4]: falta sustituir el throw por docker rm"
    assert contiene(codigo, r"^docker (container )?rm \$CONTENEDOR\b"), \
        "TODO [4]: falta docker rm $CONTENEDOR"


# --- TODO [5]: imágenes y espacio ---------------------------------------------

def test_todo_5_lista_las_imagenes(codigo):
    assert not sin_completar(codigo, 5), "TODO [5]: falta sustituir el throw por los dos comandos"
    assert contiene(codigo, r"^docker (image ls|images) hola-mundo\b"), \
        "TODO [5]: falta docker image ls hola-mundo"


def test_todo_5_espacio(codigo):
    assert contiene(codigo, r"^docker system df\b"), "TODO [5]: falta docker system df"


def test_cada_comando_se_comprueba(codigo):
    # Cada comando docker de los pasos 1 a 6 va seguido de su Comprobar-Paso
    lineas = codigo.splitlines()
    for posicion, linea in enumerate(lineas):
        if re.match(r"docker (build|run|ps -a|logs|rm \$|image ls|images|system df)", linea):
            siguiente = lineas[posicion + 1] if posicion + 1 < len(lineas) else ""
            assert siguiente.startswith("Comprobar-Paso"), \
                f"Después de «{linea}» falta su línea Comprobar-Paso"


# --- El script funciona (todos los TODO) -------------------------------------

@pytest.mark.docker
def test_script_completo(docker, ejecutar_ps1):
    resultado = ejecutar_ps1(RUTA)
    salida = resultado.stdout
    assert resultado.returncode == 0, \
        f"El script terminó con error:\n{(resultado.stdout + resultado.stderr)[-1500:]}"
    assert salida.count("Hola Ana al Mundo Docker con Variables de Entorno") == 2, \
        "El saludo debe aparecer dos veces: al ejecutar el contenedor (paso 2) y en sus logs (paso 4)"
    assert "Exited (0)" in salida, "El paso 3 debe mostrar el contenedor terminado: Exited (0)"
    assert "TYPE" in salida and "Images" in salida, "El paso 6 debe mostrar docker system df"
    quedan = ejecutar(["docker", "ps", "-aq", "--filter", "name=^hola-nivel4$"]).stdout.strip()
    assert quedan == "", "Al terminar el script, el contenedor hola-nivel4 ya no debe existir"
