import sys


# El texto que muestra el programa
def crear_saludo():
    return "Hola Mundo Docker"


# Programa principal: escribe el saludo y devuelve el código de salida (0 = todo bien)
def main():
    print(crear_saludo())
    return 0


# sys.exit entrega el código de salida al sistema: Docker y Cloud Run lo leen
# para saber si el programa terminó bien (0) o con un error (distinto de 0)
if __name__ == "__main__":
    sys.exit(main())
