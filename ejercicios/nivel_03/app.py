# =============================================================================
# EJERCICIO – Nivel 3: variables de entorno
#
# Objetivo:  el saludo cambia según la variable de entorno NOMBRE, que se
#            define en la imagen (Dockerfile), al ejecutar el contenedor
#            (docker run -e) o, más adelante, en el Cloud Run Job.
# Enunciado: How-To-Cloud-Run-Job.md → Parte 3 → Nivel 3 → Ejercicio del nivel 3
#
# Completa los TODO [1] y [2] aquí, el TODO [3] en el Dockerfile, y después:
#   Comprueba:  pytest tests/test_nivel_03.py -v
#   Ejecuta:    python ejercicios/nivel_03/app.py
#   Compara:    solucion/nivel_03/app.py
# =============================================================================

import os
import sys


# El nombre que se usa si la variable de entorno NOMBRE no existe o está vacía
NOMBRE_POR_DEFECTO = "Mundo"


# TODO [1] Lee el nombre de la variable de entorno NOMBRE.
#   - Si NOMBRE no existe, está vacía o solo tiene espacios, devuelve NOMBRE_POR_DEFECTO.
#   - Si tiene un valor, devuélvelo sin los espacios del principio y del final.
#   Pista: os.getenv("NOMBRE", "") devuelve "" si no existe;  texto.strip() quita los espacios;
#          valor or otro  devuelve otro cuando valor es "".
def obtener_nombre():
    raise NotImplementedError("Completa el TODO [1]")


# TODO [2] El texto que muestra el programa. Para nombre="Ana" devuelve:
#   Hola Ana al Mundo Docker con Variables de Entorno
#   Pista: un f-string:  f"Hola {nombre} ..."
def crear_saludo(nombre):
    raise NotImplementedError("Completa el TODO [2]")


def main():
    print(crear_saludo(obtener_nombre()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
