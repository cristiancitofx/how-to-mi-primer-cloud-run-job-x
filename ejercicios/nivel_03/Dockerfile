# =============================================================================
# EJERCICIO – Nivel 3: variables de entorno (Dockerfile)
#
# Es el Dockerfile del nivel 2, ya resuelto, al que le falta la variable NOMBRE.
#
# Completa el TODO [3] y después:
#   Comprueba:  pytest tests/test_nivel_03.py -v
#   Construye:  docker build -t hola-mundo:variables-env ejercicios/nivel_03
#   Ejecuta:    docker run --rm hola-mundo:variables-env
#               docker run --rm -e NOMBRE="Juan Pérez" hola-mundo:variables-env
#   Compara:    solucion/nivel_03/Dockerfile
# =============================================================================

FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# TODO [3] Valor por defecto de NOMBRE dentro de la imagen: PERICLES
#   docker run -e NOMBRE=... (o --env-file) lo sustituirá al ejecutar el contenedor.
#   Pista: ENV NOMBRE=valor


WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

ENTRYPOINT ["python", "app.py"]
