# =============================================================================
# EJERCICIO – Nivel 4: administrar contenedores e imágenes
#
# Objetivo:  un script que recorre el ciclo de vida de un contenedor:
#            construir → ejecutar con nombre → verlo terminado → leer su
#            salida → eliminarlo → revisar imágenes y espacio.
#            La imagen es la del nivel 3 (app.py y Dockerfile ya resueltos aquí).
# Enunciado: How-To-Cloud-Run-Job.md → Parte 3 → Nivel 4 → Ejercicio del nivel 4
#
# Sustituye cada  throw "Completa el TODO [n]"  por el comando que se pide y después:
#   Comprueba:  pytest tests/test_nivel_04.py -v
#   Ejecuta:    powershell -ExecutionPolicy Bypass -File ejercicios/nivel_04/administrar.ps1
#   Compara:    solucion/nivel_04/administrar.ps1
# =============================================================================

$IMAGEN     = "hola-mundo:nivel4"
$CONTENEDOR = "hola-nivel4"

# Detiene el script si el último comando (docker, gcloud...) terminó con error
function Comprobar-Paso($descripcion) {
    if ($LASTEXITCODE -ne 0) { throw "Falló: $descripcion (código de salida $LASTEXITCODE)" }
}

# Si quedó un contenedor de una ejecución anterior, se elimina para poder reutilizar el nombre
if (docker ps -aq --filter "name=^$CONTENEDOR$") { docker rm -f $CONTENEDOR | Out-Null }

Write-Host "`n== 1. Construir la imagen $IMAGEN"
docker build -q -t $IMAGEN $PSScriptRoot
Comprobar-Paso "docker build"

Write-Host "`n== 2. Ejecutar un contenedor con nombre, sin --rm"
# TODO [1] Ejecuta la imagen $IMAGEN en un contenedor llamado $CONTENEDOR,
#   con la variable de entorno NOMBRE con valor "Ana", y SIN --rm
#   (así el contenedor sigue existiendo cuando termina).
#   Pista: docker run --name <nombre> -e VARIABLE="valor" <imagen>
throw "Completa el TODO [1]"
Comprobar-Paso "docker run"

Write-Host "`n== 3. El contenedor terminó, pero sigue existiendo (Exited)"
# TODO [2] Lista TODOS los contenedores (también los detenidos), filtrando por el nombre.
#   Pista: docker ps -a --filter "name=$CONTENEDOR"
throw "Completa el TODO [2]"
Comprobar-Paso "docker ps"

Write-Host "`n== 4. Su salida se puede leer otra vez"
# TODO [3] Muestra lo que escribió el contenedor $CONTENEDOR.
#   Pista: docker logs <nombre>
throw "Completa el TODO [3]"
Comprobar-Paso "docker logs"

Write-Host "`n== 5. Eliminar el contenedor (la imagen se conserva)"
# TODO [4] Elimina el contenedor $CONTENEDOR.
#   Pista: docker rm <nombre>
throw "Completa el TODO [4]"
Comprobar-Paso "docker rm"

Write-Host "`n== 6. Imágenes del curso y espacio que ocupa Docker"
# TODO [5] Dos comandos, cada uno seguido de su Comprobar-Paso:
#   - lista las imágenes del repositorio hola-mundo:   docker image ls hola-mundo
#   - muestra el espacio que ocupan imágenes, contenedores y caché:   docker system df
throw "Completa el TODO [5]"
