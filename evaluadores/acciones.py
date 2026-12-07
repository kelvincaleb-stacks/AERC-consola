import datetime
import re
import textwrap
import evaluadores.evaluador as modelo

DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio",
         "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

TIPOS = {1: "Autoevaluacion 1", 2: "Autoevaluacion 2", 3: "Renovacion"}

class acciones:

    def registro(self):
        print("\nOK!! vamos a registrarte como evaluador...")

        ev = modelo.evaluador()

        documento = input("digita tu numero de documento: ").strip()

        if not documento.isdigit() or len(documento) > 20:
            print("\nel documento debe ser solo numeros")
            return

        existente = ev.buscar_por_documento(documento)

        # caso 1: la persona ya esta cargada (por ejemplo desde el Excel) y solo debe crear su clave
        if existente is not None:
            if existente[3] != "Evaluador":
                print("\neste documento pertenece a otro tipo de usuario")
                return

            if existente[4] is not None:
                print("\nya tienes una cuenta de evaluador, entra con la opcion login")
                return

            print(f"\nhola {existente[1]}, ya estas en el sistema, solo falta crear tu contraseña")
            correo = input("digita el correo con el que te registraron: ").strip().lower()

            if correo != existente[2].lower():
                print("\nese correo no coincide con el del documento")
                return

            password = self.pedir_password()

            if password is None:
                return

            if ev.activar(existente[0], password) >= 1:
                print(f"\nperfecto {existente[1]}, tu cuenta quedo activada, ya puedes entrar con login")
            else:
                print("\nno se pudo activar la cuenta")

            return

        # caso 2: persona nueva
        nombre = input("cual es tu nombre?: ").strip()
        apellidos = input("cuales son tus apellidos?: ").strip()
        correo = input("digita tu correo: ").strip().lower()

        if nombre == "" or apellidos == "":
            print("\nel nombre y los apellidos no pueden estar vacios")
            return

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", correo):
            print("\nese correo no es valido")
            return

        if ev.existe_correo(correo):
            print("\nese correo ya esta registrado")
            return

        password = self.pedir_password()

        if password is None:
            return

        cargos = ev.listar_cargos()

        print("\nCargos disponibles:")
        for c in cargos:
            print(f"   {c[0]:<4}{c[1]}")

        id_cargo = input("elige tu cargo (digita el numero): ").strip()

        if not id_cargo.isdigit() or int(id_cargo) not in [c[0] for c in cargos]:
            print("\ncargo no valido")
            return

        nuevo = modelo.evaluador(nombre, apellidos, correo, password, documento, int(id_cargo))
        resultado = nuevo.registrar()

        if resultado[0] >= 1:
            print(f"\nperfecto {nombre}, quedaste registrado como evaluador, ya puedes entrar con login")
        else:
            print("\nno te has registrado correctamente!!")

    def pedir_password(self):
        password = input("crea tu contraseña (minimo 4 caracteres): ")

        if len(password) < 4:
            print("\nla contraseña es muy corta")
            return None

        repetir = input("repite tu contraseña: ")

        if password != repetir:
            print("\nlas contraseñas no coinciden")
            return None

        return password

    def panel(self, usuario):
        ev = modelo.evaluador()

        while True:
            hoy = datetime.datetime.now()
            fecha = f"{DIAS[hoy.weekday()]} {hoy.day} de {MESES[hoy.month - 1]} de {hoy.year}"
            cargos = ev.cargos_de(usuario[0])
            nombres_cargos = ", ".join([c[0] for c in cargos])

            print("\n+" + "-" * 58 + "+")
            print("|  ARC - Panel de evaluador".ljust(59) + "|")
            print(f"|  Hola, {usuario[1]}".ljust(59) + "|")
            print(f"|  {nombres_cargos}"[:58].ljust(59) + "|")
            print(f"|  {fecha}".ljust(59) + "|")
            print("+" + "-" * 58 + "+")

            print("""
   QUE DESEAS HACER?

   [1] Lo que me toca evaluar
   [2] Mis datos
   [0] Salir
""")

            accion = input("   Opcion >> ")

            if accion == "1":
                self.mostrar_asignaciones(usuario, cargos)
            elif accion == "2":
                datos = ev.datos_de(usuario[0])
                print("\n--- MIS DATOS ---")
                print(f"Documento: {datos[0]}")
                print(f"Nombres:   {datos[1]}")
                print(f"Apellidos: {datos[2]}")
                print(f"Correo:    {datos[3]}")
                print(f"Cargo(s):  {nombres_cargos}")
            elif accion == "0":
                print(f"\nHasta pronto, {usuario[1]}!!")
                exit()
            else:
                print("\nopcion no valida, intentalo de nuevo")

    def mostrar_asignaciones(self, usuario, cargos):
        ev = modelo.evaluador()
        asignaciones = ev.listar_asignaciones(usuario[0])

        print("\n--- LO QUE ME TOCA EVALUAR ---")

        if len([c for c in cargos if c[1] == 1]) > 0:
            print("tu cargo solo puede evaluar un programa de formacion")

        if len(asignaciones) == 0:
            print("\ntodavia no tienes evidencias asignadas")
            return

        programa_actual = ""
        numero = 0

        for a in asignaciones:
            numero += 1

            if a[1] != programa_actual:
                programa_actual = a[1]
                print(f"\nPROGRAMA: {a[1]}")
                print(f"   {'N':<4}{'REGISTRO':<16}{'TIPO':<20}{'EVIDENCIA':<12}{'ESTADO'}")

            tipo = TIPOS.get(a[3], "Autoevaluacion")
            estado = "EVALUADA" if a[5] > 0 else "POR EVALUAR"
            print(f"   {numero:<4}{a[2]:<16}{tipo:<20}{a[4]:<12}{estado}")

        opcion = input("\ndigita el N de la evidencia para ver el detalle (0 para volver): ").strip()

        if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > len(asignaciones):
            return

        detalle = ev.detalle_asignacion(asignaciones[int(opcion) - 1][0], usuario[0])

        print("\n--- DETALLE DE LA EVIDENCIA ---")
        print(f"Programa:      {detalle[0]}")
        print(f"Registro:      {detalle[1]}")
        print(f"Tipo:          {TIPOS.get(detalle[2], 'Autoevaluacion')}")
        print(f"Condicion:     {detalle[3]}")
        print(f"Evidencia:     {detalle[4]}")
        print("Lo que se pide:")

        for linea in detalle[5].splitlines():
            if linea.strip() == "":
                print("")
            else:
                print(textwrap.fill(linea, width=80, initial_indent="   ", subsequent_indent="   "))

        print(f"\nDocumento:     {detalle[6]}")
        print(f"Guardado en:   {detalle[7]}")
        print(f"Asignada el:   {detalle[8]}")
        print(f"Asignada por:  {detalle[9]} {detalle[10]}")