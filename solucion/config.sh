#!/usr/bin/env bash
# Configuración común de los niveles 5 a 12 (versión bash de config.ps1).
# Cada script la carga al empezar con:   source "$(dirname "$0")/../config.sh"

set -euo pipefail   # detiene el script si un comando termina con error

# gcloud no hace preguntas (y/N): equivale a añadir --quiet a cada comando
export CLOUDSDK_CORE_DISABLE_PROMPTS=1

PROYECTO="$(gcloud config get-value project 2>/dev/null)"
REGION="us-central1"                    # o southamerica-west1 (Santiago)
REPOSITORIO="curso-cloud-run"           # repositorio de Artifact Registry
REGISTRO="$REGION-docker.pkg.dev/$PROYECTO/$REPOSITORIO"
VERSION="v1"                            # etiqueta de las imágenes

JOB="hola-mundo-job"
CUENTA_JOB="job-curso@$PROYECTO.iam.gserviceaccount.com"

# True (código 0) si el comando termina bien: sirve para preguntar si un recurso ya existe
existe_recurso() { "$@" > /dev/null 2>&1; }

# Construye la imagen de una carpeta para linux/amd64 y la sube (lo que hace el nivel 6).
# Escribe el nombre completo de la imagen:   IMAGEN="$(publicar_imagen reintentos "$CARPETA")"
publicar_imagen() {
    local imagen="$REGISTRO/$1:$VERSION"
    docker build -q --platform linux/amd64 -t "$imagen" "$2" >&2
    docker push -q "$imagen" >&2
    echo "$imagen"
}

if [ -z "$PROYECTO" ]; then
    echo "gcloud no tiene proyecto: ejecuta  gcloud config set project <ID_DEL_PROYECTO>" >&2
    exit 1
fi
