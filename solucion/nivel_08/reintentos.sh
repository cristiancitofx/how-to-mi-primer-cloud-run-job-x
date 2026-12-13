#!/usr/bin/env bash
# Nivel 8 (versión Linux/macOS de reintentos.ps1): reintentos y códigos de salida.
#   bash solucion/nivel_08/reintentos.sh

source "$(dirname "$0")/../config.sh"
CARPETA="$(cd "$(dirname "$0")" && pwd)"

JOB_REINTENTOS="reintentos-job"

echo; echo "== 1. Construir y subir la imagen reintentos:$VERSION"
IMAGEN="$(publicar_imagen reintentos "$CARPETA")"

echo; echo "== 2. Crear el job: hasta 3 reintentos por tarea, 2 fallos simulados"
gcloud run jobs deploy "$JOB_REINTENTOS" --image="$IMAGEN" --region="$REGION" \
    --service-account="$CUENTA_JOB" --max-retries=3 --task-timeout=60s \
    --set-env-vars="FALLOS_SIMULADOS=2"

echo; echo "== 3. Ejecutarlo: los intentos 0 y 1 fallan, el 2 termina bien"
gcloud run jobs execute "$JOB_REINTENTOS" --region="$REGION" --wait

echo; echo "== 4. Una ejecución con 5 fallos: 1 intento + 3 reintentos no alcanzan"
if gcloud run jobs execute "$JOB_REINTENTOS" --region="$REGION" --update-env-vars="FALLOS_SIMULADOS=5" --wait; then
    echo "La ejecución debía fallar: revisa --max-retries y FALLOS_SIMULADOS" >&2
    exit 1
fi
echo "La ejecución falló, como se esperaba: la tarea agotó sus reintentos"

echo; echo "== 5. Las ejecuciones del job"
gcloud run jobs executions list --job="$JOB_REINTENTOS" --region="$REGION" --limit=2

echo; echo "== 6. Los logs de todos los intentos (del más nuevo al más antiguo)"
sleep 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_REINTENTOS AND textPayload:*" \
    --freshness=15m --limit=14 --format="value(timestamp,severity,textPayload)"
