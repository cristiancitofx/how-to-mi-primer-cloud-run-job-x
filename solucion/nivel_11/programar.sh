#!/usr/bin/env bash
# Nivel 11 (versión Linux/macOS de programar.ps1): ejecución programada con Cloud Scheduler.
#   bash solucion/nivel_11/programar.sh

source "$(dirname "$0")/../config.sh"

PROGRAMACION="hola-mundo-cada-hora"
CUENTA_PROGRAMADOR="programador-curso@$PROYECTO.iam.gserviceaccount.com"
URI_EJECUTAR="https://$REGION-run.googleapis.com/apis/run.googleapis.com/v1/namespaces/$PROYECTO/jobs/$JOB:run"

echo; echo "== 1. Activar la API de Cloud Scheduler"
gcloud services enable cloudscheduler.googleapis.com

echo; echo "== 2. Cuenta de servicio del programador (si no existe)"
if ! existe_recurso gcloud iam service-accounts describe "$CUENTA_PROGRAMADOR"; then
    gcloud iam service-accounts create programador-curso --display-name="Programador del curso Cloud Run"
fi

echo; echo "== 3. Permiso para ejecutar el job $JOB (y solo ese job)"
gcloud run jobs add-iam-policy-binding "$JOB" --region="$REGION" \
    --member="serviceAccount:$CUENTA_PROGRAMADOR" --role="roles/run.invoker"

echo; echo "== 4. Programar el job: cada hora, en punto (hora de Chile)"
if ! existe_recurso gcloud scheduler jobs describe "$PROGRAMACION" --location="$REGION"; then
    gcloud scheduler jobs create http "$PROGRAMACION" --location="$REGION" \
        --schedule="0 * * * *" --time-zone="America/Santiago" \
        --uri="$URI_EJECUTAR" --http-method=POST \
        --oauth-service-account-email="$CUENTA_PROGRAMADOR"
fi

echo; echo "== 5. Forzar una ejecución ahora, sin esperar a la hora en punto"
antes="$(date -u +%Y-%m-%dT%H:%M:%S)"
gcloud scheduler jobs run "$PROGRAMACION" --location="$REGION"

echo; echo "== 6. Esperar a que el programador lance el job (puede tardar unos minutos)"
# Cada 15 segundos, hasta 5 minutos: ¿hizo el programador un intento después del run?
# (las fechas ISO en UTC se pueden comparar como texto)
lanzado=""
for espera in $(seq 15 15 300); do
    sleep 15
    intento="$(gcloud scheduler jobs describe "$PROGRAMACION" --location="$REGION" --format="value(lastAttemptTime)")"
    if [[ -n "$intento" && "$intento" > "$antes" ]]; then lanzado="$espera"; break; fi
done
if [ -n "$lanzado" ]; then
    echo "El programador lanzó el job (a los $lanzado segundos)"
else
    echo "Todavía no lo lanza: revisa en unos minutos con  gcloud run jobs executions list --job=$JOB"
fi

echo; echo "== 7. Las últimas ejecuciones del job"
gcloud run jobs executions list --job="$JOB" --region="$REGION" --limit=3

echo; echo "Para pausar la programación:  gcloud scheduler jobs pause $PROGRAMACION --location=$REGION"
