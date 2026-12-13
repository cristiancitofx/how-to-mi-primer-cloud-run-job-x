# Nivel 11: ejecución programada con Cloud Scheduler.
#   API → cuenta de servicio del programador → permiso para ejecutar el job
#   → programación cada hora → forzar una ejecución ahora
#
# Antes: el nivel 7 (el job hola-mundo-job).
# Ejecutar (desde la raíz del repositorio):
#   powershell -ExecutionPolicy Bypass -File solucion/nivel_11/programar.ps1

. "$PSScriptRoot/../config.ps1"

$PROGRAMACION       = "hola-mundo-cada-hora"
$CUENTA_PROGRAMADOR = "programador-curso@$PROYECTO.iam.gserviceaccount.com"
# La dirección de la API de Cloud Run que ejecuta el job (lo mismo que gcloud run jobs execute)
$URI_EJECUTAR = "https://$REGION-run.googleapis.com/apis/run.googleapis.com/v1/namespaces/$PROYECTO/jobs/${JOB}:run"

Write-Host "`n== 1. Activar la API de Cloud Scheduler"
gcloud services enable cloudscheduler.googleapis.com
Comprobar-Paso "gcloud services enable"

Write-Host "`n== 2. Cuenta de servicio del programador (si no existe)"
if (-not (Existe-Recurso { gcloud iam service-accounts describe $CUENTA_PROGRAMADOR })) {
    gcloud iam service-accounts create programador-curso --display-name="Programador del curso Cloud Run"
    Comprobar-Paso "gcloud iam service-accounts create"
}

Write-Host "`n== 3. Permiso para ejecutar el job $JOB (y solo ese job)"
gcloud run jobs add-iam-policy-binding $JOB --region=$REGION `
    --member="serviceAccount:$CUENTA_PROGRAMADOR" --role="roles/run.invoker"
Comprobar-Paso "gcloud run jobs add-iam-policy-binding"

Write-Host "`n== 4. Programar el job: cada hora, en punto (hora de Chile)"
if (-not (Existe-Recurso { gcloud scheduler jobs describe $PROGRAMACION --location=$REGION })) {
    gcloud scheduler jobs create http $PROGRAMACION --location=$REGION `
        --schedule="0 * * * *" --time-zone="America/Santiago" `
        --uri=$URI_EJECUTAR --http-method=POST `
        --oauth-service-account-email=$CUENTA_PROGRAMADOR
    Comprobar-Paso "gcloud scheduler jobs create http"
}

Write-Host "`n== 5. Forzar una ejecución ahora, sin esperar a la hora en punto"
gcloud scheduler jobs run $PROGRAMACION --location=$REGION
Comprobar-Paso "gcloud scheduler jobs run"

Write-Host "`n== 6. Las últimas ejecuciones del job (la nueva tarda unos segundos en aparecer)"
Start-Sleep -Seconds 30
gcloud run jobs executions list --job=$JOB --region=$REGION --limit=3
Comprobar-Paso "gcloud run jobs executions list"

Write-Host "`nPara pausar la programación:  gcloud scheduler jobs pause $PROGRAMACION --location=$REGION"
