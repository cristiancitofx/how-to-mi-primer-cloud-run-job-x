# Nivel 9: tareas en paralelo.
#   un job con 3 tareas que se ejecutan a la vez; cada una procesa su parte
#
# Antes: los niveles 5 y 6 (APIs, cuenta de servicio y repositorio).
# Ejecutar (desde la raíz del repositorio):
#   powershell -ExecutionPolicy Bypass -File solucion/nivel_09/paralelo.ps1

. "$PSScriptRoot/../config.ps1"

$JOB_PARALELO = "paralelo-job"

Write-Host "`n== 1. Construir y subir la imagen paralelo:$VERSION"
$IMAGEN = Publicar-Imagen "paralelo" $PSScriptRoot

Write-Host "`n== 2. Crear el job: 3 tareas por ejecución, las 3 a la vez"
gcloud run jobs deploy $JOB_PARALELO --image=$IMAGEN --region=$REGION `
    --service-account=$CUENTA_JOB --tasks=3 --parallelism=3
Comprobar-Paso "gcloud run jobs deploy"

Write-Host "`n== 3. Ejecutarlo y esperar a que terminen las 3 tareas"
gcloud run jobs execute $JOB_PARALELO --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"

Write-Host "`n== 4. Los logs de las tres tareas, en orden"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_PARALELO AND textPayload:*" `
    --freshness=15m --limit=20 --order=asc --format="value(textPayload)"
Comprobar-Paso "gcloud logging read"
