# conftest.py de los tests de verificación: pytest lo lee antes de los tests.
#
# Por defecto los tests revisan TU código, en la carpeta ejercicios/.
# Con la opción --solucion revisan la carpeta solucion/ (sirve para ver
# que los tests funcionan, o para comparar):
#
#   pytest tests/test_nivel_01.py              ← revisa ejercicios/
#   pytest tests/test_nivel_01.py --solucion   ← revisa solucion/
#
# Hay tres tipos de test:
#   - sin marca: revisan el código Python, el Dockerfile o el script como texto.
#     No necesitan nada más que Python.
#   - docker:    construyen la imagen y ejecutan el contenedor. Se saltan (skip)
#                si Docker no está en marcha.
#   - gcp:       consultan Google Cloud con gcloud. Se saltan si gcloud no está
#                instalado o no tiene sesión iniciada y proyecto elegido.

import importlib.util
import json
import os
import re
import shutil
import subprocess
import uuid
from pathlib import Path
from types import SimpleNamespace

import pytest


RAIZ = Path(__file__).resolve().parent.parent


def pytest_addoption(parser):
    parser.addoption(
        "--solucion",
        action="store_true",
        help="verifica la carpeta solucion/ en lugar de ejercicios/",
    )


def carpeta_a_verificar(config):
    return RAIZ / ("solucion" if config.getoption("--solucion") else "ejercicios")


def pytest_report_header(config):
    # Se muestra al principio de la ejecución: así se sabe qué carpeta se revisa
    return f"Carpeta verificada: {carpeta_a_verificar(config).name}/"


@pytest.fixture(scope="session")
def carpeta(request):
    """La carpeta que se verifica: ejercicios/ (o solucion/ con --solucion)."""
    return carpeta_a_verificar(request.config)


@pytest.fixture(scope="module")
def cargar(request):
    """Importa un archivo .py de un nivel (p. ej. "nivel_01/app.py") y lo devuelve como módulo.

    Varios niveles tienen un archivo app.py: cada uno se carga con un nombre
    propio ("nivel_01_app") para que no se mezclen.
    """
    carpeta = carpeta_a_verificar(request.config)

    def _cargar(ruta_relativa):
        ruta = carpeta / ruta_relativa
        if not ruta.exists():
            pytest.fail(f"No existe el archivo {ruta}")
        nombre = f"{ruta.parent.name}_{ruta.stem}"
        especificacion = importlib.util.spec_from_file_location(nombre, ruta)
        modulo = importlib.util.module_from_spec(especificacion)
        especificacion.loader.exec_module(modulo)
        return modulo

    return _cargar


# ---------------------------------------------------------------------------
# Leer archivos que no son Python: Dockerfile y scripts
# ---------------------------------------------------------------------------

def _leer(ruta):
    if not ruta.exists():
        pytest.fail(f"No existe el archivo {ruta}")
    return ruta.read_text(encoding="utf-8-sig")   # -sig: ignora el BOM de los .ps1


def _unir_lineas(texto, continuacion):
    """Quita los comentarios y une las líneas partidas con `continuacion` al final."""
    lineas = []
    pendiente = ""
    for linea in texto.splitlines():
        limpia = linea.strip()
        if not pendiente and (not limpia or limpia.startswith("#")):
            continue
        if limpia.startswith("#"):          # comentario dentro de una línea partida
            continue
        if limpia.endswith(continuacion):
            pendiente += limpia[: -len(continuacion)].rstrip() + " "
            continue
        lineas.append(pendiente + limpia)
        pendiente = ""
    if pendiente:
        lineas.append(pendiente.strip())
    return lineas


@pytest.fixture
def dockerfile(carpeta):
    """Lee un Dockerfile y devuelve sus instrucciones como lista de (INSTRUCCIÓN, argumentos).

    Uso: dockerfile("nivel_02/Dockerfile")  →  [("FROM", "python:3.13-slim"), ...]
    Se quitan los comentarios y se unen las líneas partidas con "\\".
    """

    def _leer_dockerfile(ruta_relativa):
        instrucciones = []
        for linea in _unir_lineas(_leer(carpeta / ruta_relativa), "\\"):
            partes = linea.split(None, 1)
            instrucciones.append((partes[0].upper(), partes[1] if len(partes) > 1 else ""))
        return instrucciones

    return _leer_dockerfile


@pytest.fixture
def script(carpeta):
    """Lee un script de PowerShell (.ps1) y devuelve su código sin comentarios.

    Las líneas partidas con el acento grave (`) se unen en una sola, y los
    espacios repetidos se reducen a uno: así un comando se busca con una
    expresión regular aunque esté escrito en varias líneas.
    """

    def _leer_script(ruta_relativa):
        lineas = _unir_lineas(_leer(carpeta / ruta_relativa), "`")
        return "\n".join(re.sub(r"\s+", " ", linea) for linea in lineas)

    return _leer_script


def sin_completar(codigo, numero):
    """True si el código todavía tiene el aviso 'Completa el TODO [n]'."""
    return f"Completa el TODO [{numero}]" in codigo


def contiene(codigo, patron):
    """True si alguna línea del script cumple la expresión regular (sin distinguir mayúsculas)."""
    return re.search(patron, codigo, re.IGNORECASE | re.MULTILINE) is not None


