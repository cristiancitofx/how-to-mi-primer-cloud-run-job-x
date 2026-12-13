# Nivel 10: secretos con Secret Manager.
#   API → secreto con su valor → permiso de lectura para la cuenta del job
#   → job que recibe el secreto como variable de entorno
#
# Antes: los niveles 5 y 6 (APIs, cuenta de servicio y repositorio).
# Ejecutar (desde la raíz del repositorio):
#   powershell -ExecutionPolicy Bypass -File solucion/nivel_10/secreto.ps1
#
# El valor del secreto se toma de la variable $env:CLAVE_API_CURSO. Si no existe,
# se genera uno al azar (es un curso: no uses una clave real).

. "$PSScriptRoot/../config.ps1"

$JOB_SECRETO = "secreto-job"
$SECRETO     = "clave-api"

Write-Host "`n== 1. Construir y subir la imagen secreto:$VERSION"
$IMAGEN = Publicar-Imagen "secreto" $PSScriptRoot

Write-Host "`n== 2. Activar la API de Secret Manager"
gcloud services enable secretmanager.googleapis.com
Comprobar-Paso "gcloud services enable"

Write-Host "`n== 3. Crear el secreto $SECRETO con su primer valor (si no existe)"
if (-not (Existe-Recurso { gcloud secrets describe $SECRETO })) {
    gcloud secrets create $SECRETO --replication-policy=automatic
    Comprobar-Paso "gcloud secrets create"

    $valor = $env:CLAVE_API_CURSO
    if (-not $valor) { $valor = "curso-" + [guid]::NewGuid().ToString("N").Substring(0, 16) }
    # El valor va en un archivo temporal, sin salto de línea al final, que se borra enseguida
    $archivo = New-TemporaryFile
    [IO.File]::WriteAllText($archivo.FullName, $valor)
    gcloud secrets versions add $SECRETO --data-file=$($archivo.FullName)
    $codigo = $LASTEXITCODE
    Remove-Item $archivo.FullName
    if ($codigo -ne 0) { throw "Falló: gcloud secrets versions add" }
}

Write-Host "`n== 4. Permiso para que la cuenta del job lea el secreto (y nada más)"
gcloud secrets add-iam-policy-binding $SECRETO `
    --member="serviceAccount:$CUENTA_JOB" --role="roles/secretmanager.secretAccessor"
Comprobar-Paso "gcloud secrets add-iam-policy-binding"

Write-Host "`n== 5. Crear el job: el secreto llega como la variable CLAVE_API"
gcloud run jobs deploy $JOB_SECRETO --image=$IMAGEN --region=$REGION `
    --service-account=$CUENTA_JOB --set-secrets="CLAVE_API=${SECRETO}:latest"
Comprobar-Paso "gcloud run jobs deploy"

Write-Host "`n== 6. Ejecutarlo y ver sus logs (la clave aparece enmascarada)"
gcloud run jobs execute $JOB_SECRETO --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_SECRETO AND textPayload:*" `
    --freshness=15m --limit=5 --format="value(timestamp,textPayload)"
Comprobar-Paso "gcloud logging read"
