# Hola Mundo Docker

Proyecto de ejemplo para aprender a trabajar con Docker y variables de entorno usando Python.

## Descripción

Este proyecto contiene scripts Python simples que demuestran:
- Ejecución de aplicaciones Python en contenedores Docker
- Uso de variables de entorno en contenedores Docker
- Construcción de imágenes Docker personalizadas

## Estructura del Proyecto

```
WKS_CLOUD_RUN_TEST/
├── README.md                           # Este archivo
├── .gitignore                          # Configuración de archivos a ignorar en Git
├── .venv/                              # Entorno virtual de Python (desarrollo local)
├── .vscode/                            # Configuración de VS Code
├── Dockerfile_hola_mundo               # Dockerfile básico
├── Dockerfile_hola_mundo_variables_env # Dockerfile con variables de entorno
├── .env                                # Archivo con Variables de entorno para el contenedor
├── requirements.txt                    # Dependencias Python
├── WKS_CLOUD_RUN_TEST.code-workspace  # Configuración del workspace
├── respaldos/                          # Directorio de respaldos
└── src/
    ├── hola_mundo_docker.py                        # Script simple sin variables de entorno
    └── hola_mundo_docker_con_variables_env_so.py   # Script con variables de entorno
```

## Requisitos

- Docker instalado y en funcionamiento
- Windows, Linux o macOS

## Construcción de la Imagen

### Opción A: Usar el Dockerfile básico que utiliza como ENTRYPOINT el Modulo python hola_mundo_docker.py
```bash
docker build -t hola_mundo:basico -f Dockerfile_hola_mundo .
```

### Opción B: Usar el Dockerfile con variables de entorno que utiliza como ENTRYPOINT el Modulo python hola_mundo_docket_con_variables_env_so.py
```bash
docker build -t hola_mundo:variables-env -f Dockerfile_hola_mundo_variables_env .
```

## Ejecución del Contenedor

### Opción 1: Ejecución básica
```bash
docker run --rm hola_mundo:basico
```

### Opción 2: Con variable de entorno personalizada
Sobrescribe la variable `NOMBRE` definida en el Dockerfile:

```bash
docker run --rm -e NOMBRE=Juan Perez hola_mundo:variables-env
```

### Opción 3: Con nombre asignado al contenedor
```bash
docker run --rm --name mi_contenedor hola_mundo:variables-env
```

### Opción 4: Con archivo .env
Crea un archivo `.env` en el directorio del proyecto:

```bash
# Archivo: .env
NOMBRE=MiValor
```

Luego ejecuta el contenedor con:

```bash
docker run --rm --env-file .env hola_mundo:variables-env
```

## Variables de Entorno

El Dockerfile `Dockerfile_hola_mundo_variables_env` define la variable de entorno:
- **NOMBRE**: Valor por defecto es `PERICLES`

Para sobrescribir este valor al ejecutar el contenedor:

```bash
docker run --rm -e NOMBRE=OtroNombre hola_mundo:variables-env
```

## Gestión de Contenedores

### Listar contenedores en ejecución
```bash
docker ps
```

### Listar todos los contenedores (incluyendo detenidos)
```bash
docker ps -a
```

### Detener un contenedor
```bash
docker stop nombre_contenedor
```

### Eliminar un contenedor
```bash
docker rm nombre_contenedor
```

### Eliminar todos los contenedores detenidos
```bash
docker container prune
```

### Ver uso de espacio en disco
```bash
docker system df
```

## Parámetros Importantes

- `--rm`: Elimina automáticamente el contenedor al terminar
- `-e`: Define variables de entorno
- `--name`: Asigna un nombre al contenedor
- `-it`: Modo interactivo

## Estructura de Directorios

### `.venv/`
Directorio del entorno virtual de Python para desarrollo local.

**¿Qué es?**
- Entorno virtual aislado que contiene las dependencias Python del proyecto
- Permite trabajar con versiones específicas de paquetes sin afectar al sistema global

**Crear el entorno virtual:**
```bash
python -m venv .venv
```

**Activar el entorno virtual:**
- **Windows:**
  ```bash
  .venv\Scripts\activate
  ```
- **Linux/macOS:**
  ```bash
  source .venv/bin/activate
  ```

**Desactivar el entorno virtual:**
```bash
deactivate
```

