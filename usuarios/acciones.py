import datetime
import usuarios.usuarios as modelo

ROLES = {
    "1": "Aseguramiento de la Calidad"
}

CENTRO = "Centro Agropecuario - Regional Cauca"

DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio",
         "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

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
            print("\nno te has registrado correctamente!! (puede que el correo o el documento ya existan)")

    def login(self):
        print("\nvale!! Identificate en el sistema...")

        try:
            email = input("digita tu correo institucional: ")
            password = input("digita tu contraseña: ")

            usuario = modelo.usuario('', '', email, password)
            login = usuario.identificar()

            if email == login[3]:
                self.proximasAcciones(login)
        except Exception as e:
            print("login incorrecto !¡ intentalo mas tarde")

    def proximasAcciones(self, usuario):
        hoy = datetime.datetime.now()
        fecha = f"{DIAS[hoy.weekday()]} {hoy.day} {MESES[hoy.month - 1]} {hoy.year}"

        print("\n" + "=" * 60)
        print(f"Bienvenido(a) {usuario[1]} - {usuario[4]}")
        print(CENTRO)
        print(fecha)
        print("=" * 60)

        print("""
====== MENU PRINCIPAL ======
1. Agregar Registro Calificado
2. Ver programas
3. Crear autoevaluacion
4. Ver autoevaluaciones
5. Subir evidencia
6. Ver evidencias
7. Calificar evidencias
8. Ver mis datos
0. Cerrar sesion
""")

        accion = input("Elige una opcion: ")

        if accion == "1":
            print("\n(pendiente) agregar registro calificado")
            self.proximasAcciones(usuario)
        elif accion == "2":
            print("\n(pendiente) ver programas")
            self.proximasAcciones(usuario)
        elif accion == "3":
            print("\n(pendiente) crear autoevaluacion")
            self.proximasAcciones(usuario)
        elif accion == "4":
            print("\n(pendiente) ver autoevaluaciones")
            self.proximasAcciones(usuario)
        elif accion == "5":
            print("\n(pendiente) subir evidencia")
            self.proximasAcciones(usuario)
        elif accion == "6":
            print("\n(pendiente) ver evidencias")
            self.proximasAcciones(usuario)
        elif accion == "7":
            print("\n(pendiente) calificar evidencias")
            self.proximasAcciones(usuario)
        elif accion == "8":
            print("\n------ MIS DATOS ------")
            print(f"Nombres:   {usuario[1]}")
            print(f"Apellidos: {usuario[2]}")
            print(f"Correo:    {usuario[3]}")
            print(f"Rol:       {usuario[4]}")
            self.proximasAcciones(usuario)
        elif accion == "0":
            print(f"\nOK {usuario[1]}, hasta pronto !!...")
            exit()
        else:
            print("\nopcion no valida, intentalo de nuevo")
            self.proximasAcciones(usuario)