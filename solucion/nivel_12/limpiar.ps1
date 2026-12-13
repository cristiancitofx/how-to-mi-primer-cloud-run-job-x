# Nivel 12: borrar lo creado en Google Cloud durante el curso.
#   programación → jobs → secreto → cuentas de servicio → repositorio (con sus imágenes)
#   → imágenes locales
#
# Cada paso comprueba antes si el recurso existe: el script se puede ejecutar
# aunque no hayas hecho todos los niveles, y también más de una vez.
# Ejecutar (desde la raíz del repositorio):
#   powershell -ExecutionPolicy Bypass -File solucion/nivel_12/limpiar.ps1

. "$PSScriptRoot/../config.ps1"

$PROGRAMACION = "hola-mundo-cada-hora"
$JOBS         = @($JOB, "reintentos-job", "paralelo-job", "secreto-job")
$SECRETO      = "clave-api"
$CUENTAS      = @($CUENTA_JOB, "programador-curso@$PROYECTO.iam.gserviceaccount.com")

Write-Host "`n== Se borrará lo creado por el curso en el proyecto $PROYECTO ($REGION)"

Write-Host "`n== 1. La programación de Cloud Scheduler (nivel 11)"
if (Existe-Recurso { gcloud scheduler jobs describe $PROGRAMACION --location=$REGION }) {
    gcloud scheduler jobs delete $PROGRAMACION --location=$REGION
    Comprobar-Paso "gcloud scheduler jobs delete"
}

Write-Host "`n== 2. Los jobs de Cloud Run (niveles 7 a 10)"
foreach ($nombreJob in $JOBS) {
    if (Existe-Recurso { gcloud run jobs describe $nombreJob --region=$REGION }) {
        gcloud run jobs delete $nombreJob --region=$REGION
        Comprobar-Paso "gcloud run jobs delete $nombreJob"
    }
}

Write-Host "`n== 3. El secreto (nivel 10)"
if (Existe-Recurso { gcloud secrets describe $SECRETO }) {
    gcloud secrets delete $SECRETO
    Comprobar-Paso "gcloud secrets delete"
}

Write-Host "`n== 4. Las cuentas de servicio (niveles 5 y 11)"
foreach ($cuenta in $CUENTAS) {
    if (Existe-Recurso { gcloud iam service-accounts describe $cuenta }) {
        gcloud iam service-accounts delete $cuenta
        Comprobar-Paso "gcloud iam service-accounts delete $cuenta"
    }
}

Write-Host "`n== 5. El repositorio de Artifact Registry, con todas sus imágenes (nivel 6)"
if (Existe-Recurso { gcloud artifacts repositories describe $REPOSITORIO --location=$REGION }) {
    gcloud artifacts repositories delete $REPOSITORIO --location=$REGION
    Comprobar-Paso "gcloud artifacts repositories delete"
}

Write-Host "`n== 6. Las imágenes del curso en tu equipo"
$locales = docker image ls --format "{{.Repository}}:{{.Tag}}" |
    Where-Object { $_ -like "hola-mundo:*" -or $_ -like "$REGION-docker.pkg.dev/$PROYECTO/*" }
foreach ($imagen in $locales) { docker image rm $imagen | Out-Null; Write-Host "Borrada $imagen" }

Write-Host "`n== 7. Lo que queda: debería estar todo vacío"
gcloud run jobs list --region=$REGION
gcloud artifacts repositories list --location=$REGION

Write-Host "`nLas APIs activadas siguen activas, pero no cuestan nada si no se usan."
Write-Host "Para borrar el proyecto entero:  gcloud projects delete $PROYECTO"
