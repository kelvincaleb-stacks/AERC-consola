import programas.programa as modelo

class acciones:

    def mostrar(self, usuario):
        print(f"\nVale {usuario[1]}!! Aqui tienes los programas de formacion: ")

        filtro = input("escribe parte del nombre para buscar (o enter para ver todos): ")

        programa = modelo.programa()
        programas = programa.listar(filtro)

        
        print(f"{'ID':<5}{'CODIGO':<14}{'PROGRAMA':<52}{'AREA'}")
        print("=" * 100)

        for p in programas:
            print(f"{p[0]:<5}{p[1]:<14}{p[2][:50]:<52}{p[3]}")

      
        print(f"total: {len(programas)} programas")