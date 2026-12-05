import datetime
import registros.registro as modelo

MODALIDADES = {
    "1": "presencial",
    "2": "virtual",
    "3": "mixta"
}

class acciones:

    def crear(self, usuario):
        print(f"\nOK {usuario[1]} !! vamos a agregar un registro calificado...")

        reg = modelo.registro()

        # paso 1: elegir el programa
        print("\n--- 1. elige el programa de formacion ---")
        filtro = input("escribe parte del nombre del programa (o enter para ver todos): ")
        programas = reg.listar_programas(filtro)

        if len(programas) == 0:
            print("\nno se encontraron programas con ese nombre")
            return

        print("\n" + "=" * 100)
        print(f"{'ID':<5}{'CODIGO':<14}{'PROGRAMA':<52}{'AREA'}")
        print("=" * 100)
        for p in programas:
            print(f"{p[0]:<5}{p[1]:<14}{p[2][:50]:<52}{p[3]}")
        print("=" * 100)

        id_programa = input("\ndigita el ID del programa: ")

        if not id_programa.isdigit():
            print("\nel ID debe ser un numero")
            return

        programa = reg.buscar_programa(id_programa)

        if programa is None:
            print("\nese ID de programa no existe")
            return

        print(f"\nprograma elegido: {programa[2]} ({programa[1]})")

        # paso 2: elegir el registro calificado del programa
        print("\n--- 2. elige el registro calificado ---")
        registros = reg.listar_por_programa(programa[0])

        if len(registros) == 0:
            print("\neste programa no tiene registros calificados")
            return

        print("\n" + "=" * 100)
        print(f"{'ID':<5}{'CODIGO':<16}{'MODALIDAD':<14}{'CENTRO'}")
        print("=" * 100)
        for r in registros:
            print(f"{r[0]:<5}{r[1]:<16}{r[2]:<14}{r[3]}")
        print("=" * 100)

        id_registro = input("\ndigita el ID del registro calificado: ")

        if not id_registro.isdigit():
            print("\nel ID debe ser un numero")
            return

        registro = reg.buscar_registro(id_registro, programa[0])

        if registro is None:
            print("\nese registro no pertenece a este programa")
            return

        # registro[2] fecha otorgamiento, [3] fecha vencimiento, [4] centro, [5] modalidad, [6] renovado
        hoy = datetime.date.today()
        print(f"\nregistro elegido: {registro[1]}")

        # paso 3: si esta vigente solo se muestran sus fechas
        if registro[3] >= hoy:
            print("Estado: VIGENTE")
            self.mostrar_fechas(reg.calcular_fechas(registro[2]))
            print("\neste registro esta vigente, no hace falta crear uno nuevo")
            return

        # si esta vencido pero ya existe uno mas nuevo, ya fue renovado
        if registro[6] > 0:
            print(f"Estado: VENCIDO el {registro[3]}")
            print("\neste registro ya fue renovado con uno mas reciente del mismo programa y centro")
            return

        # paso 4: esta vencido y sin renovar, se puede crear uno nuevo
        print(f"Estado: VENCIDO el {registro[3]}")
        crear = input("\nquieres crear un registro calificado nuevo para este programa? (s/n): ")

        if crear.lower() != "s":
            print("\nOK, no se creo ningun registro")
            return

        codigo = input("digita el codigo del nuevo registro: ").strip()

        if codigo == "":
            print("\nel codigo no puede estar vacio")
            return

        print("\nModalidades:")
        for numero, nombre_modalidad in MODALIDADES.items():
            print(f"   {numero}. {nombre_modalidad}")

        opcion = input("elige la modalidad (digita el numero): ")


        # la fecha inicial es la de hoy y de ahi salen las demas
        fechas = reg.calcular_fechas(hoy)
        self.mostrar_fechas(fechas)

        guardar = input("\nguardar este registro calificado? (s/n): ")

        if guardar.lower() != "s":
            print("\nOK, no se guardo nada")
            return

        nuevo = modelo.registro(programa[0], registro[4], codigo, MODALIDADES[opcion], hoy)
        resultado = nuevo.guardar()

        if resultado[0] >= 1:
            print(f"\nperfecto {usuario[1]}, quedo guardado el registro calificado {codigo}")
        else:
            print("\nno se pudo guardar (puede que ese codigo ya exista)")

    def mostrar_fechas(self, fechas):
        print("\n--- fechas del registro calificado ---")
        print(f"Fecha inicial:            {fechas[0]}")
        print(f"Fecha fin (7 años):       {fechas[1]}")
        print(f"Fecha de renovacion:      {fechas[2]}")
        print(f"Primera autoevaluacion:   {fechas[3]}")
        print(f"Segunda autoevaluacion:   {fechas[4]}")