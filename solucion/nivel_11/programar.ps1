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
$antes = Get-Date
gcloud scheduler jobs run $PROGRAMACION --location=$REGION
Comprobar-Paso "gcloud scheduler jobs run"

Write-Host "`n== 6. Esperar a que el programador lance el job (puede tardar unos minutos)"
# Cada 15 segundos, hasta 5 minutos: ¿hizo el programador un intento después del run?
$lanzado = $false
for ($espera = 0; $espera -lt 300; $espera += 15) {
    Start-Sleep -Seconds 15
    $intento = gcloud scheduler jobs describe $PROGRAMACION --location=$REGION --format="value(lastAttemptTime)"
    if ($intento -and ([datetime]$intento -gt $antes)) { $lanzado = $true; break }
}
if ($lanzado) {
    Write-Host "El programador lanzó el job (a los $($espera + 15) segundos)"
} else {
    Write-Host "Todavía no lo lanza: revisa en unos minutos con  gcloud run jobs executions list --job=$JOB"
}

Write-Host "`n== 7. Las últimas ejecuciones del job"
gcloud run jobs executions list --job=$JOB --region=$REGION --limit=3
Comprobar-Paso "gcloud run jobs executions list"

Write-Host "`nPara pausar la programación:  gcloud scheduler jobs pause $PROGRAMACION --location=$REGION"
