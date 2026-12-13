# =============================================================================
# EJERCICIO – Nivel 6: subir la imagen a Artifact Registry
#
# Objetivo:  crear el repositorio de imágenes del proyecto, autenticar Docker,
#            construir la imagen para la arquitectura de Cloud Run y subirla.
#            La imagen es la del nivel 3 (app.py y Dockerfile ya resueltos aquí).
# Enunciado: How-To-Cloud-Run-Job.md → Parte 4 → Nivel 6 → Ejercicio del nivel 6
#
# Antes: el nivel 5 (APIs activas) y Docker Desktop abierto.
# Sustituye cada  throw "Completa el TODO [n]"  por lo que se pide y después:
#   Comprueba:  pytest tests/test_nivel_06.py -v
#   Ejecuta:    powershell -ExecutionPolicy Bypass -File ejercicios/nivel_06/subir_imagen.ps1
#   Compara:    solucion/nivel_06/subir_imagen.ps1
# =============================================================================

. "$PSScriptRoot/../config.ps1"

# Nombre completo de la imagen: región-docker.pkg.dev/proyecto/repositorio/imagen:etiqueta
$IMAGEN = "$REGISTRO/hola-mundo:$VERSION"

Write-Host "`n== 1. Repositorio $REPOSITORIO en Artifact Registry"
# TODO [1] Crea el repositorio $REPOSITORIO, solo si todavía no existe.
#   - ¿Existe?  Existe-Recurso { gcloud artifacts repositories describe $REPOSITORIO --location=$REGION }
#   - Crearlo:  gcloud artifacts repositories create $REPOSITORIO --repository-format=docker
#               --location=$REGION --description="Imagenes del curso Cloud Run Job"
#   Pista: el mismo patrón del TODO [4] del nivel 5. Un comando largo se puede partir
#          en varias líneas terminando cada una con un acento grave:  `
throw "Completa el TODO [1]"
gcloud artifacts repositories describe $REPOSITORIO --location=$REGION --format="value(name)"
Comprobar-Paso "gcloud artifacts repositories describe"

Write-Host "`n== 2. Docker usa las credenciales de gcloud para $REGION-docker.pkg.dev"
# TODO [2] Configura Docker para que use las credenciales de gcloud con el servidor
#   de imágenes de tu región:  "$REGION-docker.pkg.dev"
#   Pista: gcloud auth configure-docker <servidor>   (y después su Comprobar-Paso)
throw "Completa el TODO [2]"

Write-Host "`n== 3. Construir la imagen para linux/amd64 (la arquitectura de Cloud Run)"
# TODO [3] Construye la imagen de esta carpeta ($PSScriptRoot) con la etiqueta $IMAGEN,
#   para la plataforma linux/amd64.
#   Pista: docker build --platform <plataforma> -t <etiqueta> <carpeta>   (y su Comprobar-Paso)
throw "Completa el TODO [3]"

Write-Host "`n== 4. Subir la imagen"
# TODO [4] Sube la imagen $IMAGEN a Artifact Registry.
#   Pista: docker push <etiqueta>   (y su Comprobar-Paso)
throw "Completa el TODO [4]"

Write-Host "`n== 5. Imágenes del repositorio"
gcloud artifacts docker images list "$REGISTRO/hola-mundo" --include-tags
Comprobar-Paso "gcloud artifacts docker images list"
