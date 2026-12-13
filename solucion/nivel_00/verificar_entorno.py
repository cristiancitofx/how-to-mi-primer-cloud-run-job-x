import shutil
import subprocess
import sys


# Versión mínima de Python para los tests y scripts del curso
VERSION_MINIMA = (3, 10)


# La versión de Python que ejecuta este programa, como texto: "3.13.1"
def version_python():
    return ".".join(str(numero) for numero in sys.version_info[:3])


# True si la versión (mayor, menor) alcanza la mínima
def python_compatible(version=sys.version_info):
    return tuple(version[:2]) >= VERSION_MINIMA


# True si el programa existe en el PATH del sistema
def comando_disponible(nombre):
    return shutil.which(nombre) is not None


# True si el motor de Docker responde (Docker Desktop iniciado)
def docker_en_marcha():
    if not comando_disponible("docker"):
        return False
    try:
        resultado = subprocess.run(["docker", "info"], capture_output=True, timeout=30)
    except subprocess.TimeoutExpired:
        return False
    return resultado.returncode == 0


def main():
    comprobaciones = [
        (f"Python {version_python()} (mínimo 3.10)", python_compatible()),
        ("git instalado", comando_disponible("git")),
        ("Docker instalado", comando_disponible("docker")),
        ("Docker en marcha", docker_en_marcha()),
    ]

    for descripcion, correcto in comprobaciones:
        print(("[OK]    " if correcto else "[FALTA] ") + descripcion)

    # gcloud solo se necesita desde el nivel 5 (Google Cloud): no cuenta para el resultado
    estado = "[OK]    " if comando_disponible("gcloud") else "[NIVEL 5] "
    print(estado + "gcloud instalado (se necesita desde el nivel 5)")

    if all(correcto for _, correcto in comprobaciones):
        print("\nEntorno listo para la Parte 3 (Docker en tu equipo).")
        return 0

    print("\nFalta algo: revisa la Parte 1 de la guía.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
