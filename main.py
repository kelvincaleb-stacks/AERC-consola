"""
Proyecto ARC - Autoevaluación SENA por consola (Python y MySQL)
- registro y login de usuarios
- menu: registrar programa, asignar evaluador, reportes
"""

import usuarios.conexion as conexion

connect = conexion.conectar()
print("Conectado a la base:", connect[0].database)