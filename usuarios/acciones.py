import datetime
import usuarios.usuarios as modelo
import registros.acciones
import autoevaluaciones.acciones
import evaluadores.acciones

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
            email = input("digita tu correo: ")
            password = input("digita tu contraseña: ")

            usuario = modelo.usuario('', '', email, password)
            login = usuario.identificar()

            correcto = (email == login[3])
        except Exception as e:
            correcto = False

        if correcto:
            if login[4] == "Evaluador":
                hazEl = evaluadores.acciones.acciones()
                hazEl.panel(login)
            else:
                self.proximasAcciones(login)
        else:
            print("login incorrecto !¡ intentalo mas tarde")

    def proximasAcciones(self, usuario):
        hoy = datetime.datetime.now()
        fecha = f"{DIAS[hoy.weekday()]} {hoy.day} de {MESES[hoy.month - 1]} de {hoy.year}"

        print("\n+" + "-" * 58 + "+")
        print("|  ARC - Autoevaluacion de programas".ljust(59) + "|")
        print(f"|  Hola, {usuario[1]} ({usuario[4]})".ljust(59) + "|")
        print(f"|  {CENTRO}".ljust(59) + "|")
        print(f"|  {fecha}".ljust(59) + "|")
        print("+" + "-" * 58 + "+")

        print("""
   QUE DESEAS HACER?

   [1] Agregar registro calificado
   [2] Crear autoevaluacion
   [3] Renovar registro calificado
   [0] Salir
""")

        accion = input("   Opcion >> ")

        if accion == "1":
            hazEl = registros.acciones.acciones()
            hazEl.crear(usuario)
            self.proximasAcciones(usuario)
        elif accion == "2":
            hazEl = autoevaluaciones.acciones.acciones()
            hazEl.crear(usuario)
            self.proximasAcciones(usuario)
        elif accion == "3":
            hazEl = autoevaluaciones.acciones.acciones()
            hazEl.renovar(usuario)
            self.proximasAcciones(usuario)
        elif accion == "0":
            print(f"\nHasta pronto, {usuario[1]}!!")
            exit()
        else:
            print("\nopcion no valida, intentalo de nuevo")
            self.proximasAcciones(usuario)