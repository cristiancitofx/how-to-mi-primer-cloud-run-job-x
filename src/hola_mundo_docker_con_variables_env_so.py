
# Obtenemos el valor de la variable de entorno "NOMBRE"
import os
nombre = os.getenv("NOMBRE", "Mundo") # Valor por defecto "Mundo" si la variable no está definida

print(f"Hola {nombre} al Mundo Docker con Variables de Entorno")