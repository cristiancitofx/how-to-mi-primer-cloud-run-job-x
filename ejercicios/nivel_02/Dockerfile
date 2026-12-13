# =============================================================================
# EJERCICIO – Nivel 2: el primer Dockerfile
#
# Objetivo:  la receta de una imagen que ejecuta app.py (el programa del
#            nivel 1, ya resuelto en esta carpeta).
# Enunciado: How-To-Cloud-Run-Job.md → Parte 3 → Nivel 2 → Ejercicio del nivel 2
#
# Escribe cada instrucción debajo de su TODO, en orden, y después:
#   Comprueba:  pytest tests/test_nivel_02.py -v
#   Construye:  docker build -t hola-mundo:basico ejercicios/nivel_02
#   Ejecuta:    docker run --rm hola-mundo:basico
#   Compara:    solucion/nivel_02/Dockerfile
# =============================================================================

# TODO [1] Imagen base: Python 3.13 en su versión slim.
#   Pista: FROM imagen:etiqueta   (la etiqueta es 3.13-slim)


# TODO [2] Dos variables de entorno de Python, con valor 1:
#   - PYTHONDONTWRITEBYTECODE: no generar archivos .pyc
#   - PYTHONUNBUFFERED: escribir la salida al momento (logs en tiempo real)
#   Pista: ENV NOMBRE=valor OTRO=valor   (se puede partir la línea con \)


# TODO [3] Carpeta de trabajo dentro de la imagen: /app
#   Pista: WORKDIR ruta


# TODO [4] Las dependencias, ANTES que el código:
#   - copia requirements.txt a la carpeta de trabajo (destino: .)
#   - instálalas con pip, sin guardar caché:  pip install --no-cache-dir -r requirements.txt
#   Pista: COPY origen destino   y   RUN comando


# TODO [5] El código: copia app.py a la carpeta de trabajo.


# TODO [6] El programa que se ejecuta al iniciar el contenedor: python app.py
#   Usa la forma exec, una lista JSON con comillas dobles.
#   Pista: ENTRYPOINT ["programa", "argumento"]