def cada_comando_comprobado(codigo, patron):
    """Comprueba que cada línea que empieza por `patron` va seguida de su Comprobar-Paso."""
    lineas = codigo.splitlines()
    for posicion, linea in enumerate(lineas):
        if re.match(patron, linea, re.IGNORECASE):
            siguiente = lineas[posicion + 1] if posicion + 1 < len(lineas) else ""
            assert siguiente.startswith("Comprobar-Paso"),                 f"Después de «{linea}» falta su línea Comprobar-Paso"


# ---------------------------------------------------------------------------
# Docker
# ---------------------------------------------------------------------------

def ejecutar(comando, **opciones):
    """Ejecuta un comando y devuelve el resultado (con la salida como texto UTF-8)."""
    return subprocess.run(
        comando, capture_output=True, text=True, encoding="utf-8", errors="replace", **opciones
    )


@pytest.fixture(scope="session")
def docker():
    """Los tests marcados docker se saltan (skip) si Docker no está en marcha."""
    if shutil.which("docker") is None:
        pytest.skip("Docker no está instalado")
    try:
        resultado = ejecutar(["docker", "info"], timeout=30)
    except subprocess.TimeoutExpired:
        pytest.skip("Docker no responde: ¿está Docker Desktop iniciado?")
    if resultado.returncode != 0:
        pytest.skip("Docker no está en marcha: inicia Docker Desktop para este test")


@pytest.fixture
def construir(docker, carpeta):
    """Construye la imagen de una carpeta de nivel y la borra al terminar el test.

    Uso: etiqueta = construir("nivel_02")  →  "curso-test-nivel_02:<aleatorio>"
    """
    creadas = []

    def _construir(carpeta_nivel):
        etiqueta = f"curso-test-{carpeta_nivel.replace('_', '-')}:{uuid.uuid4().hex[:8]}"
        resultado = ejecutar(["docker", "build", "-q", "-t", etiqueta, str(carpeta / carpeta_nivel)])
        assert resultado.returncode == 0, (
            f"docker build falló en {carpeta_nivel}:\n{resultado.stderr[-1500:]}"
        )
        creadas.append(etiqueta)
        return etiqueta

    yield _construir
    for etiqueta in creadas:
        ejecutar(["docker", "image", "rm", "-f", etiqueta])


@pytest.fixture(scope="session")
def powershell():
    """El ejecutable de PowerShell: powershell (Windows) o pwsh (PowerShell 7, cualquier sistema)."""
    for nombre in ("pwsh", "powershell"):
        ruta = shutil.which(nombre)
        if ruta:
            return ruta
    pytest.skip("PowerShell no está instalado")


@pytest.fixture
def ejecutar_ps1(powershell, carpeta):
    """Ejecuta un script .ps1 de la carpeta verificada y devuelve el resultado."""

    def _ejecutar(ruta_relativa, timeout=300):
        return ejecutar(
            [powershell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(carpeta / ruta_relativa)],
            timeout=timeout,
        )

    return _ejecutar


# ---------------------------------------------------------------------------
# Google Cloud
# ---------------------------------------------------------------------------

def _buscar_gcloud():
    ruta = shutil.which("gcloud")
    if ruta:
        return ruta
    # En Windows, una terminal abierta antes de instalar gcloud no tiene su carpeta en el PATH
    local = os.environ.get("LOCALAPPDATA", "")
    candidata = Path(local) / "Google/Cloud SDK/google-cloud-sdk/bin/gcloud.cmd"
    return str(candidata) if local and candidata.exists() else None


def valor_de_config(carpeta, variable):
    """Lee un valor de config.ps1, p. ej. valor_de_config(carpeta, "REGION") → "us-central1"."""
    texto = (carpeta / "config.ps1").read_text(encoding="utf-8-sig")
    encontrado = re.search(rf'^\${variable}\s*=\s*"([^"]*)"', texto, re.MULTILINE)
    assert encontrado, f"config.ps1 debe definir ${variable}"
    return encontrado.group(1)


@pytest.fixture(scope="session")
def gcp(request):
    """Los tests marcados gcp se saltan (skip) si gcloud no tiene sesión ni proyecto.

    Devuelve un objeto con:
      .proyecto, .region, .repositorio, .job   (de gcloud y de config.ps1)
      .ejecutar("run", "jobs", "list")         → resultado del comando
      .json("run", "jobs", "describe", "x")    → la respuesta como dict/list, o None si falla
    """
    ruta = _buscar_gcloud()
    if ruta is None:
        pytest.skip("gcloud no está instalado (se necesita desde el nivel 5)")

    def _ejecutar(*argumentos):
        return ejecutar([ruta, *argumentos], timeout=180,
                        env={**os.environ, "CLOUDSDK_CORE_DISABLE_PROMPTS": "1"})

    proyecto = _ejecutar("config", "get-value", "project").stdout.strip()
    cuenta = _ejecutar("config", "get-value", "account").stdout.strip()
    if not proyecto or not cuenta:
        pytest.skip("gcloud no tiene sesión o proyecto: ejecuta gcloud init")

    def _json(*argumentos):
        resultado = _ejecutar(*argumentos, "--format=json")
        if resultado.returncode != 0:
            return None
        return json.loads(resultado.stdout or "null")

    carpeta = carpeta_a_verificar(request.config)
    return SimpleNamespace(
        proyecto=proyecto,
        region=valor_de_config(carpeta, "REGION"),
        repositorio=valor_de_config(carpeta, "REPOSITORIO"),
        job=valor_de_config(carpeta, "JOB"),
        ejecutar=_ejecutar,
        json=_json,
    )
