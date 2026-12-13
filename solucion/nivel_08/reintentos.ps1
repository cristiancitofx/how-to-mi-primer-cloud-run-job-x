# Nivel 8: reintentos y códigos de salida.
#   un job que falla 2 veces y acierta al tercer intento (--max-retries=3)
#   → otra ejecución que falla más veces de las que se reintenta
#
# Antes: los niveles 5 y 6 (APIs, cuenta de servicio y repositorio).
# Ejecutar (desde la raíz del repositorio):
#   powershell -ExecutionPolicy Bypass -File solucion/nivel_08/reintentos.ps1

. "$PSScriptRoot/../config.ps1"

$JOB_REINTENTOS = "reintentos-job"

Write-Host "`n== 1. Construir y subir la imagen reintentos:$VERSION"
$IMAGEN = Publicar-Imagen "reintentos" $PSScriptRoot

Write-Host "`n== 2. Crear el job: hasta 3 reintentos por tarea, 2 fallos simulados"
gcloud run jobs deploy $JOB_REINTENTOS --image=$IMAGEN --region=$REGION `
    --service-account=$CUENTA_JOB --max-retries=3 --task-timeout=60s `
    --set-env-vars="FALLOS_SIMULADOS=2"
Comprobar-Paso "gcloud run jobs deploy"

Write-Host "`n== 3. Ejecutarlo: los intentos 0 y 1 fallan, el 2 termina bien"
gcloud run jobs execute $JOB_REINTENTOS --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"

Write-Host "`n== 4. Una ejecución con 5 fallos: 1 intento + 3 reintentos no alcanzan"
gcloud run jobs execute $JOB_REINTENTOS --region=$REGION --update-env-vars="FALLOS_SIMULADOS=5" --wait
if ($LASTEXITCODE -ne 0) {
    Write-Host "La ejecución falló, como se esperaba: la tarea agotó sus reintentos (código $LASTEXITCODE)"
} else {
    throw "La ejecución debía fallar: revisa --max-retries y FALLOS_SIMULADOS"
}

Write-Host "`n== 5. Las ejecuciones del job"
gcloud run jobs executions list --job=$JOB_REINTENTOS --region=$REGION --limit=2
Comprobar-Paso "gcloud run jobs executions list"

Write-Host "`n== 6. Los logs de todos los intentos (del más nuevo al más antiguo)"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_REINTENTOS AND textPayload:*" `
    --freshness=15m --limit=14 --format="value(timestamp,severity,textPayload)"
Comprobar-Paso "gcloud logging read"
