import os
import sys


# El nombre que se usa si la variable de entorno NOMBRE no existe o está vacía
NOMBRE_POR_DEFECTO = "Mundo"


# Lee el nombre de la variable de entorno NOMBRE.
# strip() quita los espacios: "   " cuenta como vacía y se usa el valor por defecto.
def obtener_nombre():
    nombre = os.getenv("NOMBRE", "").strip()
    return nombre or NOMBRE_POR_DEFECTO


# El texto que muestra el programa
def crear_saludo(nombre):
    return f"Hola {nombre} al Mundo Docker con Variables de Entorno"


def main():
    print(crear_saludo(obtener_nombre()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
