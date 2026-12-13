# Verificación del Nivel 12: limpieza.
#   pytest tests/test_nivel_12.py -v
#   pytest tests/test_nivel_12.py -v -m "not gcp"   ← sin consultar Google Cloud
#
# Los tests gcp comprueban que ya no queda nada: solo pasan DESPUÉS de ejecutar
# el script (y harán fallar los tests gcp de los niveles 5 a 11).

import pytest

from conftest import contiene, sin_completar


@pytest.fixture
def codigo(script):
    return script("nivel_12/limpiar.ps1")


def test_todo_1_borra_los_jobs(codigo):
    assert not sin_completar(codigo, 1), "TODO [1]: falta sustituir el throw"
    assert contiene(codigo, r"^foreach \(\$nombreJob in \$JOBS\)"), "TODO [1]: falta  foreach ($nombreJob in $JOBS) { ... }"
    assert contiene(codigo, r"Existe-Recurso \{ gcloud run jobs describe \$nombreJob --region[= ]\$REGION \}"), \
        "TODO [1]: cada job se borra solo si existe: Existe-Recurso { gcloud run jobs describe $nombreJob --region=$REGION }"
    assert contiene(codigo, r"^gcloud run jobs delete \$nombreJob --region[= ]\$REGION\b"), \
        "TODO [1]: falta gcloud run jobs delete $nombreJob --region=$REGION"


def test_todo_2_borra_el_secreto(codigo):
    assert not sin_completar(codigo, 2), "TODO [2]: falta sustituir el throw"
    assert contiene(codigo, r"Existe-Recurso \{ gcloud secrets describe \$SECRETO \}"), \
        "TODO [2]: el secreto se borra solo si existe: Existe-Recurso { gcloud secrets describe $SECRETO }"
    assert contiene(codigo, r"^gcloud secrets delete \$SECRETO\b"), "TODO [2]: falta gcloud secrets delete $SECRETO"


def test_todo_3_borra_las_cuentas(codigo):
    assert not sin_completar(codigo, 3), "TODO [3]: falta sustituir el throw"
    assert contiene(codigo, r"^foreach \(\$cuenta in \$CUENTAS\)"), "TODO [3]: falta  foreach ($cuenta in $CUENTAS) { ... }"
    assert contiene(codigo, r"Existe-Recurso \{ gcloud iam service-accounts describe \$cuenta \}"), \
        "TODO [3]: cada cuenta se borra solo si existe"
    assert contiene(codigo, r"^gcloud iam service-accounts delete \$cuenta\b"), \
        "TODO [3]: falta gcloud iam service-accounts delete $cuenta"


def test_todo_4_borra_el_repositorio(codigo):
    assert not sin_completar(codigo, 4), "TODO [4]: falta sustituir el throw"
    assert contiene(codigo, r"Existe-Recurso \{ gcloud artifacts repositories describe \$REPOSITORIO --location[= ]\$REGION \}"), \
        "TODO [4]: el repositorio se borra solo si existe"
    assert contiene(codigo, r"^gcloud artifacts repositories delete \$REPOSITORIO --location[= ]\$REGION\b"), \
        "TODO [4]: falta gcloud artifacts repositories delete $REPOSITORIO --location=$REGION"


def test_cada_borrado_se_comprueba(codigo):
    lineas = codigo.splitlines()
    for posicion, linea in enumerate(lineas):
        if contiene(linea, r"^gcloud .* delete "):
            assert lineas[posicion + 1].startswith("Comprobar-Paso"), \
                f"Después de «{linea}» falta su línea Comprobar-Paso"


# --- En Google Cloud (después de ejecutar el script) --------------------------

@pytest.mark.gcp
def test_gcp_no_quedan_jobs(gcp):
    jobs = gcp.json("run", "jobs", "list", f"--region={gcp.region}") or []
    del_curso = [j["metadata"]["name"] for j in jobs
                 if j["metadata"]["name"] in (gcp.job, "reintentos-job", "paralelo-job", "secreto-job")]
    assert not del_curso, f"Quedan jobs del curso: {del_curso}. Ejecuta el script del nivel 12"


@pytest.mark.gcp
def test_gcp_no_queda_el_repositorio(gcp):
    assert gcp.json("artifacts", "repositories", "describe", gcp.repositorio, f"--location={gcp.region}") is None, \
        f"Queda el repositorio {gcp.repositorio}. Ejecuta el script del nivel 12"


@pytest.mark.gcp
def test_gcp_no_quedan_cuentas(gcp):
    for nombre in ("job-curso", "programador-curso"):
        correo = f"{nombre}@{gcp.proyecto}.iam.gserviceaccount.com"
        assert gcp.json("iam", "service-accounts", "describe", correo) is None, \
            f"Queda la cuenta de servicio {correo}. Ejecuta el script del nivel 12"
