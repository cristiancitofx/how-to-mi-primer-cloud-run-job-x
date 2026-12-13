#!/usr/bin/env bash
# Nivel 5 (versión Linux/macOS de preparar_gcp.ps1): preparar el proyecto de Google Cloud.
#   bash solucion/nivel_05/preparar_gcp.sh

source "$(dirname "$0")/../config.sh"

echo; echo "== Proyecto: $PROYECTO   Región: $REGION"

echo; echo "== 1. ¿Tiene el proyecto la facturación activa?"
facturacion="$(gcloud billing projects describe "$PROYECTO" --format="value(billingEnabled)")"
if [ "$facturacion" != "True" ]; then
    echo "El proyecto $PROYECTO no tiene facturación activa (Paso 7 de la guía)" >&2
    exit 1
fi
echo "Facturación activa"

echo; echo "== 2. Región por defecto de Cloud Run"
gcloud config set run/region "$REGION"

echo; echo "== 3. Activar las APIs del curso (la primera vez tarda hasta un minuto)"
gcloud services enable run.googleapis.com artifactregistry.googleapis.com iam.googleapis.com

echo; echo "== 4. Cuenta de servicio con la que se ejecutarán los jobs"
if ! existe_recurso gcloud iam service-accounts describe "$CUENTA_JOB"; then
    gcloud iam service-accounts create job-curso --display-name="Jobs del curso Cloud Run"
fi
gcloud iam service-accounts describe "$CUENTA_JOB" --format="value(email)"

echo; echo "== 5. APIs activas"
gcloud services list --enabled --format="value(config.name)" \
    --filter="config.name=(run.googleapis.com artifactregistry.googleapis.com iam.googleapis.com)"
