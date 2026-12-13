# =============================================================================
# EJERCICIO – Nivel 12: limpieza
#
# Objetivo:  borrar todo lo que el curso creó en Google Cloud, para no pagar
#            por lo que no se usa. Cada paso comprueba antes si el recurso
#            existe: así el script sirve aunque no hayas hecho todos los
#            niveles, y se puede ejecutar más de una vez.
# Enunciado: How-To-Cloud-Run-Job.md → Parte 6 → Nivel 12 → Ejercicio del nivel 12
#
# Recuerda: config.ps1 desactiva las preguntas de gcloud, así que lo que se
# borra, se borra SIN pedir confirmación.
# Sustituye cada  throw "Completa el TODO [n]"  por lo que se pide y después:
#   Comprueba:  pytest tests/test_nivel_12.py -v
#   Ejecuta:    powershell -ExecutionPolicy Bypass -File ejercicios/nivel_12/limpiar.ps1
#   Compara:    solucion/nivel_12/limpiar.ps1
# =============================================================================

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
# TODO [1] Recorre la lista $JOBS y borra cada job que exista en $REGION.
#   (el nombre $nombreJob evita pisar $JOB: en PowerShell $job y $JOB son la misma variable)
#   Pista: foreach ($nombreJob in $JOBS) { if (Existe-Recurso { gcloud run jobs describe $nombreJob --region=$REGION }) { ... } }
#          Borrar:  gcloud run jobs delete $nombreJob --region=$REGION   (y su Comprobar-Paso)
throw "Completa el TODO [1]"

Write-Host "`n== 3. El secreto (nivel 10)"
# TODO [2] Si el secreto $SECRETO existe, bórralo.
#   Pista: ¿existe? gcloud secrets describe ...   Borrar: gcloud secrets delete $SECRETO
throw "Completa el TODO [2]"

Write-Host "`n== 4. Las cuentas de servicio (niveles 5 y 11)"
# TODO [3] Recorre la lista $CUENTAS y borra cada cuenta de servicio que exista.
#   Pista: ¿existe? gcloud iam service-accounts describe $cuenta
#          Borrar:  gcloud iam service-accounts delete $cuenta
throw "Completa el TODO [3]"

Write-Host "`n== 5. El repositorio de Artifact Registry, con todas sus imágenes (nivel 6)"
# TODO [4] Si el repositorio $REPOSITORIO existe en $REGION, bórralo (se borran sus imágenes).
#   Pista: gcloud artifacts repositories delete $REPOSITORIO --location=$REGION
throw "Completa el TODO [4]"

Write-Host "`n== 6. Las imágenes del curso en tu equipo"
$locales = docker image ls --format "{{.Repository}}:{{.Tag}}" |
    Where-Object { $_ -like "hola-mundo:*" -or $_ -like "$REGION-docker.pkg.dev/$PROYECTO/*" }
foreach ($imagen in $locales) { docker image rm $imagen | Out-Null; Write-Host "Borrada $imagen" }

Write-Host "`n== 7. Lo que queda: debería estar todo vacío"
gcloud run jobs list --region=$REGION
gcloud artifacts repositories list --location=$REGION

Write-Host "`nLas APIs activadas siguen activas, pero no cuestan nada si no se usan."
Write-Host "Para borrar el proyecto entero:  gcloud projects delete $PROYECTO"
