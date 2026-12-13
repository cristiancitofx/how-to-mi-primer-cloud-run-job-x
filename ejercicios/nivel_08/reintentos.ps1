# =============================================================================
# EJERCICIO – Nivel 8: reintentos y códigos de salida (script)
#
# Objetivo:  un job que reintenta las tareas que fallan. Con 2 fallos simulados
#            y hasta 3 reintentos, la ejecución termina bien al tercer intento.
#            Después, una ejecución con 5 fallos agota los reintentos y falla.
# Enunciado: How-To-Cloud-Run-Job.md → Parte 5 → Nivel 8 → Ejercicio del nivel 8
#
# Antes: los TODO [1] a [3] de app.py, y los niveles 5 y 6.
# Completa los TODO [4] y [5] y después:
#   Comprueba:  pytest tests/test_nivel_08.py -v
#   Ejecuta:    powershell -ExecutionPolicy Bypass -File ejercicios/nivel_08/reintentos.ps1
#   Compara:    solucion/nivel_08/reintentos.ps1
# =============================================================================

. "$PSScriptRoot/../config.ps1"

$JOB_REINTENTOS = "reintentos-job"

Write-Host "`n== 1. Construir y subir la imagen reintentos:$VERSION"
$IMAGEN = Publicar-Imagen "reintentos" $PSScriptRoot

Write-Host "`n== 2. Crear el job: hasta 3 reintentos por tarea, 2 fallos simulados"
# TODO [4] Crea (o actualiza) el job $JOB_REINTENTOS como en el nivel 7 (imagen $IMAGEN,
#   región $REGION, cuenta $CUENTA_JOB), y además:
#   - hasta 3 reintentos por tarea:              --max-retries=3
#   - cada intento puede durar hasta 60 segundos: --task-timeout=60s
#   - la variable FALLOS_SIMULADOS con valor 2:   --set-env-vars="FALLOS_SIMULADOS=2"
#   Pista: gcloud run jobs deploy ...   (y su Comprobar-Paso)
throw "Completa el TODO [4]"

Write-Host "`n== 3. Ejecutarlo: los intentos 0 y 1 fallan, el 2 termina bien"
gcloud run jobs execute $JOB_REINTENTOS --region=$REGION --wait
Comprobar-Paso "gcloud run jobs execute"

Write-Host "`n== 4. Una ejecución con 5 fallos: 1 intento + 3 reintentos no alcanzan"
# TODO [5] Ejecuta el job con FALLOS_SIMULADOS=5 solo para esta ejecución, y espera.
#   Esta vez la ejecución DEBE fallar, así que no uses Comprobar-Paso:
#   - si $LASTEXITCODE no es 0:  Write-Host "La ejecución falló, como se esperaba: ..."
#   - si es 0:                   throw "La ejecución debía fallar: ..."
#   Pista: gcloud run jobs execute <job> --region=... --update-env-vars="FALLOS_SIMULADOS=5" --wait
#          if ($LASTEXITCODE -ne 0) { ... } else { ... }
throw "Completa el TODO [5]"

Write-Host "`n== 5. Las ejecuciones del job"
gcloud run jobs executions list --job=$JOB_REINTENTOS --region=$REGION --limit=2
Comprobar-Paso "gcloud run jobs executions list"

Write-Host "`n== 6. Los logs de todos los intentos (del más nuevo al más antiguo)"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_REINTENTOS AND textPayload:*" `
    --freshness=15m --limit=14 --format="value(timestamp,severity,textPayload)"
Comprobar-Paso "gcloud logging read"
