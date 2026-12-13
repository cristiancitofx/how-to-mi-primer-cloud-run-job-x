# Dockerfile del nivel 6: el mismo del nivel 3 (lo construye subir_imagen.ps1).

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
