# Verificación del Nivel 11: ejecución programada con Cloud Scheduler.
#   pytest tests/test_nivel_11.py -v
#   pytest tests/test_nivel_11.py -v -m "not gcp"   ← sin consultar Google Cloud

import pytest

from conftest import cada_comando_comprobado, contiene, sin_completar


@pytest.fixture
def codigo(script):
    return script("nivel_11/programar.ps1")


def test_todo_1_activa_la_api(codigo):
    assert not sin_completar(codigo, 1), "TODO [1]: falta sustituir el throw"
    assert contiene(codigo, r"^gcloud services enable cloudscheduler\.googleapis\.com\b"), \
        "TODO [1]: falta gcloud services enable cloudscheduler.googleapis.com"


def test_todo_2_cuenta_del_programador(codigo):
    assert not sin_completar(codigo, 2), "TODO [2]: falta sustituir el throw"
    assert contiene(codigo, r"if \(-not \(Existe-Recurso \{ gcloud iam service-accounts describe \$CUENTA_PROGRAMADOR \}\)\)"), \
        "TODO [2]: falta  if (-not (Existe-Recurso { gcloud iam service-accounts describe $CUENTA_PROGRAMADOR }))"
    assert contiene(codigo, r"^gcloud iam service-accounts create programador-curso\b"), \
        "TODO [2]: falta gcloud iam service-accounts create programador-curso ..."


def test_todo_3_permiso_sobre_el_job(codigo):
    assert not sin_completar(codigo, 3), "TODO [3]: falta sustituir el throw"
    linea = next((l for l in codigo.splitlines() if l.startswith("gcloud run jobs add-iam-policy-binding $JOB")), "")
    assert linea, "TODO [3]: falta gcloud run jobs add-iam-policy-binding $JOB ..."
    assert contiene(linea, r"--region[= ]\$REGION\b"), "TODO [3]: falta --region=$REGION"
    assert contiene(linea, r'--member[= ]"?serviceAccount:\$CUENTA_PROGRAMADOR"?'), \
        'TODO [3]: el miembro es --member="serviceAccount:$CUENTA_PROGRAMADOR"'
    assert contiene(linea, r'--role[= ]"?roles/run\.invoker"?'), 'TODO [3]: el rol es --role="roles/run.invoker"'


def test_todo_4_programacion(codigo):
    assert not sin_completar(codigo, 4), "TODO [4]: falta sustituir el throw"
    assert contiene(codigo, r"if \(-not \(Existe-Recurso \{ gcloud scheduler jobs describe \$PROGRAMACION --location[= ]\$REGION \}\)\)"), \
        "TODO [4]: falta  if (-not (Existe-Recurso { gcloud scheduler jobs describe $PROGRAMACION --location=$REGION }))"
    linea = next((l for l in codigo.splitlines() if l.startswith("gcloud scheduler jobs create http $PROGRAMACION")), "")
    assert linea, "TODO [4]: falta gcloud scheduler jobs create http $PROGRAMACION ..."
    for patron, mensaje in [
        (r"--location[= ]\$REGION\b", "--location=$REGION"),
        (r'--schedule[= ]"0 \* \* \* \*"', '--schedule="0 * * * *"'),
        (r'--time-zone[= ]"?America/Santiago"?', '--time-zone="America/Santiago"'),
        (r"--uri[= ]\$URI_EJECUTAR\b", "--uri=$URI_EJECUTAR"),
        (r"--http-method[= ]POST\b", "--http-method=POST"),
        (r"--oauth-service-account-email[= ]\$CUENTA_PROGRAMADOR\b", "--oauth-service-account-email=$CUENTA_PROGRAMADOR"),
    ]:
        assert contiene(linea, patron), f"TODO [4]: a gcloud scheduler jobs create http le falta {mensaje}"


def test_todo_5_forzar_ejecucion(codigo):
    assert not sin_completar(codigo, 5), "TODO [5]: falta sustituir el throw"
    assert contiene(codigo, r"^gcloud scheduler jobs run \$PROGRAMACION --location[= ]\$REGION\b"), \
        "TODO [5]: falta gcloud scheduler jobs run $PROGRAMACION --location=$REGION"


def test_cada_comando_se_comprueba(codigo):
    cada_comando_comprobado(
        codigo, r"gcloud (services enable|iam service-accounts create|run jobs add-iam|scheduler jobs (create|run))")


# --- En Google Cloud (después de ejecutar el script) --------------------------

@pytest.mark.gcp
def test_gcp_programacion(gcp):
    datos = gcp.json("scheduler", "jobs", "describe", "hola-mundo-cada-hora", f"--location={gcp.region}")
    assert datos, "No existe la programación hola-mundo-cada-hora. Ejecuta el script del nivel 11"
    assert datos.get("schedule") == "0 * * * *", "La programación debe ser '0 * * * *' (cada hora)"
    assert datos["httpTarget"]["uri"].endswith(f"/jobs/{gcp.job}:run"), f"La programación debe ejecutar {gcp.job}"


@pytest.mark.gcp
def test_gcp_permiso_del_programador(gcp):
    politica = gcp.json("run", "jobs", "get-iam-policy", gcp.job, f"--region={gcp.region}") or {}
    invocadores = [m for b in politica.get("bindings", []) if b["role"] == "roles/run.invoker"
                   for m in b.get("members", [])]
    assert f"serviceAccount:programador-curso@{gcp.proyecto}.iam.gserviceaccount.com" in invocadores, \
        "La cuenta programador-curso debe tener roles/run.invoker sobre el job"
