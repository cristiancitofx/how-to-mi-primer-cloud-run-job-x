# =============================================================================
# EJERCICIO – Nivel 11: ejecución programada con Cloud Scheduler
#
# Objetivo:  que el job del nivel 7 se ejecute solo, cada hora. Cloud Scheduler
#            llama a la API de Cloud Run con una cuenta de servicio propia, que
#            solo tiene permiso para ejecutar ese job.
# Enunciado: How-To-Cloud-Run-Job.md → Parte 5 → Nivel 11 → Ejercicio del nivel 11
#
# Antes: el nivel 7 (el job hola-mundo-job).
# Sustituye cada  throw "Completa el TODO [n]"  por lo que se pide y después:
#   Comprueba:  pytest tests/test_nivel_11.py -v
#   Ejecuta:    powershell -ExecutionPolicy Bypass -File ejercicios/nivel_11/programar.ps1
#   Compara:    solucion/nivel_11/programar.ps1
# =============================================================================

. "$PSScriptRoot/../config.ps1"

$PROGRAMACION       = "hola-mundo-cada-hora"
$CUENTA_PROGRAMADOR = "programador-curso@$PROYECTO.iam.gserviceaccount.com"
# La dirección de la API de Cloud Run que ejecuta el job (lo mismo que gcloud run jobs execute)
$URI_EJECUTAR = "https://$REGION-run.googleapis.com/apis/run.googleapis.com/v1/namespaces/$PROYECTO/jobs/${JOB}:run"

Write-Host "`n== 1. Activar la API de Cloud Scheduler"
# TODO [1] Activa la API cloudscheduler.googleapis.com (como en el nivel 5).
throw "Completa el TODO [1]"

Write-Host "`n== 2. Cuenta de servicio del programador (si no existe)"
# TODO [2] Crea la cuenta de servicio programador-curso si no existe (como job-curso en el nivel 5).
#   - ¿Existe?  Existe-Recurso { gcloud iam service-accounts describe $CUENTA_PROGRAMADOR }
#   - Crearla:  gcloud iam service-accounts create programador-curso --display-name="Programador del curso Cloud Run"
throw "Completa el TODO [2]"

Write-Host "`n== 3. Permiso para ejecutar el job $JOB (y solo ese job)"
# TODO [3] Da a $CUENTA_PROGRAMADOR el rol roles/run.invoker sobre el job $JOB.
#   Pista: gcloud run jobs add-iam-policy-binding $JOB --region=$REGION
#          --member="serviceAccount:<correo>" --role="<rol>"   (y su Comprobar-Paso)
throw "Completa el TODO [3]"

Write-Host "`n== 4. Programar el job: cada hora, en punto (hora de Chile)"
# TODO [4] Si la programación $PROGRAMACION no existe en $REGION, créala:
#   gcloud scheduler jobs create http $PROGRAMACION --location=$REGION
#     --schedule="0 * * * *" --time-zone="America/Santiago"
#     --uri=$URI_EJECUTAR --http-method=POST
#     --oauth-service-account-email=$CUENTA_PROGRAMADOR
#   Pista: ¿existe?  Existe-Recurso { gcloud scheduler jobs describe $PROGRAMACION --location=$REGION }
#          "0 * * * *" es un horario cron: minuto 0 de cada hora, todos los días.
throw "Completa el TODO [4]"

Write-Host "`n== 5. Forzar una ejecución ahora, sin esperar a la hora en punto"
$antes = Get-Date
# TODO [5] Ejecuta la programación ahora mismo.
#   Pista: gcloud scheduler jobs run <programación> --location=...   (y su Comprobar-Paso)
throw "Completa el TODO [5]"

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
