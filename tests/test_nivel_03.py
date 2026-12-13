# Verificación del Nivel 3: variables de entorno.
#   pytest tests/test_nivel_03.py -v
#   pytest tests/test_nivel_03.py -v -m "not docker"   ← sin construir la imagen

import pytest

from conftest import ejecutar


@pytest.fixture(scope="module")
def nivel(cargar):
    return cargar("nivel_03/app.py")


# --- TODO [1]: leer la variable ------------------------------------------------

def test_todo_1_lee_la_variable(nivel, monkeypatch):
    monkeypatch.setenv("NOMBRE", "Ana")
    assert nivel.obtener_nombre() == "Ana", \
        "TODO [1]: con NOMBRE=Ana, obtener_nombre debe devolver 'Ana'"


def test_todo_1_sin_variable_usa_el_valor_por_defecto(nivel, monkeypatch):
    monkeypatch.delenv("NOMBRE", raising=False)
    assert nivel.obtener_nombre() == "Mundo", \
        "TODO [1]: si NOMBRE no existe, obtener_nombre debe devolver NOMBRE_POR_DEFECTO ('Mundo')"


@pytest.mark.parametrize("valor", ["", "   "])
def test_todo_1_variable_vacia_usa_el_valor_por_defecto(nivel, monkeypatch, valor):
    monkeypatch.setenv("NOMBRE", valor)
    assert nivel.obtener_nombre() == "Mundo", \
        f"TODO [1]: con NOMBRE={valor!r} (vacía o solo espacios) se debe usar 'Mundo'"


def test_todo_1_quita_los_espacios(nivel, monkeypatch):
    monkeypatch.setenv("NOMBRE", "  Juan Pérez  ")
    assert nivel.obtener_nombre() == "Juan Pérez", \
        "TODO [1]: hay que quitar los espacios del principio y del final (strip), no los del medio"


# --- TODO [2]: el saludo ------------------------------------------------------

def test_todo_2_saludo(nivel):
    assert nivel.crear_saludo("Ana") == "Hola Ana al Mundo Docker con Variables de Entorno", \
        "TODO [2]: el saludo debe ser 'Hola <nombre> al Mundo Docker con Variables de Entorno'"


def test_todo_1_y_2_main(nivel, monkeypatch, capsys):
    monkeypatch.setenv("NOMBRE", "Pedro")
    assert nivel.main() == 0
    assert capsys.readouterr().out.strip() == "Hola Pedro al Mundo Docker con Variables de Entorno", \
        "TODO [1] y [2]: main debe escribir el saludo con el nombre de la variable NOMBRE"


# --- TODO [3]: la variable en el Dockerfile ------------------------------------

def test_todo_3_env_nombre(dockerfile):
    variables = " ".join(a for i, a in dockerfile("nivel_03/Dockerfile") if i == "ENV").split()
    assert "NOMBRE=PERICLES" in variables, "TODO [3]: falta ENV NOMBRE=PERICLES en el Dockerfile"


# --- La imagen funciona (todos los TODO) -------------------------------------

SALUDO = "Hola {} al Mundo Docker con Variables de Entorno"


@pytest.fixture
def imagen(construir):
    return construir("nivel_03")


def correr(*argumentos):
    resultado = ejecutar(["docker", "run", "--rm", *argumentos])
    assert resultado.returncode == 0, f"El contenedor terminó con error:\n{resultado.stderr[-800:]}"
    return resultado.stdout.strip()


@pytest.mark.docker
def test_imagen_valor_de_la_imagen(imagen):
    assert correr(imagen) == SALUDO.format("PERICLES"), \
        "Sin -e, el contenedor debe usar el NOMBRE de la imagen (ENV NOMBRE=PERICLES)"


@pytest.mark.docker
def test_imagen_variable_con_espacios(imagen):
    # Como una sola cadena: es lo que llega al escribir -e NOMBRE="Juan Pérez" en la terminal
    assert correr("-e", "NOMBRE=Juan Pérez", imagen) == SALUDO.format("Juan Pérez"), \
        "Con -e NOMBRE=..., el contenedor debe usar ese valor en lugar del de la imagen"


@pytest.mark.docker
def test_imagen_archivo_de_variables(imagen, carpeta):
    archivo = carpeta / "nivel_03/.env.ejemplo"
    assert correr("--env-file", str(archivo), imagen) == SALUDO.format("María José"), \
        "Con --env-file, el contenedor debe usar el NOMBRE del archivo"
