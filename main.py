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
   -(1)registro
   -(2)login
""")

hazel = acciones.acciones()

accion = input("que quiere hacer?: ")

if accion == "1":
    hazel.registro()

elif accion == "2":
    hazel.login()

else:
    print("\n! Accion no valida...!")