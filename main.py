"""
Proyecto ARC - Autoevaluación SENA por consola (Python y MySQL)
- abrir un asistente
- login o registro
- si elegimos registro, creara un usuario en la base de datos
- si elegimos login, identifica al usuario y nos muestra su menu
"""

from usuarios import acciones
import evaluadores.acciones

print("""
Acciones disponibles:
   -registro    (Aseguramiento de la Calidad)
   -evaluador   (registro de evaluador)
   -login
""")

hazel = acciones.acciones()

accion = input("que quiere hacer?: ")

if accion == "registro":
    hazel.registro()

elif accion == "evaluador":
    hazEl = evaluadores.acciones.acciones()
    hazEl.registro()

elif accion == "login":
    hazel.login()