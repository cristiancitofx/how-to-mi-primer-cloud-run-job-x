#!/usr/bin/env bash
# Nivel 4 (versión Linux/macOS de administrar.ps1): el ciclo de vida de un contenedor.
#
# Ejecutar (desde la raíz del repositorio):
#   bash solucion/nivel_04/administrar.sh

set -euo pipefail   # detiene el script si un comando termina con error

IMAGEN="hola-mundo:nivel4"
CONTENEDOR="hola-nivel4"
CARPETA="$(cd "$(dirname "$0")" && pwd)"

# Si quedó un contenedor de una ejecución anterior, se elimina para poder reutilizar el nombre
if [ -n "$(docker ps -aq --filter "name=^${CONTENEDOR}$")" ]; then docker rm -f "$CONTENEDOR" > /dev/null; fi

echo; echo "== 1. Construir la imagen $IMAGEN"
docker build -q -t "$IMAGEN" "$CARPETA"

echo; echo "== 2. Ejecutar un contenedor con nombre, sin --rm"
docker run --name "$CONTENEDOR" -e NOMBRE="Ana" "$IMAGEN"

echo; echo "== 3. El contenedor terminó, pero sigue existiendo (Exited)"
docker ps -a --filter "name=$CONTENEDOR"

echo; echo "== 4. Su salida se puede leer otra vez"
docker logs "$CONTENEDOR"

echo; echo "== 5. Eliminar el contenedor (la imagen se conserva)"
docker rm "$CONTENEDOR"

echo; echo "== 6. Imágenes del curso y espacio que ocupa Docker"
docker image ls hola-mundo
docker system df
