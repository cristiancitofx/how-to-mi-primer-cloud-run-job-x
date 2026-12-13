# Verificación del Nivel 9: tareas en paralelo.
#   pytest tests/test_nivel_09.py -v
#   pytest tests/test_nivel_09.py -v -m "not docker and not gcp"   ← solo los rápidos

import pytest

from conftest import cada_comando_comprobado, contiene, ejecutar, sin_completar


@pytest.fixture(scope="module")
def nivel(cargar):
    return cargar("nivel_09/app.py")


# --- TODO [1]: qué tarea soy --------------------------------------------------

def test_todo_1_lee_las_variables(nivel, monkeypatch):
    monkeypatch.setenv("CLOUD_RUN_TASK_INDEX", "2")
    monkeypatch.setenv("CLOUD_RUN_TASK_COUNT", "3")
    assert nivel.leer_tarea() == (2, 3), \
        "TODO [1]: con CLOUD_RUN_TASK_INDEX=2 y CLOUD_RUN_TASK_COUNT=3, leer_tarea debe devolver (2, 3)"


def test_todo_1_fuera_de_cloud_run(nivel, monkeypatch):
    monkeypatch.delenv("CLOUD_RUN_TASK_INDEX", raising=False)
    monkeypatch.delenv("CLOUD_RUN_TASK_COUNT", raising=False)
    assert nivel.leer_tarea() == (0, 1), \
        "TODO [1]: sin las variables, leer_tarea debe devolver (0, 1): una única tarea"


# --- TODO [2]: repartir -------------------------------------------------------

def test_todo_2_reparte_uno_de_cada(nivel):
    elementos = list(range(10))
    assert nivel.repartir(elementos, 0, 3) == [0, 3, 6, 9], "TODO [2]: la tarea 0 de 3 recibe 0, 3, 6, 9"
    assert nivel.repartir(elementos, 1, 3) == [1, 4, 7], "TODO [2]: la tarea 1 de 3 recibe 1, 4, 7"


@pytest.mark.parametrize("total", [1, 2, 3, 4, 10, 12])
def test_todo_2_cada_elemento_una_sola_vez(nivel, total):
    elementos = list(range(10))
    juntos = sorted(e for indice in range(total) for e in nivel.repartir(elementos, indice, total))
    assert juntos == elementos, \
        f"TODO [2]: con {total} tareas, entre todas deben procesar cada elemento exactamente una vez"


# --- TODO [3]: el programa principal ------------------------------------------

def test_todo_3_salida_de_una_tarea(nivel, monkeypatch, capsys):
    monkeypatch.setenv("CLOUD_RUN_TASK_INDEX", "1")
    monkeypatch.setenv("CLOUD_RUN_TASK_COUNT", "3")
    assert nivel.main() == 0, "TODO [3]: main debe devolver 0"
    lineas = capsys.readouterr().out.splitlines()
    assert lineas[0] == "Tarea 2 de 3: procesa 3 archivos", \
        "TODO [3]: la primera línea es 'Tarea <indice + 1> de <total>: procesa <cantidad> archivos'"
    assert lineas[1:] == [f"  Tarea 2: factura_{n:03}.pdf procesado" for n in (2, 5, 8)], \
        "TODO [3]: después, una línea por archivo: '  Tarea <indice + 1>: <archivo> procesado'"


# --- TODO [4] y [5]: el script ------------------------------------------------

@pytest.fixture
def codigo(script):
    return script("nivel_09/paralelo.ps1")


def test_todo_4_deploy(codigo):
    assert not sin_completar(codigo, 4), "TODO [4]: falta sustituir el throw"
    lineas = [l for l in codigo.splitlines() if l.startswith("gcloud run jobs deploy $JOB_PARALELO")]
    assert lineas, "TODO [4]: falta gcloud run jobs deploy $JOB_PARALELO ..."
    for patron, mensaje in [
        (r"--image[= ]\$IMAGEN\b", "--image=$IMAGEN"),
        (r"--region[= ]\$REGION\b", "--region=$REGION"),
        (r"--service-account[= ]\$CUENTA_JOB\b", "--service-account=$CUENTA_JOB"),
        (r"--tasks[= ]3\b", "--tasks=3"),
        (r"--parallelism[= ]3\b", "--parallelism=3"),
    ]:
        assert contiene(lineas[0], patron), f"TODO [4]: a gcloud run jobs deploy le falta {mensaje}"


def test_todo_5_execute(codigo):
    assert not sin_completar(codigo, 5), "TODO [5]: falta sustituir el throw"
    assert contiene(codigo, r"^gcloud run jobs execute \$JOB_PARALELO --region[= ]\$REGION --wait"), \
        "TODO [5]: falta gcloud run jobs execute $JOB_PARALELO --region=$REGION --wait"


def test_cada_comando_se_comprueba(codigo):
    cada_comando_comprobado(codigo, r"gcloud (run jobs (deploy|execute)|logging read)")


# --- La imagen funciona (TODO [1] a [3]) -------------------------------------

@pytest.mark.docker
def test_imagen_tres_tareas(construir):
    imagen = construir("nivel_09")
    procesados = []
    for indice in range(3):
        resultado = ejecutar(["docker", "run", "--rm", "-e", f"CLOUD_RUN_TASK_INDEX={indice}",
                              "-e", "CLOUD_RUN_TASK_COUNT=3", imagen])
        assert resultado.returncode == 0, f"La tarea {indice} terminó con error:\n{resultado.stderr[-800:]}"
        procesados += [l.split(": ")[1] for l in resultado.stdout.splitlines() if l.startswith("  Tarea")]
    assert sorted(procesados) == sorted(f"factura_{n:03}.pdf procesado" for n in range(1, 11)), \
        "Entre las 3 tareas deben procesarse los 10 archivos, cada uno una sola vez"


# --- En Google Cloud (después de ejecutar el script) --------------------------

@pytest.mark.gcp
def test_gcp_job_con_tres_tareas(gcp):
    datos = gcp.json("run", "jobs", "describe", "paralelo-job", f"--region={gcp.region}")
    assert datos, "No existe el job paralelo-job. Ejecuta el script del nivel 9"
    ejecucion = datos["spec"]["template"]["spec"]
    assert ejecucion.get("taskCount") == 3, "El job paralelo-job debe tener --tasks=3"
    assert ejecucion.get("parallelism") == 3, "El job paralelo-job debe tener --parallelism=3"
