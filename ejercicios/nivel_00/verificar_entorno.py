# =============================================================================
# EJERCICIO – Nivel 0: verificar el entorno
#
# Objetivo:  un programa que comprueba que tu equipo tiene lo necesario para
#            el curso: Python, git y Docker (instalado y en marcha).
# Enunciado: How-To-Cloud-Run-Job.md → Parte 1 → Paso 5 → Ejercicio del nivel 0
#
# Completa los TODO [1] a [4] y después:
#   Comprueba:  pytest tests/test_nivel_00.py -v
#   Ejecuta:    python ejercicios/nivel_00/verificar_entorno.py
#   Compara:    solucion/nivel_00/verificar_entorno.py
# =============================================================================

import shutil
import subprocess
import sys


# Versión mínima de Python para los tests y scripts del curso
VERSION_MINIMA = (3, 10)


# TODO [1] La versión de Python que ejecuta este programa, como texto: "3.13.1".
#   sys.version_info contiene los números: (3, 13, 1, 'final', 0).
#   Pista: une los tres primeros con puntos:  ".".join(...)  (cada número con str)
def version_python():
    raise NotImplementedError("Completa el TODO [1]")


# TODO [2] True si la versión (mayor, menor) alcanza la mínima.
#   Recibe algo como (3, 13, 1, ...) o (3, 9): solo cuentan los dos primeros números.
#   Pista: las tuplas se comparan en orden:  (3, 13) >= (3, 10) → True
def python_compatible(version=sys.version_info):
    raise NotImplementedError("Completa el TODO [2]")


# TODO [3] True si el programa existe en el PATH del sistema.
#   Pista: shutil.which(nombre) devuelve la ruta del programa, o None si no existe.
def comando_disponible(nombre):
    raise NotImplementedError("Completa el TODO [3]")


# TODO [4] True si el motor de Docker responde (Docker Desktop iniciado).
#   - Si el comando docker no existe, devuelve False sin ejecutar nada.
#   - Ejecuta "docker info" con subprocess.run(lista, capture_output=True, timeout=30).
#   - Responde si el código de salida (returncode) es 0.
#   - Si se agota el tiempo (subprocess.TimeoutExpired), devuelve False.
#   Pista: usa comando_disponible del TODO [3].
def docker_en_marcha():
    raise NotImplementedError("Completa el TODO [4]")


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
