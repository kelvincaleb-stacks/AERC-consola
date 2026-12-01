"""
Proyecto ARC - Autoevaluación SENA por consola (Python y MySQL)
- abrir un asistente
- login o registro
- si elegimos registro, creara un usuario en la base de datos
- si elegimos login, identifica al usuario y nos muestra el menu
"""

from usuarios import acciones

print("""
Acciones disponibles:
   -registro
   -login
""")

hazel = acciones.acciones()

accion = input("que quiere hacer?: ")

if accion == "registro":
    hazel.registro()

elif accion == "login":
    hazel.login()