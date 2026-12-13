#!/usr/bin/env bash
# Nivel 12 (versión Linux/macOS de limpiar.ps1): borrar lo creado en Google Cloud.
#   bash solucion/nivel_12/limpiar.sh

source "$(dirname "$0")/../config.sh"

PROGRAMACION="hola-mundo-cada-hora"
JOBS=("$JOB" reintentos-job paralelo-job secreto-job)
SECRETO="clave-api"
CUENTAS=("$CUENTA_JOB" "programador-curso@$PROYECTO.iam.gserviceaccount.com")

echo; echo "== Se borrará lo creado por el curso en el proyecto $PROYECTO ($REGION)"

echo; echo "== 1. La programación de Cloud Scheduler (nivel 11)"
if existe_recurso gcloud scheduler jobs describe "$PROGRAMACION" --location="$REGION"; then
    gcloud scheduler jobs delete "$PROGRAMACION" --location="$REGION"
fi

echo; echo "== 2. Los jobs de Cloud Run (niveles 7 a 10)"
for job in "${JOBS[@]}"; do
    if existe_recurso gcloud run jobs describe "$job" --region="$REGION"; then
        gcloud run jobs delete "$job" --region="$REGION"
    fi
done

echo; echo "== 3. El secreto (nivel 10)"
if existe_recurso gcloud secrets describe "$SECRETO"; then
    gcloud secrets delete "$SECRETO"
fi

echo; echo "== 4. Las cuentas de servicio (niveles 5 y 11)"
for cuenta in "${CUENTAS[@]}"; do
    if existe_recurso gcloud iam service-accounts describe "$cuenta"; then
        gcloud iam service-accounts delete "$cuenta"
    fi
done

echo; echo "== 5. El repositorio de Artifact Registry, con todas sus imágenes (nivel 6)"
if existe_recurso gcloud artifacts repositories describe "$REPOSITORIO" --location="$REGION"; then
    gcloud artifacts repositories delete "$REPOSITORIO" --location="$REGION"
fi

echo; echo "== 6. Las imágenes del curso en tu equipo"
docker image ls --format "{{.Repository}}:{{.Tag}}" \
    | grep -E "^(hola-mundo:|$REGION-docker\.pkg\.dev/$PROYECTO/)" \
    | while read -r imagen; do docker image rm "$imagen" > /dev/null; echo "Borrada $imagen"; done || true

echo; echo "== 7. Lo que queda: debería estar todo vacío"
gcloud run jobs list --region="$REGION"
gcloud artifacts repositories list --location="$REGION"

echo; echo "Las APIs activadas siguen activas, pero no cuestan nada si no se usan."
echo "Para borrar el proyecto entero:  gcloud projects delete $PROYECTO"
