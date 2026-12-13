# =============================================================================
# EJERCICIO – Nivel 1: un programa Python listo para un contenedor
#
# Objetivo:  el programa que ejecutará el contenedor. Escribe un saludo y
#            termina con un código de salida, que Docker y Cloud Run leen
#            para saber si terminó bien.
# Enunciado: How-To-Cloud-Run-Job.md → Parte 3 → Nivel 1 → Ejercicio del nivel 1
#
# Completa los TODO [1] a [3] y después:
#   Comprueba:  pytest tests/test_nivel_01.py -v
#   Ejecuta:    python ejercicios/nivel_01/app.py
#   Compara:    solucion/nivel_01/app.py
# =============================================================================

import sys


# TODO [1] El texto que muestra el programa.
#   Devuelve exactamente:  Hola Mundo Docker
def crear_saludo():
    raise NotImplementedError("Completa el TODO [1]")


# TODO [2] Programa principal.
#   - Escribe en pantalla (print) el texto de crear_saludo().
#   - Devuelve 0, el código de salida que significa "todo bien".
def main():
    raise NotImplementedError("Completa el TODO [2]")


# TODO [3] Entregar el código de salida al sistema.
#   Ahora se llama a main() pero su resultado se pierde: el programa siempre
#   termina con 0, aunque main() devuelva otro número.
#   Pista: sys.exit(valor) termina el programa con ese código de salida.
if __name__ == "__main__":
    main()
