#!/usr/bin/env bash
# Nivel 6 (versión Linux/macOS de subir_imagen.ps1): subir la imagen a Artifact Registry.
#   bash solucion/nivel_06/subir_imagen.sh

source "$(dirname "$0")/../config.sh"
CARPETA="$(cd "$(dirname "$0")" && pwd)"

IMAGEN="$REGISTRO/hola-mundo:$VERSION"

echo; echo "== 1. Repositorio $REPOSITORIO en Artifact Registry"
if ! existe_recurso gcloud artifacts repositories describe "$REPOSITORIO" --location="$REGION"; then
    gcloud artifacts repositories create "$REPOSITORIO" --repository-format=docker \
        --location="$REGION" --description="Imagenes del curso Cloud Run Job"
fi
gcloud artifacts repositories describe "$REPOSITORIO" --location="$REGION" --format="value(name)"

echo; echo "== 2. Docker usa las credenciales de gcloud para $REGION-docker.pkg.dev"
gcloud auth configure-docker "$REGION-docker.pkg.dev"

echo; echo "== 3. Construir la imagen para linux/amd64 (la arquitectura de Cloud Run)"
docker build --platform linux/amd64 -t "$IMAGEN" "$CARPETA"

echo; echo "== 4. Subir la imagen"
docker push "$IMAGEN"

echo; echo "== 5. Imágenes del repositorio"
gcloud artifacts docker images list "$REGISTRO/hola-mundo" --include-tags
