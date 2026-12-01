import usuarios.usuarios as modelo

ROLES = {
    "1": "Aseguramiento de la Calidad"
}

class acciones:

    def registro(self):
        print("\nOK!! vamos a registrarte en el sistema...")
        nombre = input("cual es tu nombre?: ")
        apellidos = input("cuales son tus apellidos?: ")
        email = input("digita tu correo institucional: ")

        if not (email.endswith("@sena.edu.co") or email.endswith("@soy.sena.edu.co")):
            print("\el correo debe ser institucional (@sena.edu.co o @soy.sena.edu.co)")
            return

        documento = input("digita tu numero de documento: ")
        password = input("digita tu contraseña: ")

        print("\nRoles disponibles:")
        for numero, nombre_rol in ROLES.items():
            print(f"   {numero}. {nombre_rol}")

        opcion = input("elige tu rol (digita el numero): ")

        if opcion not in ROLES:
            print("\nrol no valido, por ahora solo esta disponible el numero 1")
            return

        rol = ROLES[opcion]

        usuario = modelo.usuario(nombre, apellidos, email, password, documento, rol)
        registro = usuario.registrar()

        if registro[0] >= 1:
            print(f"\nperfecto {registro[1].nombre} te has registrado con el email {registro[1].email} como {rol}")
        else:
            print("\nno te has registrado correctamente!! (el correo ya existe )")

    def proximasAcciones(self, usuario):
        print("""
        Acciones disponibles
        - registrar programa de formacion (programa)
        - asignar evaluador (asignar)
        - reportes (reportes)
        - salir (salir)
        """)

        accion = input("que quieres hacer?: ")

        if accion == "programa":
            print("\n(pendiente) registrar programa de formacion")
            self.proximasAcciones(usuario)
        elif accion == "asignar":
            print("\n(pendiente) asignar evaluador")
            self.proximasAcciones(usuario)
        elif accion == "reportes":
            print("\n(pendiente) reportes")
            self.proximasAcciones(usuario)
        elif accion == "salir":
            print(f"OK {usuario[1]}, hasta pronto !!...")
            exit()
        else:
            print("\nopcion no valida, intentalo de nuevo")
            self.proximasAcciones(usuario)