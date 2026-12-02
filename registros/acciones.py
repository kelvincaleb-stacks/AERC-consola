import registros.registro as modelo

class acciones:

    def crear(self, usuario):
        print(f"\nOK {usuario[1]} !! vamos a registrar un registro calificado...")

        reg = modelo.registro()

        # paso 1: elegir el programa
        print("\n--- 1. elige el programa de formacion ---")
        filtro = input("escribe parte del nombre del programa (o enter para ver todos): ")
        programas = reg.listar_programas(filtro)

        if len(programas) == 0:
            print("\nno se encontraron programas con ese nombre")
            return

        print("****************************************************")
        print(f"{'ID':<5}{'CODIGO':<14}{'PROGRAMA':<52}{'AREA'}")
        print("****************************************************")
        for p in programas:
            print(f"{p[0]:<5}{p[1]:<14}{p[2][:50]:<52}{p[3]}")
        print("***************************************************")

        id_programa = input("\ndigita el ID del programa: ")

        if not id_programa.isdigit():
            print("\n el ID debe ser un numero")
            return

        programa = reg.buscar_programa(id_programa)

        if programa is None:
            print("\nese ID de programa no existe")
            return

        print(f"\nprograma elegido: {programa[2]} ({programa[1]})")

        # paso 2: elegir el centro de formacion
        print("\n--- 2. elige el centro de formacion ---")
        filtro = input("escribe parte del nombre o del municipio (o enter para ver todos): ")
        centros = reg.listar_centros(filtro)

        if len(centros) == 0:
            print("\nno se encontraron centros con ese nombre")
            return

        print("\n""**********************************************************")
        print(f"{'ID':<5}{'CODIGO':<9}{'CENTRO':<60}{'MUNICIPIO'}")
        print("***********************************************************")
        for c in centros:
            print(f"{c[0]:<5}{c[1]:<9}{c[2][:58]:<60}{c[3]}")
        print("***********************************************************")

        id_centro = input("\ndigita el ID del centro: ")

        if not id_centro.isdigit():
            print("\n el ID debe ser un numero")
            return

        centro = reg.buscar_centro(id_centro)

        if centro is None:
            print("\nese ID de centro no existe")
            return

        print(f"\ncentro elegido: {centro[2]} - {centro[3]}")

        print("\n(gracias por la informacion,despues del jueves terminamos")