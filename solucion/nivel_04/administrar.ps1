# Nivel 4: el ciclo de vida de un contenedor, paso a paso.
#   construir la imagen → ejecutar un contenedor con nombre → verlo terminado
#   → leer su salida otra vez → eliminarlo → revisar imágenes y espacio
#
# Ejecutar (desde la raíz del repositorio):
#   powershell -ExecutionPolicy Bypass -File solucion/nivel_04/administrar.ps1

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
docker run --name $CONTENEDOR -e NOMBRE="Ana" $IMAGEN
Comprobar-Paso "docker run"

Write-Host "`n== 3. El contenedor terminó, pero sigue existiendo (Exited)"
docker ps -a --filter "name=$CONTENEDOR"
Comprobar-Paso "docker ps"

Write-Host "`n== 4. Su salida se puede leer otra vez"
docker logs $CONTENEDOR
Comprobar-Paso "docker logs"

Write-Host "`n== 5. Eliminar el contenedor (la imagen se conserva)"
docker rm $CONTENEDOR
Comprobar-Paso "docker rm"

Write-Host "`n== 6. Imágenes del curso y espacio que ocupa Docker"
docker image ls hola-mundo
Comprobar-Paso "docker image ls"
docker system df
Comprobar-Paso "docker system df"
