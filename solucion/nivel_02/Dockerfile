# Dockerfile del nivel 2: la receta de la imagen que ejecuta app.py.
#
# Construir:  docker build -t hola-mundo:basico solucion/nivel_02
# Ejecutar:   docker run --rm hola-mundo:basico

# Imagen base: Python 3.13 en su versión slim (Debian reducido, ~45 MB comprimida)
FROM python:3.13-slim

# 1. No generar archivos .pyc dentro del contenedor.
# 2. Escribir la salida al momento, sin búfer: los logs aparecen en tiempo real.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Carpeta de trabajo dentro de la imagen: los comandos siguientes se ejecutan aquí
WORKDIR /app

# Primero las dependencias: esta capa se reutiliza mientras requirements.txt no cambie
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Después el código, que cambia más a menudo
COPY app.py .

# El programa que se ejecuta al iniciar el contenedor (forma exec: una lista JSON)
ENTRYPOINT ["python", "app.py"]
