# Verificación del Nivel 8: reintentos y códigos de salida.
#   pytest tests/test_nivel_08.py -v
#   pytest tests/test_nivel_08.py -v -m "not docker and not gcp"   ← solo los rápidos

import pytest

from conftest import cada_comando_comprobado, contiene, ejecutar, sin_completar


@pytest.fixture(scope="module")
def nivel(cargar):
    return cargar("nivel_08/app.py")


# --- TODO [1]: leer un entero -------------------------------------------------

@pytest.mark.parametrize("valor, esperado", [("3", 3), (" 2 ", 2), ("0", 0), ("", 7), ("dos", 7), ("1.5", 7)])
def test_todo_1_leer_entero(nivel, monkeypatch, valor, esperado):
    monkeypatch.setenv("PRUEBA_ENTERO", valor)
    assert nivel.leer_entero("PRUEBA_ENTERO", 7) == esperado, \
        f"TODO [1]: con PRUEBA_ENTERO={valor!r}, leer_entero(..., 7) debe devolver {esperado}"


def test_todo_1_variable_ausente(nivel, monkeypatch):
    monkeypatch.delenv("PRUEBA_ENTERO", raising=False)
    assert nivel.leer_entero("PRUEBA_ENTERO") == 0, \
        "TODO [1]: si la variable no existe, leer_entero devuelve por_defecto (0)"


# --- TODO [2]: ¿debe fallar? --------------------------------------------------

@pytest.mark.parametrize("intento, fallos, esperado", [
    (0, 2, True), (1, 2, True), (2, 2, False), (3, 2, False), (0, 0, False),
])
def test_todo_2_debe_fallar(nivel, intento, fallos, esperado):
    assert nivel.debe_fallar(intento, fallos) is esperado, \
        f"TODO [2]: debe_fallar({intento}, {fallos}) debe ser {esperado} (los intentos empiezan en 0)"


# --- TODO [3]: el programa principal ------------------------------------------

def test_todo_3_falla_con_codigo_1_en_stderr(nivel, monkeypatch, capsys):
    monkeypatch.setenv("CLOUD_RUN_TASK_ATTEMPT", "1")
    monkeypatch.setenv("FALLOS_SIMULADOS", "2")
    assert nivel.main() == 1, "TODO [3]: si el intento debe fallar, main devuelve 1"
    salida = capsys.readouterr()
    assert "Intento 1: error simulado (2 fallos programados)" in salida.err, \
        "TODO [3]: el error se escribe en stderr (print(..., file=sys.stderr))"
    assert salida.out == "", "TODO [3]: si falla, no escribe nada en stdout"


def test_todo_3_termina_bien(nivel, monkeypatch, capsys):
    monkeypatch.setenv("CLOUD_RUN_TASK_ATTEMPT", "2")
    monkeypatch.setenv("FALLOS_SIMULADOS", "2")
    assert nivel.main() == 0, "TODO [3]: si el intento no debe fallar, main devuelve 0"
    assert capsys.readouterr().out.strip() == "Intento 2: trabajo terminado", \
        "TODO [3]: si termina bien, escribe 'Intento <n>: trabajo terminado'"


def test_todo_3_sin_variables_termina_bien(nivel, monkeypatch, capsys):
    monkeypatch.delenv("CLOUD_RUN_TASK_ATTEMPT", raising=False)
    monkeypatch.delenv("FALLOS_SIMULADOS", raising=False)
    assert nivel.main() == 0, "TODO [3]: sin variables (fuera de Cloud Run) el programa termina bien"


# --- TODO [4] y [5]: el script ------------------------------------------------

@pytest.fixture
def codigo(script):
    return script("nivel_08/reintentos.ps1")


def test_todo_4_deploy(codigo):
    assert not sin_completar(codigo, 4), "TODO [4]: falta sustituir el throw"
    lineas = [l for l in codigo.splitlines() if l.startswith("gcloud run jobs deploy $JOB_REINTENTOS")]
    assert lineas, "TODO [4]: falta gcloud run jobs deploy $JOB_REINTENTOS ..."
    for patron, mensaje in [
        (r"--image[= ]\$IMAGEN\b", "--image=$IMAGEN"),
        (r"--region[= ]\$REGION\b", "--region=$REGION"),
        (r"--service-account[= ]\$CUENTA_JOB\b", "--service-account=$CUENTA_JOB"),
        (r"--max-retries[= ]3\b", "--max-retries=3"),
        (r"--task-timeout[= ]60s\b", "--task-timeout=60s"),
        (r'--set-env-vars[= ]"?FALLOS_SIMULADOS=2"?', '--set-env-vars="FALLOS_SIMULADOS=2"'),
    ]:
        assert contiene(lineas[0], patron), f"TODO [4]: a gcloud run jobs deploy le falta {mensaje}"


def test_todo_5_ejecucion_que_falla(codigo):
    assert not sin_completar(codigo, 5), "TODO [5]: falta sustituir el throw"
    assert contiene(codigo, r'^gcloud run jobs execute \$JOB_REINTENTOS\b.*--update-env-vars[= ]"?FALLOS_SIMULADOS=5"?.*--wait'), \
        'TODO [5]: falta gcloud run jobs execute $JOB_REINTENTOS --region=$REGION --update-env-vars="FALLOS_SIMULADOS=5" --wait'
    assert contiene(codigo, r"if \(\$LASTEXITCODE -ne 0\)"), \
        "TODO [5]: después, comprueba  if ($LASTEXITCODE -ne 0) { ... } else { throw ... }"


def test_cada_comando_se_comprueba(codigo):
    cada_comando_comprobado(codigo, r"gcloud run jobs (deploy|execute \$JOB_REINTENTOS --region[= ]\$REGION --wait)")


# --- La imagen funciona (TODO [1] a [3]) -------------------------------------

@pytest.fixture
def imagen(construir):
    return construir("nivel_08")


@pytest.mark.docker
@pytest.mark.parametrize("intento, codigo_esperado", [("0", 1), ("1", 1), ("2", 0)])
def test_imagen_simula_cloud_run(imagen, intento, codigo_esperado):
    resultado = ejecutar(["docker", "run", "--rm", "-e", f"CLOUD_RUN_TASK_ATTEMPT={intento}",
                          "-e", "FALLOS_SIMULADOS=2", imagen])
    assert resultado.returncode == codigo_esperado, \
        f"Con el intento {intento} y 2 fallos simulados, el contenedor debe terminar con código {codigo_esperado}"
    # El código 1 también lo da un error de Python: se comprueba además el mensaje
    if codigo_esperado:
        assert f"Intento {intento}: error simulado" in resultado.stderr, \
            f"El intento {intento} debe fallar con el mensaje 'error simulado' en stderr, no con otro error"
    else:
        assert resultado.stdout.strip() == f"Intento {intento}: trabajo terminado"


# --- En Google Cloud (después de ejecutar el script) --------------------------

@pytest.mark.gcp
def test_gcp_job_con_reintentos(gcp):
    datos = gcp.json("run", "jobs", "describe", "reintentos-job", f"--region={gcp.region}")
    assert datos, "No existe el job reintentos-job. Ejecuta el script del nivel 8"
    assert datos["spec"]["template"]["spec"]["template"]["spec"].get("maxRetries") == 3, \
        "El job reintentos-job debe tener --max-retries=3"