**NO debe incluirse en el control de versiones** (agregar a `.gitignore`):
```
.venv/
```

## Configuración de Git (.gitignore)

El archivo `.gitignore` está configurado para excluir:

### Entorno Virtual
- `/.venv/` — Entorno virtual de Python (específico del desarrollador)

### Variables de Entorno
- `.env` — Archivo de variables de entorno con valores sensibles
- `.env.local` — Configuraciones locales
- `.env.*.local` — Variantes por ambiente

### Archivos de Python
- `__pycache__/` — Archivos compilados de Python
- `*.py[cod]` — Archivos bytecode
- `*.egg-info/` — Información de paquetes instalados
- `dist/`, `build/` — Directorios de distribución

### IDE y Editores
- `.vscode/` — Configuración de VS Code
- `.idea/` — Configuración de PyCharm/IntelliJ
- Archivos temporales de editores (`*.swp`, `*~`)

### Testing y Logs
- `.pytest_cache/` — Cache de pytest
- `.coverage` — Reportes de cobertura
- `*.log` — Archivos de log

### Archivos Temporales
- `*.bak`, `*.tmp` — Archivos temporales

Esta configuración garantiza que:
✅ No se suban variables sensibles (`.env`)
✅ No se contamina el repositorio con archivos generados
✅ El repositorio se mantiene limpio y enfocado en el código fuente

## Punto de Entrada

Los Dockerfiles ejecutan los siguientes scripts:
- **Dockerfile_hola_mundo**: Ejecuta `src/hola_mundo_docker.py`
- **Dockerfile_hola_mundo_variables_env**: Ejecuta `src/hola_mundo_docker_con_variables_env_so.py`

## Despliegue a Cloud Run Job

### Paso 1: Crear un repositorio en Artifact Registry
```bash
gcloud artifacts repositories create hola-mundo-repo \
  --repository-format=docker \
  --location=us-central1 \
  --project=TU_PROYECTO_ID
```

### Paso 2: Configurar Docker para autenticarse con Artifact Registry
```bash
gcloud auth configure-docker us-central1-docker.pkg.dev
```

### Paso 3: Construir y subir la imagen a Artifact Registry
```bash
docker build -t us-central1-docker.pkg.dev/TU_PROYECTO_ID/hola-mundo-repo/hola_mundo:variables-env \
  -f Dockerfile_hola_mundo_variables_env .

docker push us-central1-docker.pkg.dev/TU_PROYECTO_ID/hola-mundo-repo/hola_mundo:variables-env
```

### Paso 4: Crear Cloud Run Job
```bash
gcloud run jobs create hola-mundo-job \
  --image=us-central1-docker.pkg.dev/TU_PROYECTO_ID/hola-mundo-repo/hola_mundo:variables-env \
  --region=us-central1 \
  --set-env-vars=NOMBRE=variables_archivo
```

### Paso 5: Ejecutar el Job
```bash
gcloud run jobs execute hola-mundo-job --region=us-central1
```

### Paso 6: Ver los logs
```bash
gcloud run jobs logs hola-mundo-job --region=us-central1
```

### Variables de entorno en Cloud Run Job
En lugar de usar archivos `.env`, Cloud Run Job utiliza la opción `--set-env-vars`:

```bash
gcloud run jobs create hola-mundo-job \
  --image=TU_IMAGEN \
  --region=us-central1 \
  --set-env-vars=NOMBRE=MiValor,OTRA_VAR=OtroValor
```

O desde un archivo:
```bash
gcloud run jobs create hola-mundo-job \
  --image=TU_IMAGEN \
  --region=us-central1 \
  --env-vars-file=variables.yaml
```

**Formato de `variables.yaml`:**
```yaml
NOMBRE: MiValor
OTRA_VAR: OtroValor
```

## Notas

- El proyecto no tiene dependencias externas, solo utiliza módulos estándar de Python (`os`)
- Las variables de entorno se obtienen usando `os.getenv()` en Python
- El contenedor se elimina automáticamente con la opción `--rm` en desarrollo local
- `.venv` es específico del desarrollo local, no se incluye en la imagen Docker
- Para Cloud Run Job, reemplaza `TU_PROYECTO_ID` con tu ID de proyecto de GCP
- La región `us-central1` puede cambiarse según tus preferencias
