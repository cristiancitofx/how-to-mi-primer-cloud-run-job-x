# Verificación del Nivel 7: crear y ejecutar el Cloud Run Job.
#   pytest tests/test_nivel_07.py -v
#   pytest tests/test_nivel_07.py -v -m "not gcp"   ← sin consultar Google Cloud

import re

import pytest
import yaml

from conftest import cada_comando_comprobado, contiene, sin_completar


RUTA = "nivel_07/crear_job.ps1"


@pytest.fixture
def codigo(script):
    return script(RUTA)


def comando(codigo, inicio):
    """Las líneas del script que empiezan por `inicio` (p. ej. "gcloud run jobs deploy")."""
    return [l for l in codigo.splitlines() if l.lower().startswith(inicio)]


# --- TODO [1]: crear el job ---------------------------------------------------

def test_todo_1_deploy(codigo):
    assert not sin_completar(codigo, 1), "TODO [1]: falta sustituir el throw"
    lineas = comando(codigo, "gcloud run jobs deploy $job")
    assert lineas, "TODO [1]: falta gcloud run jobs deploy $JOB ..."


@pytest.mark.parametrize("opcion, mensaje", [
    (r"--image[= ]\$IMAGEN\b", "--image=$IMAGEN"),
    (r"--region[= ]\$REGION\b", "--region=$REGION"),
    (r"--service-account[= ]\$CUENTA_JOB\b", "--service-account=$CUENTA_JOB"),
    (r'--set-env-vars[= ]"?NOMBRE=Cloud Run"?', '--set-env-vars="NOMBRE=Cloud Run"'),
])
def test_todo_1_opciones(codigo, opcion, mensaje):
    lineas = comando(codigo, "gcloud run jobs deploy $job")
    assert lineas and contiene(lineas[0], opcion), f"TODO [1]: a gcloud run jobs deploy le falta {mensaje}"


# --- TODO [2]: ejecutar y esperar ---------------------------------------------

def test_todo_2_execute_wait(codigo):
    assert not sin_completar(codigo, 2), "TODO [2]: falta sustituir el throw"
    simples = [l for l in comando(codigo, "gcloud run jobs execute $job") if "--update-env-vars" not in l]
    assert simples, "TODO [2]: falta gcloud run jobs execute $JOB --region=$REGION --wait"
    assert all(contiene(l, r"--region[= ]\$REGION\b") and contiene(l, r"--wait\b") for l in simples), \
        "TODO [2]: gcloud run jobs execute necesita --region=$REGION y --wait"


# --- TODO [3]: variables.yaml -------------------------------------------------

def test_todo_3_variables_yaml(carpeta):
    datos = yaml.safe_load((carpeta / "nivel_07/variables.yaml").read_text(encoding="utf-8"))
    assert isinstance(datos, dict) and "NOMBRE" in datos, \
        "TODO [3]: variables.yaml debe definir NOMBRE (formato  NOMBRE: valor, sin # delante)"
    assert isinstance(datos["NOMBRE"], str) and datos["NOMBRE"].strip(), \
        "TODO [3]: NOMBRE debe tener un texto, p. ej.  NOMBRE: Alumnos del curso"


# --- TODO [4]: actualizar con el archivo y ejecutar ---------------------------

def test_todo_4_update_con_archivo(codigo):
    assert not sin_completar(codigo, 4), "TODO [4]: falta sustituir el throw"
    assert contiene(codigo, r'^gcloud run jobs update \$JOB\b.*--env-vars-file[= ]"?\$PSScriptRoot/variables\.yaml"?'), \
        'TODO [4]: falta gcloud run jobs update $JOB --region=$REGION --env-vars-file="$PSScriptRoot/variables.yaml"'


def test_todo_4_ejecuta_despues_de_actualizar(codigo):
    lineas = codigo.splitlines()
    actualizar = next((i for i, l in enumerate(lineas) if l.startswith("gcloud run jobs update")), None)
    assert actualizar is not None, "TODO [4]: falta gcloud run jobs update ..."
    despues = lineas[actualizar + 1:actualizar + 4]
    assert any(re.match(r"gcloud run jobs execute \$JOB\b.*--wait", l) for l in despues), \
        "TODO [4]: después de actualizar el job, hay que volver a ejecutarlo (gcloud run jobs execute ... --wait)"


# --- TODO [5]: logs -----------------------------------------------------------

def test_todo_5_logs(codigo):
    assert not sin_completar(codigo, 5), "TODO [5]: falta sustituir el throw"
    lineas = comando(codigo, "gcloud logging read")
    assert lineas, "TODO [5]: falta gcloud logging read ..."
    linea = lineas[0]
    assert "resource.type=cloud_run_job" in linea and "resource.labels.job_name=$JOB" in linea, \
        'TODO [5]: el filtro es "resource.type=cloud_run_job AND resource.labels.job_name=$JOB"'
    for opcion in ("--freshness", "--limit", "--format"):
        assert opcion in linea, f"TODO [5]: a gcloud logging read le falta {opcion}"


def test_cada_comando_se_comprueba(codigo):
    cada_comando_comprobado(codigo, r"gcloud (run jobs (deploy|execute|update)|logging read)")


# --- En Google Cloud (después de ejecutar el script) --------------------------

def leer_job(gcp):
    datos = gcp.json("run", "jobs", "describe", gcp.job, f"--region={gcp.region}")
    assert datos, f"No existe el job {gcp.job} en {gcp.region}. Ejecuta el script del nivel 7"
    return datos


def contenedor(job):
    return job["spec"]["template"]["spec"]["template"]["spec"]["containers"][0]


@pytest.mark.gcp
def test_gcp_job_usa_la_imagen(gcp):
    job = leer_job(gcp)
    assert "/hola-mundo:v1" in contenedor(job)["image"], "El job debe usar la imagen hola-mundo:v1 del nivel 6"


@pytest.mark.gcp
def test_gcp_job_usa_la_cuenta_de_servicio(gcp):
    job = leer_job(gcp)
    cuenta = job["spec"]["template"]["spec"]["template"]["spec"].get("serviceAccountName", "")
    assert cuenta.startswith("job-curso@"), "El job debe ejecutarse con la cuenta job-curso (--service-account)"


@pytest.mark.gcp
def test_gcp_job_tiene_las_variables_del_yaml(gcp, carpeta):
    job = leer_job(gcp)
    esperado = yaml.safe_load((carpeta / "nivel_07/variables.yaml").read_text(encoding="utf-8"))
    variables = {v["name"]: v.get("value") for v in contenedor(job).get("env", [])}
    assert variables.get("NOMBRE") == esperado["NOMBRE"], \
        "El job debe tener el NOMBRE de variables.yaml (paso 3 del script)"


@pytest.mark.gcp
def test_gcp_hubo_una_ejecucion_correcta(gcp):
    ejecuciones = gcp.json("run", "jobs", "executions", "list", f"--job={gcp.job}",
                           f"--region={gcp.region}", "--limit=5") or []
    correctas = [e for e in ejecuciones if (e.get("status") or {}).get("succeededCount")]
    assert correctas, f"El job {gcp.job} no tiene ninguna ejecución correcta: ejecuta el script del nivel 7"
