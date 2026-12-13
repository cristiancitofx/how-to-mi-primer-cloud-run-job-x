#!/usr/bin/env bash
# Nivel 9 (versión Linux/macOS de paralelo.ps1): tareas en paralelo.
#   bash solucion/nivel_09/paralelo.sh

source "$(dirname "$0")/../config.sh"
CARPETA="$(cd "$(dirname "$0")" && pwd)"

JOB_PARALELO="paralelo-job"

echo; echo "== 1. Construir y subir la imagen paralelo:$VERSION"
IMAGEN="$(publicar_imagen paralelo "$CARPETA")"

echo; echo "== 2. Crear el job: 3 tareas por ejecución, las 3 a la vez"
gcloud run jobs deploy "$JOB_PARALELO" --image="$IMAGEN" --region="$REGION" \
    --service-account="$CUENTA_JOB" --tasks=3 --parallelism=3

echo; echo "== 3. Ejecutarlo y esperar a que terminen las 3 tareas"
gcloud run jobs execute "$JOB_PARALELO" --region="$REGION" --wait

echo; echo "== 4. Los logs de las tres tareas, en orden"
sleep 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_PARALELO AND textPayload:*" \
    --freshness=15m --limit=20 --order=asc --format="value(textPayload)"
