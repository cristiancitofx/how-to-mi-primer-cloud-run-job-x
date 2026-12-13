# Verificación del Nivel 1: un programa Python listo para un contenedor.
#   pytest tests/test_nivel_01.py -v

import re
import sys

import pytest

from conftest import ejecutar


@pytest.fixture(scope="module")
def nivel(cargar):
    return cargar("nivel_01/app.py")


# --- TODO [1]: el saludo ------------------------------------------------------

def test_todo_1_saludo(nivel):
    assert nivel.crear_saludo() == "Hola Mundo Docker", \
        "TODO [1]: crear_saludo debe devolver exactamente 'Hola Mundo Docker'"


# --- TODO [2]: el programa principal -------------------------------------------

def test_todo_2_main_escribe_el_saludo(nivel, capsys):
    nivel.main()
    assert capsys.readouterr().out.strip() == "Hola Mundo Docker", \
        "TODO [2]: main debe escribir (print) el saludo de crear_saludo()"


def test_todo_2_main_devuelve_cero(nivel, capsys):
    assert nivel.main() == 0, "TODO [2]: main debe devolver 0 (todo bien)"


# --- TODO [3]: el código de salida -------------------------------------------

def test_todo_3_usa_sys_exit(carpeta):
    codigo = (carpeta / "nivel_01/app.py").read_text(encoding="utf-8")
    assert re.search(r"^\s+sys\.exit\(\s*main\(\)\s*\)", codigo, re.MULTILINE), \
        "TODO [3]: el bloque if __name__ == '__main__' debe llamar a sys.exit(main())"


def test_todo_3_programa_completo(carpeta):
    # Ejecuta el archivo como lo hará el contenedor: python app.py
    resultado = ejecutar([sys.executable, str(carpeta / "nivel_01/app.py")])
    assert resultado.returncode == 0, \
        f"TODO [3]: el programa debe terminar con código 0.\n{resultado.stderr[-800:]}"
    assert resultado.stdout.strip() == "Hola Mundo Docker", \
        "TODO [3]: al ejecutar python app.py se debe ver 'Hola Mundo Docker'"
