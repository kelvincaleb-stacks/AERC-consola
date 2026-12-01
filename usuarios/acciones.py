import usuarios.usuarios as modelo

ROL_PERMITIDO = "Aseguramiento de la Calidad"

class acciones:

    def registro(self):
        print("\nOK!! vamos a registrarte en el sistema...")
        nombre = input("cual es tu nombre?: ")
        apellidos = input("cuales son tus apellidos?: ")
        email = input("digita tu correo institucional: ")

        if not (email.endswith("@sena.edu.co") or email.endswith("@soy.sena.edu.co")):
            print("\nel correo debe ser institucional (@sena.edu.co o @soy.sena.edu.co)")
            return

        documento = input("digita tu numero de documento: ")
        password = input("digita tu contraseña: ")

        print(f"\nRol disponible: {ROL_PERMITIDO}")
        rol = input("cual es tu rol?: ")

        if rol.strip().lower() != ROL_PERMITIDO.lower():
            print("\npor ahora solo se puede registrar el rol Aseguramiento de la Calidad")
            return

        usuario = modelo.usuario(nombre, apellidos, email, password, documento, ROL_PERMITIDO)
        registro = usuario.registrar()

        if registro[0] >= 1:
            print(f"\nperfecto {registro[1].nombre} te has registrado con el email {registro[1].email}")
        else:
            print("\nno te has registrado correctamente!! (puede que el correo o el documento ya existan)")

    def login(self):
        print("\nvale!! Identificate en el sistema...")

        try:
            email = input("digita tu correo institucional: ")
            password = input("digita tu contraseña: ")

            usuario = modelo.usuario('', '', email, password)
            login = usuario.identificar()

            if email == login[3]:
                print(f"\nBienvenid@ {login[1]}, ha ingresado correctamente como {login[4]}")
                self.proximasAcciones(login)
        except Exception as e:
            print("login incorrecto !¡ intentalo mas tarde")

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