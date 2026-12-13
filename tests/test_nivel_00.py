# Verificación del Nivel 0: verificar el entorno.
#   pytest tests/test_nivel_00.py -v

import subprocess
from types import SimpleNamespace

import pytest


@pytest.fixture(scope="module")
def nivel(cargar):
    return cargar("nivel_00/verificar_entorno.py")


# --- TODO [1]: la versión de Python -----------------------------------------

def test_todo_1_version_como_texto(nivel, monkeypatch):
    monkeypatch.setattr(nivel.sys, "version_info", (3, 13, 1, "final", 0))
    assert nivel.version_python() == "3.13.1", \
        "TODO [1]: version_python debe devolver los tres primeros números unidos por puntos"


# --- TODO [2]: versión compatible ---------------------------------------------

@pytest.mark.parametrize("version, esperado", [
    ((3, 13, 1, "final", 0), True),
    ((3, 10), True),
    ((3, 9, 18), False),
    ((2, 7), False),
    ((4, 0), True),
])
def test_todo_2_python_compatible(nivel, version, esperado):
    assert nivel.python_compatible(version) is esperado, \
        f"TODO [2]: python_compatible({version}) debe ser {esperado} (mínimo {nivel.VERSION_MINIMA})"


# --- TODO [3]: comando disponible ---------------------------------------------

def test_todo_3_comando_que_existe(nivel, monkeypatch):
    monkeypatch.setattr(nivel.shutil, "which", lambda nombre: f"C:/bin/{nombre}.exe")
    assert nivel.comando_disponible("git") is True, \
        "TODO [3]: si shutil.which devuelve una ruta, comando_disponible debe ser True"


def test_todo_3_comando_que_no_existe(nivel, monkeypatch):
    monkeypatch.setattr(nivel.shutil, "which", lambda nombre: None)
    assert nivel.comando_disponible("gcloud") is False, \
        "TODO [3]: si shutil.which devuelve None, comando_disponible debe ser False"


# --- TODO [4]: Docker en marcha -----------------------------------------------

def simular_docker(monkeypatch, nivel, instalado=True, codigo=0, error=None):
    """Simula shutil.which y subprocess.run, y guarda los comandos ejecutados."""
    llamadas = []
    monkeypatch.setattr(nivel.shutil, "which", lambda nombre: "docker" if instalado else None)

    def run_falso(comando, **opciones):
        llamadas.append(comando)
        if error:
            raise error
        return SimpleNamespace(returncode=codigo, stdout=b"", stderr=b"")

    monkeypatch.setattr(nivel.subprocess, "run", run_falso)
    return llamadas


def test_todo_4_docker_responde(nivel, monkeypatch):
    llamadas = simular_docker(monkeypatch, nivel, codigo=0)
    assert nivel.docker_en_marcha() is True, \
        "TODO [4]: si 'docker info' termina con código 0, docker_en_marcha debe ser True"
    assert llamadas and list(llamadas[0])[:2] == ["docker", "info"], \
        "TODO [4]: hay que ejecutar el comando ['docker', 'info']"


def test_todo_4_docker_apagado(nivel, monkeypatch):
    simular_docker(monkeypatch, nivel, codigo=1)
    assert nivel.docker_en_marcha() is False, \
        "TODO [4]: si 'docker info' termina con un código distinto de 0, debe ser False"


def test_todo_4_docker_no_instalado(nivel, monkeypatch):
    llamadas = simular_docker(monkeypatch, nivel, instalado=False)
    assert nivel.docker_en_marcha() is False, \
        "TODO [4]: si docker no está instalado, docker_en_marcha debe ser False"
    assert llamadas == [], \
        "TODO [4]: si docker no está instalado, no se debe ejecutar ningún comando"


def test_todo_4_docker_no_contesta(nivel, monkeypatch):
    simular_docker(monkeypatch, nivel, error=subprocess.TimeoutExpired("docker info", 30))
    assert nivel.docker_en_marcha() is False, \
        "TODO [4]: si se agota el tiempo (TimeoutExpired), docker_en_marcha debe ser False"
