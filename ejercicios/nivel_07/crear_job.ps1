# =============================================================================
# EJERCICIO – Nivel 7: crear y ejecutar el Cloud Run Job
#
# Objetivo:  crear el job con la imagen del nivel 6, ejecutarlo, cambiar sus
#            variables de entorno y leer sus logs.
# Enunciado: How-To-Cloud-Run-Job.md → Parte 4 → Nivel 7 → Ejercicio del nivel 7
#
# Antes: el nivel 6 (la imagen hola-mundo:v1 en Artifact Registry).
# Completa los TODO [1], [2], [4] y [5] aquí, el TODO [3] en variables.yaml, y después:
#   Comprueba:  pytest tests/test_nivel_07.py -v
#   Ejecuta:    powershell -ExecutionPolicy Bypass -File ejercicios/nivel_07/crear_job.ps1
#   Compara:    solucion/nivel_07/crear_job.ps1
# =============================================================================

. "$PSScriptRoot/../config.ps1"

$IMAGEN = "$REGISTRO/hola-mundo:$VERSION"

Write-Host "`n== 1. Crear (o actualizar) el job $JOB"
# TODO [1] Crea el job $JOB (o actualízalo, si ya existe) con:
#   - la imagen $IMAGEN y la región $REGION
#   - la cuenta de servicio $CUENTA_JOB (creada en el nivel 5)
#   - la variable de entorno NOMBRE con el valor "Cloud Run"
#   Pista: gcloud run jobs deploy <job> --image=... --region=... --service-account=... --set-env-vars="NOMBRE=..."
#          (deploy crea el job o lo actualiza: el script se puede ejecutar varias veces)
throw "Completa el TODO [1]"

Write-Host "`n== 2. Ejecutarlo y esperar a que termine"
# TODO [2] Ejecuta el job $JOB en $REGION y espera a que termine la ejecución.
#   Pista: gcloud run jobs execute <job> --region=... --wait   (y su Comprobar-Paso)
#          Sin --wait, gcloud vuelve en cuanto la ejecución empieza.
throw "Completa el TODO [2]"

Write-Host "`n== 3. Cambiar las variables del job con variables.yaml, y ejecutarlo"
# TODO [4] Actualiza el job con las variables del archivo variables.yaml de esta carpeta
#   y vuelve a ejecutarlo (igual que en el TODO [2]).
#   Pista: gcloud run jobs update <job> --region=... --env-vars-file="$PSScriptRoot/variables.yaml"
throw "Completa el TODO [4]"

Write-Host "`n== 4. Una ejecución con otro valor, sin cambiar el job"
gcloud run jobs execute $JOB --region=$REGION --update-env-vars="NOMBRE=Ejecucion puntual" --wait
Comprobar-Paso "gcloud run jobs execute --update-env-vars"

Write-Host "`n== 5. Las ejecuciones del job"
gcloud run jobs executions list --job=$JOB --region=$REGION --limit=5
Comprobar-Paso "gcloud run jobs executions list"

Write-Host "`n== 6. Los logs (Cloud Logging tarda unos segundos en recibirlos)"
Start-Sleep -Seconds 20
# TODO [5] Lee los logs del job de los últimos 15 minutos (hasta 10 líneas), mostrando
#   solo la hora y el texto.
#   - El filtro:  "resource.type=cloud_run_job AND resource.labels.job_name=$JOB AND textPayload:*"
#     (textPayload:* deja solo las líneas con texto: omite los registros de auditoría)
#   - Opciones:   --freshness=15m --limit=10 --format="value(timestamp,textPayload)"
#   Pista: gcloud logging read "<filtro>" <opciones>   (y su Comprobar-Paso)
throw "Completa el TODO [5]"
