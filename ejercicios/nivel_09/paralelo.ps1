# =============================================================================
# EJERCICIO – Nivel 9: tareas en paralelo (script)
#
# Objetivo:  un job cuya ejecución tiene 3 tareas que corren a la vez; cada
#            una procesa su parte de los archivos (app.py).
# Enunciado: How-To-Cloud-Run-Job.md → Parte 5 → Nivel 9 → Ejercicio del nivel 9
#
# Antes: los TODO [1] a [3] de app.py, y los niveles 5 y 6.
# Completa los TODO [4] y [5] y después:
#   Comprueba:  pytest tests/test_nivel_09.py -v
#   Ejecuta:    powershell -ExecutionPolicy Bypass -File ejercicios/nivel_09/paralelo.ps1
#   Compara:    solucion/nivel_09/paralelo.ps1
# =============================================================================

. "$PSScriptRoot/../config.ps1"

$JOB_PARALELO = "paralelo-job"

Write-Host "`n== 1. Construir y subir la imagen paralelo:$VERSION"
$IMAGEN = Publicar-Imagen "paralelo" $PSScriptRoot

Write-Host "`n== 2. Crear el job: 3 tareas por ejecución, las 3 a la vez"
# TODO [4] Crea (o actualiza) el job $JOB_PARALELO como en el nivel 7 (imagen $IMAGEN,
#   región $REGION, cuenta $CUENTA_JOB), y además:
#   - 3 tareas por ejecución:          --tasks=3
#   - hasta 3 tareas al mismo tiempo:  --parallelism=3
#   Pista: gcloud run jobs deploy ...   (y su Comprobar-Paso)
throw "Completa el TODO [4]"

Write-Host "`n== 3. Ejecutarlo y esperar a que terminen las 3 tareas"
# TODO [5] Ejecuta el job $JOB_PARALELO y espera a que termine (como en el nivel 7).
throw "Completa el TODO [5]"

Write-Host "`n== 4. Los logs de las tres tareas, en orden"
Start-Sleep -Seconds 20
gcloud logging read "resource.type=cloud_run_job AND resource.labels.job_name=$JOB_PARALELO AND textPayload:*" `
    --freshness=15m --limit=20 --order=asc --format="value(textPayload)"
Comprobar-Paso "gcloud logging read"
