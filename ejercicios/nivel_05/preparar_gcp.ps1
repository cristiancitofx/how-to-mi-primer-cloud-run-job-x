# =============================================================================
# EJERCICIO – Nivel 5: preparar Google Cloud
#
# Objetivo:  dejar el proyecto listo para el curso: comprobar la facturación,
#            fijar la región de Cloud Run, activar las APIs y crear la cuenta
#            de servicio con la que se ejecutarán los jobs.
#            Las variables ($PROYECTO, $REGION, $CUENTA_JOB...) y las funciones
#            Comprobar-Paso y Existe-Recurso vienen de ../config.ps1.
# Enunciado: How-To-Cloud-Run-Job.md → Parte 4 → Nivel 5 → Ejercicio del nivel 5
#
# Antes: gcloud init (sesión y proyecto) y la facturación activa (Pasos 6 y 7).
# Sustituye cada  throw "Completa el TODO [n]"  por lo que se pide y después:
#   Comprueba:  pytest tests/test_nivel_05.py -v
#   Ejecuta:    powershell -ExecutionPolicy Bypass -File ejercicios/nivel_05/preparar_gcp.ps1
#   Compara:    solucion/nivel_05/preparar_gcp.ps1
# =============================================================================

. "$PSScriptRoot/../config.ps1"

Write-Host "`n== Proyecto: $PROYECTO   Región: $REGION"

Write-Host "`n== 1. ¿Tiene el proyecto la facturación activa?"
# TODO [1] Guarda en $facturacion si el proyecto tiene la facturación activa,
#   y detén el script con un mensaje si no es así.
#   - El comando:  gcloud billing projects describe $PROYECTO --format="value(billingEnabled)"
#     escribe True o False. Guarda su salida:  $facturacion = gcloud ...
#   - Después:  Comprobar-Paso "gcloud billing projects describe"
#   - Si $facturacion no es "True":  throw "El proyecto $PROYECTO no tiene facturación activa ..."
#   Pista: en PowerShell, "distinto de" se escribe  -ne
throw "Completa el TODO [1]"
Write-Host "Facturación activa"

Write-Host "`n== 2. Región por defecto de Cloud Run"
# TODO [2] Fija $REGION como región por defecto de Cloud Run en la configuración de gcloud.
#   Pista: gcloud config set run/region <región>   (y después su Comprobar-Paso)
throw "Completa el TODO [2]"

Write-Host "`n== 3. Activar las APIs del curso (la primera vez tarda hasta un minuto)"
# TODO [3] Activa, en un solo comando, las tres APIs que usa la Parte 4:
#   run.googleapis.com  artifactregistry.googleapis.com  iam.googleapis.com
#   Pista: gcloud services enable <api> <api> ...   (y después su Comprobar-Paso)
throw "Completa el TODO [3]"

Write-Host "`n== 4. Cuenta de servicio con la que se ejecutarán los jobs"
# TODO [4] Crea la cuenta de servicio job-curso, solo si todavía no existe.
#   - ¿Existe?  Existe-Recurso { gcloud iam service-accounts describe $CUENTA_JOB }
#   - Crearla:  gcloud iam service-accounts create job-curso --display-name="Jobs del curso Cloud Run"
#   Pista: if (-not (Existe-Recurso { ... })) { ...crear...; Comprobar-Paso "..." }
throw "Completa el TODO [4]"
gcloud iam service-accounts describe $CUENTA_JOB --format="value(email)"
Comprobar-Paso "gcloud iam service-accounts describe"

Write-Host "`n== 5. APIs activas"
gcloud services list --enabled --format="value(config.name)" `
    --filter="config.name=(run.googleapis.com artifactregistry.googleapis.com iam.googleapis.com)"
Comprobar-Paso "gcloud services list"
