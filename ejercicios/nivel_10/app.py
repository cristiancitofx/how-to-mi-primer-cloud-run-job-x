# =============================================================================
# EJERCICIO – Nivel 10: secretos con Secret Manager
#
# Objetivo:  un programa que recibe una clave secreta (CLAVE_API) y confirma
#            que la recibió SIN escribirla en los logs.
# Enunciado: How-To-Cloud-Run-Job.md → Parte 5 → Nivel 10 → Ejercicio del nivel 10
#
# Completa los TODO [1] y [2] aquí, los TODO [3] a [6] en secreto.ps1, y después:
#   Comprueba:  pytest tests/test_nivel_10.py -v
#   Ejecuta:    $env:CLAVE_API="abcdef123"; python ejercicios/nivel_10/app.py
#   Compara:    solucion/nivel_10/app.py
# =============================================================================

import os
import sys


# TODO [1] Oculta un valor secreto para poder mostrarlo en los logs.
#   - Deja ver los dos primeros caracteres y cambia el resto por asteriscos:
#       "abcdef123"  →  "ab*******"
#   - Los valores de 4 caracteres o menos se ocultan por completo:  "abc" → "***"
#   Pista: "*" * 5 → "*****"   y   valor[:2] son los dos primeros caracteres
def enmascarar(valor):
    raise NotImplementedError("Completa el TODO [1]")


# TODO [2] Programa principal.
#   - Lee CLAVE_API (sin espacios al principio ni al final; "" si no existe).
#   - Si está vacía: escribe en stderr  "Falta la variable CLAVE_API: el job necesita el secreto"
#     y devuelve 1.
#   - Si no: escribe  "Clave recibida: <clave enmascarada> (<n> caracteres)"  y devuelve 0.
#   ¡Nunca escribas la clave completa!
def main():
    raise NotImplementedError("Completa el TODO [2]")


if __name__ == "__main__":
    sys.exit(main())
