# =============================================================================
# EJERCICIO – Nivel 8: reintentos y códigos de salida
#
# Objetivo:  un programa que falla a propósito en los primeros intentos, para
#            ver cómo Cloud Run reintenta una tarea que termina con error.
#            Cloud Run indica el número de intento en CLOUD_RUN_TASK_ATTEMPT
#            (0, 1, 2...) y FALLOS_SIMULADOS dice cuántos intentos deben fallar.
# Enunciado: How-To-Cloud-Run-Job.md → Parte 5 → Nivel 8 → Ejercicio del nivel 8
#
# Completa los TODO [1] a [3] aquí, los TODO [4] y [5] en reintentos.ps1, y después:
#   Comprueba:  pytest tests/test_nivel_08.py -v
#   Ejecuta:    $env:FALLOS_SIMULADOS=1; python ejercicios/nivel_08/app.py; $LASTEXITCODE
#   Compara:    solucion/nivel_08/app.py
# =============================================================================

import os
import sys


# TODO [1] Lee una variable de entorno como número entero.
#   - Si no existe o está vacía (después de strip), devuelve por_defecto.
#   - Si no es un número ("dos"), devuelve por_defecto en lugar de fallar.
#   Pista: int(texto) lanza ValueError si el texto no es un número:  try / except ValueError
def leer_entero(nombre, por_defecto=0):
    raise NotImplementedError("Completa el TODO [1]")


# TODO [2] True si este intento debe fallar: los primeros `fallos_simulados` intentos fallan.
#   Los intentos se cuentan desde 0: con 2 fallos simulados, fallan el 0 y el 1, y el 2 no.
def debe_fallar(intento, fallos_simulados):
    raise NotImplementedError("Completa el TODO [2]")


# TODO [3] Programa principal.
#   - intento = leer_entero("CLOUD_RUN_TASK_ATTEMPT") y fallos = leer_entero("FALLOS_SIMULADOS")
#   - Si debe_fallar: escribe en stderr  "Intento <n>: error simulado (<fallos> fallos programados)"
#     y devuelve 1.
#   - Si no: escribe (en stdout)  "Intento <n>: trabajo terminado"  y devuelve 0.
#   Pista: print(texto, file=sys.stderr) escribe en la salida de errores.
def main():
    raise NotImplementedError("Completa el TODO [3]")


if __name__ == "__main__":
    sys.exit(main())
