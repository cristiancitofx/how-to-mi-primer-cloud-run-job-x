# Dockerfile del nivel 3: igual que el del nivel 2, más la variable NOMBRE.
#
# Construir:  docker build -t hola-mundo:variables-env solucion/nivel_03
# Ejecutar:   docker run --rm hola-mundo:variables-env
#             docker run --rm -e NOMBRE="Juan Pérez" hola-mundo:variables-env
#             docker run --rm --env-file solucion/nivel_03/.env.ejemplo hola-mundo:variables-env

FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Valor por defecto de NOMBRE dentro de la imagen.
# docker run -e NOMBRE=... (o --env-file) lo sustituye al ejecutar el contenedor.
ENV NOMBRE=PERICLES

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

ENTRYPOINT ["python", "app.py"]
