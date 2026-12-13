# Verificación del Nivel 10: secretos con Secret Manager.
#   pytest tests/test_nivel_10.py -v
#   pytest tests/test_nivel_10.py -v -m "not docker and not gcp"   ← solo los rápidos

import pytest

from conftest import cada_comando_comprobado, contiene, ejecutar, sin_completar


@pytest.fixture(scope="module")
def nivel(cargar):
    return cargar("nivel_10/app.py")


# --- TODO [1]: enmascarar -----------------------------------------------------

@pytest.mark.parametrize("valor, esperado", [
    ("abcdef123", "ab*******"),
    ("abcde", "ab***"),
    ("abcd", "****"),
    ("abc", "***"),
    ("", ""),
])
def test_todo_1_enmascarar(nivel, valor, esperado):
    assert nivel.enmascarar(valor) == esperado, f"TODO [1]: enmascarar({valor!r}) debe ser {esperado!r}"


# --- TODO [2]: el programa principal ------------------------------------------

def test_todo_2_confirma_sin_mostrar_la_clave(nivel, monkeypatch, capsys):
    monkeypatch.setenv("CLAVE_API", "  secreto-muy-largo  ")
    assert nivel.main() == 0, "TODO [2]: con CLAVE_API definida, main devuelve 0"
    salida = capsys.readouterr().out
    esperado = "Clave recibida: se" + "*" * 15 + " (17 caracteres)"   # "secreto-muy-largo" tiene 17
    assert salida.strip() == esperado, \
        "TODO [2]: debe escribir 'Clave recibida: <enmascarada> (<n> caracteres)', sin los espacios del valor"
    assert "secreto-muy-largo" not in salida, "TODO [2]: ¡la clave completa no debe aparecer en la salida!"


def test_todo_2_sin_clave_falla(nivel, monkeypatch, capsys):
    monkeypatch.delenv("CLAVE_API", raising=False)
    assert nivel.main() == 1, "TODO [2]: sin CLAVE_API, main devuelve 1"
    assert "Falta la variable CLAVE_API" in capsys.readouterr().err, \
        "TODO [2]: sin CLAVE_API, el aviso se escribe en stderr"


# --- TODO [3] a [6]: el script ------------------------------------------------

@pytest.fixture
def codigo(script):
    return script("nivel_10/secreto.ps1")


def test_todo_3_activa_la_api(codigo):
    assert not sin_completar(codigo, 3), "TODO [3]: falta sustituir el throw"
    assert contiene(codigo, r"^gcloud services enable secretmanager\.googleapis\.com\b"), \
        "TODO [3]: falta gcloud services enable secretmanager.googleapis.com"


def test_todo_4_crea_el_secreto_si_no_existe(codigo):
    assert not sin_completar(codigo, 4), "TODO [4]: falta sustituir el throw"
    assert contiene(codigo, r"if \(-not \(Existe-Recurso \{ gcloud secrets describe \$SECRETO \}\)\)"), \
        "TODO [4]: falta  if (-not (Existe-Recurso { gcloud secrets describe $SECRETO }))"
    assert contiene(codigo, r"^gcloud secrets create \$SECRETO --replication-policy[= ]automatic"), \
        "TODO [4]: falta gcloud secrets create $SECRETO --replication-policy=automatic"


def test_todo_4_anade_el_valor(codigo):
    assert contiene(codigo, r"^gcloud secrets versions add \$SECRETO --data-file"), \
        "TODO [4]: falta el bloque que añade el valor (gcloud secrets versions add ...), sin los #"
    assert contiene(codigo, r"^Remove-Item \$archivo"), \
        "TODO [4]: el archivo temporal con el valor se borra (Remove-Item)"


def test_todo_5_permiso_de_lectura(codigo):
    assert not sin_completar(codigo, 5), "TODO [5]: falta sustituir el throw"
    linea = next((l for l in codigo.splitlines() if l.startswith("gcloud secrets add-iam-policy-binding")), "")
    assert linea, "TODO [5]: falta gcloud secrets add-iam-policy-binding $SECRETO ..."
    assert contiene(linea, r'--member[= ]"?serviceAccount:\$CUENTA_JOB"?'), \
        'TODO [5]: el miembro es --member="serviceAccount:$CUENTA_JOB"'
    assert contiene(linea, r'--role[= ]"?roles/secretmanager\.secretAccessor"?'), \
        'TODO [5]: el rol es --role="roles/secretmanager.secretAccessor"'


def test_todo_6_deploy_con_el_secreto(codigo):
    assert not sin_completar(codigo, 6), "TODO [6]: falta sustituir el throw"
    linea = next((l for l in codigo.splitlines() if l.startswith("gcloud run jobs deploy $JOB_SECRETO")), "")
    assert linea, "TODO [6]: falta gcloud run jobs deploy $JOB_SECRETO ..."
    for patron, mensaje in [
        (r"--image[= ]\$IMAGEN\b", "--image=$IMAGEN"),
        (r"--region[= ]\$REGION\b", "--region=$REGION"),
        (r"--service-account[= ]\$CUENTA_JOB\b", "--service-account=$CUENTA_JOB"),
        (r'--set-secrets[= ]"?CLAVE_API=\$\{?SECRETO\}?:latest"?', '--set-secrets="CLAVE_API=${SECRETO}:latest"'),
    ]:
        assert contiene(linea, patron), f"TODO [6]: a gcloud run jobs deploy le falta {mensaje}"


def test_cada_comando_se_comprueba(codigo):
    cada_comando_comprobado(
        codigo, r"gcloud (services enable|secrets (create|add-iam)|run jobs (deploy|execute)|logging read)")


# --- La imagen funciona (TODO [1] y [2]) -------------------------------------

@pytest.mark.docker
def test_imagen_con_y_sin_clave(construir):
    imagen = construir("nivel_10")
    con_clave = ejecutar(["docker", "run", "--rm", "-e", "CLAVE_API=abcdef123", imagen])
    assert con_clave.returncode == 0 and con_clave.stdout.strip() == "Clave recibida: ab******* (9 caracteres)"
    sin_clave = ejecutar(["docker", "run", "--rm", imagen])
    assert sin_clave.returncode == 1, "Sin CLAVE_API, el contenedor debe terminar con código 1"


# --- En Google Cloud (después de ejecutar el script) --------------------------

@pytest.mark.gcp
def test_gcp_secreto_y_permiso(gcp):
    assert gcp.json("secrets", "describe", "clave-api"), "No existe el secreto clave-api. Ejecuta el script del nivel 10"
    politica = gcp.json("secrets", "get-iam-policy", "clave-api") or {}
    lectores = [m for b in politica.get("bindings", []) if b["role"] == "roles/secretmanager.secretAccessor"
                for m in b.get("members", [])]
    assert f"serviceAccount:job-curso@{gcp.proyecto}.iam.gserviceaccount.com" in lectores, \
        "La cuenta job-curso debe tener roles/secretmanager.secretAccessor sobre el secreto"


@pytest.mark.gcp
def test_gcp_job_recibe_el_secreto(gcp):
    datos = gcp.json("run", "jobs", "describe", "secreto-job", f"--region={gcp.region}")
    assert datos, "No existe el job secreto-job. Ejecuta el script del nivel 10"
    variables = datos["spec"]["template"]["spec"]["template"]["spec"]["containers"][0].get("env", [])
    clave = next((v for v in variables if v["name"] == "CLAVE_API"), None)
    assert clave and "valueFrom" in clave, "El job debe recibir CLAVE_API desde el secreto (--set-secrets)"
