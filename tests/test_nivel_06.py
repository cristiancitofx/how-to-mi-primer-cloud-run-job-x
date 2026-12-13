# Verificación del Nivel 6: subir la imagen a Artifact Registry.
#   pytest tests/test_nivel_06.py -v
#   pytest tests/test_nivel_06.py -v -m "not gcp"   ← sin consultar Google Cloud

import pytest

from conftest import cada_comando_comprobado, contiene, sin_completar


RUTA = "nivel_06/subir_imagen.ps1"


@pytest.fixture
def codigo(script):
    return script(RUTA)


# --- TODO [1]: el repositorio -------------------------------------------------

def test_todo_1_comprueba_si_existe(codigo):
    assert not sin_completar(codigo, 1), "TODO [1]: falta sustituir el throw"
    assert contiene(codigo, r"if \(-not \(Existe-Recurso \{ gcloud artifacts repositories describe \$REPOSITORIO --location[= ]\$REGION \}\)\)"), \
        "TODO [1]: falta  if (-not (Existe-Recurso { gcloud artifacts repositories describe $REPOSITORIO --location=$REGION }))"


def test_todo_1_crea_el_repositorio(codigo):
    assert contiene(codigo, r"^gcloud artifacts repositories create \$REPOSITORIO\b"), \
        "TODO [1]: falta gcloud artifacts repositories create $REPOSITORIO ..."
    linea = next(l for l in codigo.splitlines() if "artifacts repositories create" in l)
    assert contiene(linea, r"--repository-format[= ]docker\b"), "TODO [1]: el repositorio debe ser de formato docker"
    assert contiene(linea, r"--location[= ]\$REGION\b"), "TODO [1]: el repositorio va en --location=$REGION"


# --- TODO [2]: credenciales de Docker -----------------------------------------

def test_todo_2_configura_docker(codigo):
    assert not sin_completar(codigo, 2), "TODO [2]: falta sustituir el throw"
    assert contiene(codigo, r'^gcloud auth configure-docker "?\$REGION-docker\.pkg\.dev"?'), \
        'TODO [2]: falta gcloud auth configure-docker "$REGION-docker.pkg.dev"'


# --- TODO [3]: construir para linux/amd64 -------------------------------------

def test_todo_3_construye_para_amd64(codigo):
    assert not sin_completar(codigo, 3), "TODO [3]: falta sustituir el throw"
    lineas = [l for l in codigo.splitlines() if l.lower().startswith("docker build")]
    assert lineas, "TODO [3]: falta docker build ..."
    assert contiene(lineas[0], r"--platform[= ]linux/amd64\b"), \
        "TODO [3]: la imagen se construye con --platform linux/amd64 (la arquitectura de Cloud Run)"
    assert contiene(lineas[0], r"-t \$IMAGEN\b"), "TODO [3]: la etiqueta de la imagen es -t $IMAGEN"
    assert contiene(lineas[0], r"\$PSScriptRoot\s*$"), "TODO [3]: la carpeta que se construye es $PSScriptRoot"


# --- TODO [4]: subir la imagen ------------------------------------------------

def test_todo_4_sube_la_imagen(codigo):
    assert not sin_completar(codigo, 4), "TODO [4]: falta sustituir el throw"
    assert contiene(codigo, r"^docker push \$IMAGEN\b"), "TODO [4]: falta docker push $IMAGEN"


def test_cada_comando_se_comprueba(codigo):
    cada_comando_comprobado(codigo, r"gcloud (artifacts repositories create|auth)|docker (build|push)")


# --- En Google Cloud (después de ejecutar el script) --------------------------

@pytest.mark.gcp
def test_gcp_repositorio_docker(gcp):
    datos = gcp.json("artifacts", "repositories", "describe", gcp.repositorio, f"--location={gcp.region}")
    assert datos, f"No existe el repositorio {gcp.repositorio} en {gcp.region}. Ejecuta el script del nivel 6"
    assert datos.get("format") == "DOCKER", "El repositorio debe ser de formato docker"


@pytest.mark.gcp
def test_gcp_imagen_subida(gcp):
    ruta = f"{gcp.region}-docker.pkg.dev/{gcp.proyecto}/{gcp.repositorio}/hola-mundo"
    imagenes = gcp.json("artifacts", "docker", "images", "list", ruta, "--include-tags") or []
    etiquetas = set()
    for imagen in imagenes:
        tags = imagen.get("tags") or []
        etiquetas.update(tags.split(",") if isinstance(tags, str) else tags)   # texto o lista, según la versión
    assert "v1" in etiquetas, f"No está la imagen {ruta}:v1. Ejecuta el script del nivel 6"
