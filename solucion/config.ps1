# Configuración común de los niveles 5 a 12 (Google Cloud).
# Cada script la carga al empezar con:   . "$PSScriptRoot/../config.ps1"
#
# El proyecto se toma de gcloud (gcloud config set project <ID>, Paso 6 de la guía):
# así este archivo sirve igual para cualquier proyecto.

# gcloud no hace preguntas (y/N): un script no puede contestarlas, y se quedaría esperando.
# Equivale a añadir --quiet a cada comando: lo que se borra, se borra sin confirmar.
$env:CLOUDSDK_CORE_DISABLE_PROMPTS = "1"

$PROYECTO    = (gcloud config get-value project 2>$null)
$REGION      = "us-central1"                    # o southamerica-west1 (Santiago)
$REPOSITORIO = "curso-cloud-run"                # repositorio de Artifact Registry
$REGISTRO    = "$REGION-docker.pkg.dev/$PROYECTO/$REPOSITORIO"
$VERSION     = "v1"                             # etiqueta de las imágenes

# El job del nivel 7 (lo usan también los niveles 11 y 12)
$JOB = "hola-mundo-job"

# Cuenta de servicio con la que se ejecutan los jobs (se crea en el nivel 5)
$CUENTA_JOB = "job-curso@$PROYECTO.iam.gserviceaccount.com"

# Detiene el script si el último comando (docker, gcloud...) terminó con error
function Comprobar-Paso($descripcion) {
    if ($LASTEXITCODE -ne 0) { throw "Falló: $descripcion (código de salida $LASTEXITCODE)" }
}

# True si el comando termina bien. Sirve para preguntar si un recurso ya existe:
#   if (-not (Existe-Recurso { gcloud run jobs describe $JOB --region $REGION })) { ...crearlo... }
# Así un script se puede ejecutar varias veces sin fallar porque algo "ya existe".
function Existe-Recurso([scriptblock]$comando) {
    & $comando *> $null
    return ($LASTEXITCODE -eq 0)
}

# Construye la imagen de una carpeta para linux/amd64 y la sube a Artifact Registry
# (lo que hace el nivel 6, en una función). Devuelve el nombre completo de la imagen.
#   $IMAGEN = Publicar-Imagen "reintentos" $PSScriptRoot
function Publicar-Imagen($nombre, $carpeta) {
    $imagen = "$REGISTRO/${nombre}:$VERSION"
    docker build -q --platform linux/amd64 -t $imagen $carpeta | Out-Host
    Comprobar-Paso "docker build $nombre"
    docker push -q $imagen | Out-Host
    Comprobar-Paso "docker push $nombre"
    return $imagen
}

if (-not $PROYECTO) {
    throw "gcloud no tiene proyecto: ejecuta  gcloud config set project <ID_DEL_PROYECTO>"
}
