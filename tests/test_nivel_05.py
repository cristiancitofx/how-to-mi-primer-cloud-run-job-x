# Verificación del Nivel 5: preparar Google Cloud.
#   pytest tests/test_nivel_05.py -v
#   pytest tests/test_nivel_05.py -v -m "not gcp"   ← sin consultar Google Cloud
#
# Los tests sin marca revisan el script como texto. Los tests gcp comprueban
# en tu proyecto lo que el script deja hecho (después de ejecutarlo).

import re

import pytest

from conftest import cada_comando_comprobado, contiene, sin_completar


RUTA = "nivel_05/preparar_gcp.ps1"
APIS = ["run.googleapis.com", "artifactregistry.googleapis.com", "iam.googleapis.com"]


@pytest.fixture
def codigo(script):
    return script(RUTA)


def test_carga_la_configuracion(codigo):
    assert contiene(codigo, r'^\. "\$PSScriptRoot/\.\./config\.ps1"'), \
        "El script debe empezar cargando la configuración común: . \"$PSScriptRoot/../config.ps1\""


# --- TODO [1]: facturación ----------------------------------------------------

def test_todo_1_consulta_la_facturacion(codigo):
    assert not sin_completar(codigo, 1), "TODO [1]: falta sustituir el throw"
    assert contiene(codigo, r"^\$facturacion = gcloud billing projects describe \$PROYECTO\b.*billingEnabled"), \
        'TODO [1]: falta $facturacion = gcloud billing projects describe $PROYECTO --format="value(billingEnabled)"'


def test_todo_1_se_detiene_sin_facturacion(codigo):
    assert contiene(codigo, r'if \(\$facturacion -ne "True"\)'), \
        'TODO [1]: falta comprobar  if ($facturacion -ne "True") { throw "..." }'


# --- TODO [2]: región ---------------------------------------------------------

def test_todo_2_region_de_cloud_run(codigo):
    assert not sin_completar(codigo, 2), "TODO [2]: falta sustituir el throw"
    assert contiene(codigo, r"^gcloud config set run/region \$REGION\b"), \
        "TODO [2]: falta gcloud config set run/region $REGION"


# --- TODO [3]: APIs -----------------------------------------------------------

@pytest.mark.parametrize("api", APIS)
def test_todo_3_activa_las_apis(codigo, api):
    assert not sin_completar(codigo, 3), "TODO [3]: falta sustituir el throw"
    lineas = [l for l in codigo.splitlines() if l.lower().startswith("gcloud services enable")]
    assert lineas, "TODO [3]: falta gcloud services enable ..."
    assert api in lineas[0].split(), f"TODO [3]: gcloud services enable debe activar {api}"


# --- TODO [4]: cuenta de servicio ---------------------------------------------

def test_todo_4_comprueba_si_existe(codigo):
    assert not sin_completar(codigo, 4), "TODO [4]: falta sustituir el throw"
    assert contiene(codigo, r"if \(-not \(Existe-Recurso \{ gcloud iam service-accounts describe \$CUENTA_JOB \}\)\)"), \
        "TODO [4]: falta  if (-not (Existe-Recurso { gcloud iam service-accounts describe $CUENTA_JOB }))"


def test_todo_4_crea_la_cuenta(codigo):
    assert contiene(codigo, r"gcloud iam service-accounts create job-curso\b"), \
        "TODO [4]: falta gcloud iam service-accounts create job-curso ..."


def test_cada_comando_se_comprueba(codigo):
    cada_comando_comprobado(codigo, r"(\$\w+ = )?gcloud (billing|config set|services enable|iam service-accounts create)")


# --- En Google Cloud (después de ejecutar el script) --------------------------

@pytest.mark.gcp
def test_gcp_facturacion_activa(gcp):
    datos = gcp.json("billing", "projects", "describe", gcp.proyecto)
    assert datos and datos.get("billingEnabled"), \
        f"El proyecto {gcp.proyecto} no tiene facturación activa (Paso 7 de la guía)"


@pytest.mark.gcp
def test_gcp_region_por_defecto(gcp):
    region = gcp.ejecutar("config", "get-value", "run/region").stdout.strip()
    assert region == gcp.region, f"La región por defecto de Cloud Run es «{region}»: ejecuta el script"


@pytest.mark.gcp
def test_gcp_apis_activas(gcp):
    activas = {s["config"]["name"] for s in gcp.json("services", "list", "--enabled") or []}
    faltan = [api for api in APIS if api not in activas]
    assert not faltan, f"Faltan APIs por activar: {faltan}. Ejecuta el script del nivel 5"


@pytest.mark.gcp
def test_gcp_cuenta_de_servicio(gcp):
    correo = f"job-curso@{gcp.proyecto}.iam.gserviceaccount.com"
    assert gcp.json("iam", "service-accounts", "describe", correo), \
        f"No existe la cuenta de servicio {correo}. Ejecuta el script del nivel 5"
