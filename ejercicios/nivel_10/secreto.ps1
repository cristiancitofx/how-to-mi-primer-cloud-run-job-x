# =============================================================================
# EJERCICIO – Nivel 10: secretos con Secret Manager (script)
#
# Objetivo:  guardar una clave en Secret Manager, dar permiso de lectura solo
#            a la cuenta del job, y entregársela al job como variable de entorno.
# Enunciado: How-To-Cloud-Run-Job.md → Parte 5 → Nivel 10 → Ejercicio del nivel 10
#
# Antes: los TODO [1] y [2] de app.py, y los niveles 5 y 6.
# Completa los TODO [3] a [6] y después:
#   Comprueba:  pytest tests/test_nivel_10.py -v
#   Ejecuta:    powershell -ExecutionPolicy Bypass -File ejercicios/nivel_10/secreto.ps1
#   Compara:    solucion/nivel_10/secreto.ps1
#
# El valor del secreto se toma de la variable $env:CLAVE_API_CURSO. Si no existe,
# se genera uno al azar (es un curso: no uses una clave real).
# =============================================================================

. "$PSScriptRoot/../config.ps1"

$JOB_SECRETO = "secreto-job"
$SECRETO     = "clave-api"

Write-Host "`n== 1. Construir y subir la imagen secreto:$VERSION"
$IMAGEN = Publicar-Imagen "secreto" $PSScriptRoot

Write-Host "`n== 2. Activar la API de Secret Manager"
# TODO [3] Activa la API secretmanager.googleapis.com (como en el nivel 5).
throw "Completa el TODO [3]"

Write-Host "`n== 3. Crear el secreto $SECRETO con su primer valor (si no existe)"
# TODO [4] Si el secreto $SECRETO no existe:
#   - créalo:  gcloud secrets create $SECRETO --replication-policy=automatic   (y su Comprobar-Paso)
#   - y añádele su primer valor (una "versión"). El bloque ya está escrito: quítale
#     los # del principio y ponlo dentro del if, después de crear el secreto.
#   Pista: ¿existe?  Existe-Recurso { gcloud secrets describe $SECRETO }
#
#    $valor = $env:CLAVE_API_CURSO
#    if (-not $valor) { $valor = "curso-" + [guid]::NewGuid().ToString("N").Substring(0, 16) }
#    # El valor va en un archivo temporal, sin salto de línea al final, que se borra enseguida
#    $archivo = New-TemporaryFile
#    [IO.File]::WriteAllText($archivo.FullName, $valor)
#    gcloud secrets versions add $SECRETO --data-file=$($archivo.FullName)
#    $codigo = $LASTEXITCODE
#    Remove-Item $archivo.FullName
#    if ($codigo -ne 0) { throw "Falló: gcloud secrets versions add" }
throw "Completa el TODO [4]"

Write-Host "`n== 4. Permiso para que la cuenta del job lea el secreto (y nada más)"
# TODO [5] Da a la cuenta del job ($CUENTA_JOB) el rol roles/secretmanager.secretAccessor,
#   solo sobre este secreto (no sobre todo el proyecto).
#   Pista: gcloud secrets add-iam-policy-binding $SECRETO --member="serviceAccount:$CUENTA_JOB" --role="..."
throw "Completa el TODO [5]"

Write-Host "`n== 5. Crear el job: el secreto llega como la variable CLAVE_API"
# TODO [6] Crea (o actualiza) el job $JOB_SECRETO como en el nivel 7 (imagen $IMAGEN,
#   región $REGION, cuenta $CUENTA_JOB), con el secreto como variable de entorno:
#     --set-secrets="CLAVE_API=${SECRETO}:latest"
#   (CLAVE_API es el nombre de la variable; latest, la última versión del secreto)
throw "Completa el TODO [6]"

Write-Host "`n== 6. Ejecutarlo y ver sus logs (la clave aparece enmascarada)"
gcloud run jobs execute $JOB_SECRETO --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_SECRETO AND textPayload:*" `
    --freshness=15m --limit=5 --format="value(timestamp,textPayload)"
Comprobar-Paso "gcloud logging read"
