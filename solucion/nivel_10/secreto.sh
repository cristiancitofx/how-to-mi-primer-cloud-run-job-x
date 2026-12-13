#!/usr/bin/env bash
# Nivel 10 (versión Linux/macOS de secreto.ps1): secretos con Secret Manager.
#   bash solucion/nivel_10/secreto.sh
#
# El valor del secreto se toma de la variable CLAVE_API_CURSO. Si no existe,
# se genera uno al azar (es un curso: no uses una clave real).

source "$(dirname "$0")/../config.sh"
CARPETA="$(cd "$(dirname "$0")" && pwd)"

JOB_SECRETO="secreto-job"
SECRETO="clave-api"

echo; echo "== 1. Construir y subir la imagen secreto:$VERSION"
IMAGEN="$(publicar_imagen secreto "$CARPETA")"

echo; echo "== 2. Activar la API de Secret Manager"
gcloud services enable secretmanager.googleapis.com

echo; echo "== 3. Crear el secreto $SECRETO con su primer valor (si no existe)"
if ! existe_recurso gcloud secrets describe "$SECRETO"; then
    gcloud secrets create "$SECRETO" --replication-policy=automatic
    valor="${CLAVE_API_CURSO:-curso-$(head -c 8 /dev/urandom | od -An -tx1 | tr -d ' \n')}"
    # El valor entra por la entrada estándar (--data-file=-), sin salto de línea al final
    printf '%s' "$valor" | gcloud secrets versions add "$SECRETO" --data-file=-
fi

echo; echo "== 4. Permiso para que la cuenta del job lea el secreto (y nada más)"
gcloud secrets add-iam-policy-binding "$SECRETO" \
    --member="serviceAccount:$CUENTA_JOB" --role="roles/secretmanager.secretAccessor"

echo; echo "== 5. Crear el job: el secreto llega como la variable CLAVE_API"
gcloud run jobs deploy "$JOB_SECRETO" --image="$IMAGEN" --region="$REGION" \
    --service-account="$CUENTA_JOB" --set-secrets="CLAVE_API=$SECRETO:latest"

echo; echo "== 6. Ejecutarlo y ver sus logs (la clave aparece enmascarada)"
gcloud run jobs execute "$JOB_SECRETO" --region="$REGION" --wait
sleep 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_SECRETO AND textPayload:*" \
    --freshness=15m --limit=5 --format="value(timestamp,textPayload)"
