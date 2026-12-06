import datetime
import os
import shutil
import textwrap
import autoevaluaciones.autoevaluacion as modelo
import registros.registro as modelo_registro

# carpeta evidencias dentro del proyecto (junto a main.py)
RUTA_EVIDENCIAS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "evidencias")

EXTENSIONES = [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".png", ".jpg", ".jpeg", ".zip"]
TAMANO_MAXIMO = 20 * 1024 * 1024

class acciones:

    def crear(self, usuario):
        print(f"\nOK {usuario[1]} !! vamos a crear una autoevaluacion...")

        reg = modelo_registro.registro()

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

        # paso 2: elegir el registro calificado ya creado para ese programa
        print("\n--- 2. elige el registro calificado ---")
        auto = modelo.autoevaluacion()
        registros = auto.listar_registros(programa[0])

        if len(registros) == 0:
            print("\neste programa no tiene registros calificados, crealo primero con la opcion 1")
            return

        hoy = datetime.date.today()

        print("\n" + "=" * 100)
        print(f"{'ID':<5}{'CODIGO':<16}{'ESTADO':<16}{'CENTRO'}")
        print("=" * 100)
        for r in registros:
            estado = "VIGENTE" if r[2] >= hoy else "VENCIDO"
            print(f"{r[0]:<5}{r[1]:<16}{estado:<16}{r[3]}")
        print("=" * 100)

        id_registro = input("\ndigita el ID del registro calificado: ")

        if not id_registro.isdigit():
            print("\nel ID debe ser un numero")
            return

        registro = auto.buscar_registro(id_registro, programa[0])

        if registro is None:
            print("\nese registro no pertenece a este programa")
            return

        print(f"\nregistro elegido: {registro[1]}")

        # paso 3: usar la autoevaluacion en proceso o crear la que sigue
        auto = modelo.autoevaluacion(registro[0])
        existentes = auto.listar_por_registro()
        en_proceso = [a for a in existentes if a[2] == "en_proceso"]

        if len(en_proceso) > 0:
            auto.id = en_proceso[0][0]
            auto.numero = en_proceso[0][1]
            print(f"\nseguimos con la autoevaluacion {auto.numero} que esta en proceso")
        else:
            numero = max([a[1] for a in existentes]) + 1 if len(existentes) > 0 else 1

            if numero > 2:
                print("\neste registro ya tiene sus dos autoevaluaciones cerradas")
                return

            auto.numero = numero
            guardar = auto.guardar()

            if guardar[0] >= 1:
                print(f"\nperfecto {usuario[1]}, se creo la autoevaluacion {numero} con fecha de hoy")
            else:
                print("\nno se pudo crear la autoevaluacion")
                return

        # paso 4: listar las condiciones
        print("\n--- 3. elige la condicion ---")
        condiciones = auto.listar_condiciones()

        print("\n" + "=" * 80)
        print(f"{'ID':<5}{'CONDICION':<62}{'PESO'}")
        print("=" * 80)
        for c in condiciones:
            print(f"{c[0]:<5}{c[1]:<62}{c[2]}%")
        print("=" * 80)

        id_condicion = input("\ndigita el ID de la condicion: ")

        if not id_condicion.isdigit():
            print("\nel ID debe ser un numero")
            return

        condicion = auto.buscar_condicion(id_condicion)

        if condicion is None:
            print("\nesa condicion no existe")
            return

        print(f"\ncondicion elegida: {condicion[1]}")

        # paso 5: listar las evidencias de la condicion
        print("\n--- 4. elige la evidencia ---")
        evidencias = auto.listar_evidencias(condicion[0])

        print("\n" + "=" * 100)
        print(f"{'CODIGO':<10}{'EVIDENCIA':<76}{'ESTADO'}")
        print("=" * 100)
        for e in evidencias:
            resumen = " ".join(e[2].split())
            if len(resumen) > 72:
                resumen = resumen[:72] + "..."
            estado = "SUBIDA" if e[3] > 0 else "PENDIENTE"
            print(f"{e[1]:<10}{resumen:<76}{estado}")
        print("=" * 100)

        codigo = input("\ndigita el CODIGO de la evidencia (por ejemplo 1.1.1.1): ").strip()

        evidencia = auto.buscar_evidencia(codigo, condicion[0])

        if evidencia is None:
            print("\nesa evidencia no existe en esta condicion")
            return

        # paso 6: detalle de la evidencia
        print("\n--- DETALLE DE LA EVIDENCIA ---")
        print(f"Condicion: {condicion[1]}")
        print(f"Codigo:    {evidencia[1]}")
        print("Lo que se debe subir:")

        for linea in evidencia[2].splitlines():
            if linea.strip() == "":
                print("")
            else:
                print(textwrap.fill(linea, width=80, initial_indent="   ", subsequent_indent="   "))

        subida = auto.buscar_subida(evidencia[0])

        if subida is None:
            print("\nEstado:    PENDIENTE (todavia no se ha subido el documento)")
        else:
            print(f"\nEstado:    SUBIDA el {subida[2]}")
            print(f"Documento: {subida[0]}")
            print(f"Guardado:  {subida[1]}")

        # paso 7: subir el documento desde el computador si todavia no esta subido
        if subida is None:
            subir = input("\nquieres subir el documento de esta evidencia? (s/n): ")

            if subir.lower() != "s":
                print("\nOK, no se subio nada")
                return

            print("\ntip: puedes arrastrar el archivo a la terminal para pegar su ruta")
            ruta = input("ruta del documento en tu computador: ").strip().strip('"').strip("'")

            if not os.path.isfile(ruta):
                print("\nese archivo no existe, revisa la ruta")
                return

            extension = os.path.splitext(ruta)[1].lower()

            if extension not in EXTENSIONES:
                print(f"\nese tipo de archivo no se permite, usa: {', '.join(EXTENSIONES)}")
                return

            if os.path.getsize(ruta) > TAMANO_MAXIMO:
                print("\nel archivo no puede pesar mas de 20 MB")
                return

            nombre_original = os.path.basename(ruta)

            # copiar el archivo a la carpeta evidencias del proyecto
            os.makedirs(RUTA_EVIDENCIAS, exist_ok=True)
            marca = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
            nombre_guardado = f"aut{auto.id}_{evidencia[1]}_{marca}{extension}"
            destino = os.path.join(RUTA_EVIDENCIAS, nombre_guardado)

            try:
                shutil.copy2(ruta, destino)
            except Exception as e:
                print("\nno se pudo copiar el archivo")
                return

            resultado = auto.guardar_evidencia(evidencia[0], usuario[0], nombre_original, f"evidencias/{nombre_guardado}")

            if resultado[0] >= 1:
                print(f"\nperfecto {usuario[1]}, quedo subido el documento de la evidencia {evidencia[1]}")
                print(f"se guardo como: evidencias/{nombre_guardado}")
            else:
                os.remove(destino)
                print("\nno se pudo subir el documento")
                return

        # paso 8: con el documento subido aparece la opcion de asignar evaluador
        print("\n   [1] Asignar evaluador")
        print("   [0] Volver al menu")

        opcion = input("   Opcion >> ")

        if opcion == "1":
            print("\n(pendiente) asignar evaluador")