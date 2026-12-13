# Nivel 7: crear y ejecutar el Cloud Run Job.
#   crear el job → ejecutarlo → cambiar sus variables con un YAML → ejecutarlo
#   → una ejecución con otro valor → ver ejecuciones y logs
#
# Antes: el nivel 6 (la imagen hola-mundo:v1 en Artifact Registry).
# Ejecutar (desde la raíz del repositorio):
#   powershell -ExecutionPolicy Bypass -File solucion/nivel_07/crear_job.ps1

. "$PSScriptRoot/../config.ps1"

$IMAGEN = "$REGISTRO/hola-mundo:$VERSION"

Write-Host "`n== 1. Crear (o actualizar) el job $JOB"
gcloud run jobs deploy $JOB --image=$IMAGEN --region=$REGION `
    --service-account=$CUENTA_JOB --set-env-vars="NOMBRE=Cloud Run"
Comprobar-Paso "gcloud run jobs deploy"

Write-Host "`n== 2. Ejecutarlo y esperar a que termine"
gcloud run jobs execute $JOB --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"

Write-Host "`n== 3. Cambiar las variables del job con variables.yaml, y ejecutarlo"
gcloud run jobs update $JOB --region=$REGION --env-vars-file="$PSScriptRoot/variables.yaml"
Comprobar-Paso "gcloud run jobs update"
gcloud run jobs execute $JOB --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"

Write-Host "`n== 4. Una ejecución con otro valor, sin cambiar el job"
gcloud run jobs execute $JOB --region=$REGION --update-env-vars="NOMBRE=Ejecucion puntual" --wait
Comprobar-Paso "gcloud run jobs execute --update-env-vars"

Write-Host "`n== 5. Las ejecuciones del job"
gcloud run jobs executions list --job=$JOB --region=$REGION --limit=5
Comprobar-Paso "gcloud run jobs executions list"

Write-Host "`n== 6. Los logs (Cloud Logging tarda unos segundos en recibirlos)"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB AND textPayload:*" `
    --freshness=15m --limit=10 --format="value(timestamp,textPayload)"
Comprobar-Paso "gcloud logging read"
