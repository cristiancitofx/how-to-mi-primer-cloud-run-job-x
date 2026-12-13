# =============================================================================
# EJERCICIO – Nivel 9: tareas en paralelo
#
# Objetivo:  repartir un trabajo (10 archivos) entre varias tareas que Cloud
#            Run ejecuta a la vez. Cada tarea sabe quién es por dos variables:
#            CLOUD_RUN_TASK_INDEX (0, 1, 2...) y CLOUD_RUN_TASK_COUNT (el total).
# Enunciado: How-To-Cloud-Run-Job.md → Parte 5 → Nivel 9 → Ejercicio del nivel 9
#
# Completa los TODO [1] a [3] aquí, los TODO [4] y [5] en paralelo.ps1, y después:
#   Comprueba:  pytest tests/test_nivel_09.py -v
#   Ejecuta:    $env:CLOUD_RUN_TASK_INDEX=1; $env:CLOUD_RUN_TASK_COUNT=3; python ejercicios/nivel_09/app.py
#   Compara:    solucion/nivel_09/app.py
# =============================================================================

import os
import sys


# El trabajo que se reparte: diez archivos de ejemplo
ARCHIVOS = [f"factura_{numero:03}.pdf" for numero in range(1, 11)]


# TODO [1] Qué tarea soy y cuántas hay: devuelve la tupla (indice, total), como enteros.
#   - indice: CLOUD_RUN_TASK_INDEX, o 0 si no existe
#   - total:  CLOUD_RUN_TASK_COUNT, o 1 si no existe
#   (fuera de Cloud Run no existen: el programa se comporta como una única tarea)
#   Pista: int(os.getenv("NOMBRE", "valor por defecto"))
def leer_tarea():
    raise NotImplementedError("Completa el TODO [1]")


# TODO [2] Los elementos que le tocan a una tarea: uno de cada `total`, empezando por `indice`.
#   Con 10 elementos y 3 tareas: la 0 recibe los elementos 0, 3, 6, 9; la 1, los 1, 4, 7...
#   Así, entre todas las tareas, cada elemento se procesa exactamente una vez.
#   Pista: las listas aceptan  lista[inicio::paso]
def repartir(elementos, indice, total):
    raise NotImplementedError("Completa el TODO [2]")


# TODO [3] Programa principal.
#   - Lee (indice, total) y reparte ARCHIVOS.
#   - Escribe:  "Tarea <indice + 1> de <total>: procesa <cantidad> archivos"
#   - Y por cada archivo:  "  Tarea <indice + 1>: <archivo> procesado"
#   - Devuelve 0.
#   (se muestra indice + 1 porque las personas cuentan desde 1, aunque Cloud Run cuente desde 0)
def main():
    raise NotImplementedError("Completa el TODO [3]")


if __name__ == "__main__":
    sys.exit(main())
