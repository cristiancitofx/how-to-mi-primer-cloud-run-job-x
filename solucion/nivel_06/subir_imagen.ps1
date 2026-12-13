# Nivel 6: subir la imagen a Artifact Registry.
#   repositorio → Docker autenticado → imagen para linux/amd64 → docker push
#
# Ejecutar (desde la raíz del repositorio):
#   powershell -ExecutionPolicy Bypass -File solucion/nivel_06/subir_imagen.ps1

. "$PSScriptRoot/../config.ps1"

# Nombre completo de la imagen: región-docker.pkg.dev/proyecto/repositorio/imagen:etiqueta
$IMAGEN = "$REGISTRO/hola-mundo:$VERSION"

Write-Host "`n== 1. Repositorio $REPOSITORIO en Artifact Registry"
if (-not (Existe-Recurso { gcloud artifacts repositories describe $REPOSITORIO --location=$REGION })) {
    gcloud artifacts repositories create $REPOSITORIO --repository-format=docker `
        --location=$REGION --description="Imagenes del curso Cloud Run Job"
    Comprobar-Paso "gcloud artifacts repositories create"
}
gcloud artifacts repositories describe $REPOSITORIO --location=$REGION --format="value(name)"
Comprobar-Paso "gcloud artifacts repositories describe"

Write-Host "`n== 2. Docker usa las credenciales de gcloud para $REGION-docker.pkg.dev"
gcloud auth configure-docker "$REGION-docker.pkg.dev"
Comprobar-Paso "gcloud auth configure-docker"

Write-Host "`n== 3. Construir la imagen para linux/amd64 (la arquitectura de Cloud Run)"
docker build --platform linux/amd64 -t $IMAGEN $PSScriptRoot
Comprobar-Paso "docker build"

Write-Host "`n== 4. Subir la imagen"
docker push $IMAGEN
Comprobar-Paso "docker push"

Write-Host "`n== 5. Imágenes del repositorio"
gcloud artifacts docker images list "$REGISTRO/hola-mundo" --include-tags
Comprobar-Paso "gcloud artifacts docker images list"
