import os
import sys


# El trabajo que se reparte: diez archivos de ejemplo
ARCHIVOS = [f"factura_{numero:03}.pdf" for numero in range(1, 11)]


# Qué tarea soy y cuántas hay. Cloud Run lo indica en dos variables:
#   CLOUD_RUN_TASK_INDEX: el número de esta tarea (0, 1, 2...)
#   CLOUD_RUN_TASK_COUNT: el número total de tareas de la ejecución
# Fuera de Cloud Run no existen: el programa se comporta como una única tarea.
def leer_tarea():
    indice = int(os.getenv("CLOUD_RUN_TASK_INDEX", "0"))
    total = int(os.getenv("CLOUD_RUN_TASK_COUNT", "1"))
    return indice, total


# Los elementos que le tocan a una tarea: uno de cada `total`, empezando por `indice`.
# Con 10 elementos y 3 tareas: la 0 recibe 4, la 1 recibe 3 y la 2 recibe 3.
def repartir(elementos, indice, total):
    return elementos[indice::total]


def main():
    indice, total = leer_tarea()
    mios = repartir(ARCHIVOS, indice, total)

    print(f"Tarea {indice + 1} de {total}: procesa {len(mios)} archivos")
    for archivo in mios:
        print(f"  Tarea {indice + 1}: {archivo} procesado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
