import os
import sys


# Oculta un valor secreto para poder mostrarlo en los logs:
# deja ver los dos primeros caracteres y cambia el resto por asteriscos.
# Los valores de 4 caracteres o menos se ocultan por completo.
def enmascarar(valor):
    if len(valor) <= 4:
        return "*" * len(valor)
    return valor[:2] + "*" * (len(valor) - 2)


def main():
    # Cloud Run entrega el secreto como una variable de entorno más (--set-secrets)
    clave = os.getenv("CLAVE_API", "").strip()

    if not clave:
        print("Falta la variable CLAVE_API: el job necesita el secreto", file=sys.stderr)
        return 1

    # Nunca se escribe el secreto completo: los logs los pueden leer otras personas
    print(f"Clave recibida: {enmascarar(clave)} ({len(clave)} caracteres)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
