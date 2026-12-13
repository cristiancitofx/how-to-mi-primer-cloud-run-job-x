#!/usr/bin/env bash
# Nivel 7 (versión Linux/macOS de crear_job.ps1): crear y ejecutar el Cloud Run Job.
#   bash solucion/nivel_07/crear_job.sh

source "$(dirname "$0")/../config.sh"
CARPETA="$(cd "$(dirname "$0")" && pwd)"

IMAGEN="$REGISTRO/hola-mundo:$VERSION"

echo; echo "== 1. Crear (o actualizar) el job $JOB"
gcloud run jobs deploy "$JOB" --image="$IMAGEN" --region="$REGION" \
    --service-account="$CUENTA_JOB" --set-env-vars="NOMBRE=Cloud Run"

echo; echo "== 2. Ejecutarlo y esperar a que termine"
gcloud run jobs execute "$JOB" --region="$REGION" --wait

echo; echo "== 3. Cambiar las variables del job con variables.yaml, y ejecutarlo"
gcloud run jobs update "$JOB" --region="$REGION" --env-vars-file="$CARPETA/variables.yaml"
gcloud run jobs execute "$JOB" --region="$REGION" --wait

echo; echo "== 4. Una ejecución con otro valor, sin cambiar el job"
gcloud run jobs execute "$JOB" --region="$REGION" --update-env-vars="NOMBRE=Ejecucion puntual" --wait

echo; echo "== 5. Las ejecuciones del job"
gcloud run jobs executions list --job="$JOB" --region="$REGION" --limit=5

echo; echo "== 6. Los logs (Cloud Logging tarda unos segundos en recibirlos)"
sleep 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB AND textPayload:*" \
    --freshness=15m --limit=10 --format="value(timestamp,textPayload)"
