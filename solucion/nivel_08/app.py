import os
import sys


# Lee una variable de entorno como número entero.
# Si no existe, está vacía o no es un número, devuelve el valor por defecto.
def leer_entero(nombre, por_defecto=0):
    valor = os.getenv(nombre, "").strip()
    try:
        return int(valor) if valor else por_defecto
    except ValueError:
        return por_defecto


# True si este intento debe fallar: los primeros `fallos_simulados` intentos fallan.
# Los intentos se cuentan desde 0: con 2 fallos simulados, fallan el 0 y el 1.
def debe_fallar(intento, fallos_simulados):
    return intento < fallos_simulados


def main():
    # Cloud Run indica en CLOUD_RUN_TASK_ATTEMPT el número de intento de la tarea (0, 1, 2...)
    intento = leer_entero("CLOUD_RUN_TASK_ATTEMPT")
    fallos = leer_entero("FALLOS_SIMULADOS")

    if debe_fallar(intento, fallos):
        # Los errores van a stderr: Cloud Run los guarda aparte, en el log run.googleapis.com/stderr
        print(f"Intento {intento}: error simulado ({fallos} fallos programados)", file=sys.stderr)
        return 1

    print(f"Intento {intento}: trabajo terminado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
