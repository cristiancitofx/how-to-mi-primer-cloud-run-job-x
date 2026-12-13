# Nivel 5: preparar el proyecto de Google Cloud para el curso.
#   facturación activa → región por defecto → APIs → cuenta de servicio de los jobs
#
# Antes: gcloud init (sesión y proyecto). Ver Paso 6 de la guía.
# Ejecutar (desde la raíz del repositorio):
#   powershell -ExecutionPolicy Bypass -File solucion/nivel_05/preparar_gcp.ps1

. "$PSScriptRoot/../config.ps1"

Write-Host "`n== Proyecto: $PROYECTO   Región: $REGION"

Write-Host "`n== 1. ¿Tiene el proyecto la facturación activa?"
$facturacion = gcloud billing projects describe $PROYECTO --format="value(billingEnabled)"
Comprobar-Paso "gcloud billing projects describe"
if ($facturacion -ne "True") {
    throw "El proyecto $PROYECTO no tiene facturación activa: vincúlalo a una cuenta de facturación (Paso 7 de la guía)"
}
Write-Host "Facturación activa"

Write-Host "`n== 2. Región por defecto de Cloud Run"
gcloud config set run/region $REGION
Comprobar-Paso "gcloud config set run/region"

Write-Host "`n== 3. Activar las APIs del curso (la primera vez tarda hasta un minuto)"
gcloud services enable run.googleapis.com artifactregistry.googleapis.com iam.googleapis.com
Comprobar-Paso "gcloud services enable"

Write-Host "`n== 4. Cuenta de servicio con la que se ejecutarán los jobs"
if (-not (Existe-Recurso { gcloud iam service-accounts describe $CUENTA_JOB })) {
    gcloud iam service-accounts create job-curso --display-name="Jobs del curso Cloud Run"
    Comprobar-Paso "gcloud iam service-accounts create"
}
gcloud iam service-accounts describe $CUENTA_JOB --format="value(email)"
Comprobar-Paso "gcloud iam service-accounts describe"

Write-Host "`n== 5. APIs activas"
gcloud services list --enabled --format="value(config.name)" `
    --filter="config.name=(run.googleapis.com artifactregistry.googleapis.com iam.googleapis.com)"
Comprobar-Paso "gcloud services list"
