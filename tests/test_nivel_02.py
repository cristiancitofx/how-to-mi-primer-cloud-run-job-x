# Verificación del Nivel 2: el primer Dockerfile.
#   pytest tests/test_nivel_02.py -v
#   pytest tests/test_nivel_02.py -v -m "not docker"   ← sin construir la imagen

import json

import pytest

from conftest import ejecutar


@pytest.fixture
def instrucciones(dockerfile):
    return dockerfile("nivel_02/Dockerfile")


def buscar(instrucciones, nombre):
    """Las instrucciones de un tipo (p. ej. "COPY"), con su posición en el Dockerfile."""
    return [(posicion, argumentos) for posicion, (instruccion, argumentos) in enumerate(instrucciones)
            if instruccion == nombre]


# --- TODO [1]: la imagen base -------------------------------------------------

def test_todo_1_imagen_base(instrucciones):
    assert instrucciones and instrucciones[0][0] == "FROM", \
        "TODO [1]: la primera instrucción del Dockerfile debe ser FROM"
    assert instrucciones[0][1].strip() == "python:3.13-slim", \
        "TODO [1]: la imagen base debe ser python:3.13-slim"


# --- TODO [2]: las variables de Python -----------------------------------------

@pytest.mark.parametrize("variable", ["PYTHONDONTWRITEBYTECODE=1", "PYTHONUNBUFFERED=1"])
def test_todo_2_variables_de_python(instrucciones, variable):
    valores = " ".join(argumentos for _, argumentos in buscar(instrucciones, "ENV")).split()
    assert variable in valores, f"TODO [2]: falta ENV {variable}"


# --- TODO [3]: la carpeta de trabajo -------------------------------------------

def test_todo_3_carpeta_de_trabajo(instrucciones):
    assert [a.strip() for _, a in buscar(instrucciones, "WORKDIR")] == ["/app"], \
        "TODO [3]: falta WORKDIR /app"


# --- TODO [4]: las dependencias -----------------------------------------------

def posicion_copia(instrucciones, archivo):
    for posicion, argumentos in buscar(instrucciones, "COPY"):
        if archivo in argumentos.split()[:-1]:
            return posicion
    return None


def test_todo_4_copia_requirements(instrucciones):
    assert posicion_copia(instrucciones, "requirements.txt") is not None, \
        "TODO [4]: falta COPY requirements.txt ."


def test_todo_4_instala_sin_cache(instrucciones):
    comandos = [a for _, a in buscar(instrucciones, "RUN")]
    assert any("pip install" in c and "--no-cache-dir" in c and "-r requirements.txt" in c
               for c in comandos), \
        "TODO [4]: falta RUN pip install --no-cache-dir -r requirements.txt"


def test_todo_4_dependencias_antes_que_el_codigo(instrucciones):
    requirements = posicion_copia(instrucciones, "requirements.txt")
    codigo = posicion_copia(instrucciones, "app.py")
    pip = next((p for p, a in buscar(instrucciones, "RUN") if "pip install" in a), None)
    assert None not in (requirements, codigo, pip), \
        "TODO [4] y [5]: faltan el COPY de requirements.txt, el RUN pip install o el COPY de app.py"
    assert requirements < pip < codigo, \
        "TODO [4]: el orden debe ser COPY requirements.txt → RUN pip install → COPY app.py " \
        "(así la capa de dependencias se reutiliza cuando solo cambia el código)"


# --- TODO [5]: el código ------------------------------------------------------

def test_todo_5_copia_el_codigo(instrucciones):
    assert posicion_copia(instrucciones, "app.py") is not None, "TODO [5]: falta COPY app.py ."


# --- TODO [6]: el punto de entrada ---------------------------------------------

def test_todo_6_entrypoint_forma_exec(instrucciones):
    entradas = [a for _, a in buscar(instrucciones, "ENTRYPOINT")]
    assert entradas, "TODO [6]: falta la instrucción ENTRYPOINT"
    try:
        lista = json.loads(entradas[-1])
    except json.JSONDecodeError:
        pytest.fail('TODO [6]: ENTRYPOINT debe usar la forma exec, una lista JSON: ["python", "app.py"]')
    assert lista == ["python", "app.py"], 'TODO [6]: ENTRYPOINT debe ser ["python", "app.py"]'


# --- La imagen funciona (todos los TODO) -------------------------------------

@pytest.mark.docker
def test_imagen_construye_y_saluda(construir):
    etiqueta = construir("nivel_02")
    resultado = ejecutar(["docker", "run", "--rm", etiqueta])
    assert resultado.returncode == 0, f"El contenedor terminó con error:\n{resultado.stderr[-800:]}"
    assert resultado.stdout.strip() == "Hola Mundo Docker", \
        "El contenedor debe escribir 'Hola Mundo Docker'"
