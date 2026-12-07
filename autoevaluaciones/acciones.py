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

# cada evidencia solo puede tener 4 evaluadores
MAXIMO_EVALUADORES = 4

class acciones:

    def crear(self, usuario):
        print(f"\nOK {usuario[1]} !! vamos a crear una autoevaluacion...")

        registro = self.elegir_registro()

        if registro is None:
            return

        # usar la autoevaluacion en proceso o crear la que sigue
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

        self.elegir_condicion(auto, usuario, False)

    def renovar(self, usuario):
        print(f"\nOK {usuario[1]} !! vamos a renovar un registro calificado...")

        registro = self.elegir_registro()

        if registro is None:
            return

        # la fecha de renovacion es 367 dias antes de que venza el registro
        fecha_renovacion = registro[2] - datetime.timedelta(days=367)
        print(f"\nfecha de renovacion de este registro: {fecha_renovacion}")

        if datetime.date.today() < fecha_renovacion:
            print("todavia no es tiempo de renovar este registro")
            seguir = input("quieres continuar de todos modos? (s/n): ")

            if seguir.lower() != "s":
                print("\nOK, no se renovo nada")
                return

        # la autoevaluacion de renovacion es la numero 3
        auto = modelo.autoevaluacion(registro[0])
        renovacion = auto.buscar_renovacion()

        if renovacion is not None:
            if renovacion[2] != "en_proceso":
                print("\neste registro ya tiene su autoevaluacion de renovacion cerrada")
                return

            auto.id = renovacion[0]
            auto.numero = renovacion[1]
            print("\nseguimos con la autoevaluacion de renovacion que esta en proceso")
        else:
            auto.numero = 3
            guardar = auto.guardar()

            if guardar[0] >= 1:
                print(f"\nperfecto {usuario[1]}, se creo la autoevaluacion de renovacion con fecha de hoy")
            else:
                print("\nno se pudo crear la autoevaluacion de renovacion")
                return

        self.elegir_condicion(auto, usuario, True)

    def elegir_registro(self):
        reg = modelo_registro.registro()

        # paso 1: elegir el programa
        print("\n--- 1. elige el programa de formacion ---")
        filtro = input("escribe parte del nombre del programa (o enter para ver todos): ")
        programas = reg.listar_programas(filtro)

        if len(programas) == 0:
            print("\nno se encontraron programas con ese nombre")
            return None

        print("\n" + "=" * 100)
        print(f"{'ID':<5}{'CODIGO':<14}{'PROGRAMA':<52}{'AREA'}")
        print("=" * 100)
        for p in programas:
            print(f"{p[0]:<5}{p[1]:<14}{p[2][:50]:<52}{p[3]}")
        print("=" * 100)

        id_programa = input("\ndigita el ID del programa: ")

        if not id_programa.isdigit():
            print("\nel ID debe ser un numero")
            return None

        programa = reg.buscar_programa(id_programa)

        if programa is None:
            print("\nese ID de programa no existe")
            return None

        print(f"\nprograma elegido: {programa[2]} ({programa[1]})")

        # paso 2: elegir el registro calificado ya creado para ese programa
        print("\n--- 2. elige el registro calificado ---")
        auto = modelo.autoevaluacion()
        registros = auto.listar_registros(programa[0])

        if len(registros) == 0:
            print("\neste programa no tiene registros calificados, crealo primero con la opcion 1")
            return None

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
            return None

        registro = auto.buscar_registro(id_registro, programa[0])

        if registro is None:
            print("\nese registro no pertenece a este programa")
            return None

        print(f"\nregistro elegido: {registro[1]}")

        return registro

    def elegir_condicion(self, auto, usuario, solo_renovacion):
        # paso 3: listar las condiciones (en la renovacion solo las que aplican)
        print("\n--- 3. elige la condicion ---")

        if solo_renovacion:
            print("en la renovacion solo aplican estas condiciones:")

        condiciones = auto.listar_condiciones(solo_renovacion)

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

        condicion = auto.buscar_condicion(id_condicion, solo_renovacion)

        if condicion is None:
            if solo_renovacion:
                print("\nesa condicion no existe o no aplica en la renovacion")
            else:
                print("\nesa condicion no existe")
            return

        print(f"\ncondicion elegida: {condicion[1]}")

        # paso 4: listar las evidencias de la condicion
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

        # paso 5: detalle de la evidencia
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

        # paso 6: subir el documento desde el computador si todavia no esta subido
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

                # paso 7: con el documento subido aparece la opcion de asignar evaluador
        print("\n   [1] Asignar evaluador")
        print("   [0] Volver al menu")

        opcion = input("   Opcion >> ")

        if opcion == "1":
            self.asignar_evaluador(auto, evidencia, usuario)

    def evalua_otro_programa(self, auto, id_usuario, id_programa):
        # Instructor, Egresado y Aprendiz solo pueden evaluar un programa de formacion
        if auto.tiene_cargo_de_un_programa(id_usuario) == 0:
            return False

        for otro in auto.programas_del_evaluador(id_usuario):
            if otro[0] != id_programa:
                return True

        return False

    def asignar_evaluador(self, auto, evidencia, usuario):
        id_evidencia = auto.buscar_id_evidencia(evidencia[0])

        if id_evidencia is None:
            print("\nprimero hay que subir el documento de la evidencia")
            return

        id_programa = auto.programa_de_evidencia(id_evidencia[0])
        cargos = auto.listar_cargos_evidencia(evidencia[0])

        while True:
            asignados = auto.contar_asignaciones(id_evidencia[0])

            if asignados >= MAXIMO_EVALUADORES:
                print(f"\nla evidencia {evidencia[1]} ya tiene sus {MAXIMO_EVALUADORES} evaluadores asignados, no se pueden asignar mas")
                print("volviendo al menu principal...")
                return

            print(f"\n--- 5. asignar evaluador a la evidencia {evidencia[1]} ---")
            print(f"evaluadores asignados: {asignados} de {MAXIMO_EVALUADORES}")
            print("cargos que la evaluan:")

            for cargo in cargos:
                evaluadores = auto.listar_evaluadores(cargo[0], id_evidencia[0])

                print(f"\n[{cargo[1]}]")

                if len(evaluadores) == 0:
                    print("   (no hay personas registradas con este cargo)")
                    continue

                for e in evaluadores:
                    if e[3] > 0:
                        estado = "ASIGNADO"
                    elif self.evalua_otro_programa(auto, e[0], id_programa):
                        estado = "no disponible (ya evalua otro programa)"
                    else:
                        estado = "disponible"

                    print(f"   {e[0]:<6}{e[1] + ' ' + e[2]:<50}{estado}")

            id_evaluador = input("\ndigita el ID del evaluador a asignar (0 para terminar): ").strip()

            if id_evaluador == "0":
                return

            if not id_evaluador.isdigit():
                print("\nel ID debe ser un numero")
                continue

            persona = auto.buscar_evaluador(id_evaluador, evidencia[0])

            if persona is None:
                print("\nese ID no es de un evaluador de esta evidencia")
                continue

            if self.evalua_otro_programa(auto, persona[0], id_programa):
                print("\nesa persona tiene un cargo que solo puede evaluar un programa de formacion y ya evalua otro")
                continue

            resultado = auto.asignar(id_evidencia[0], persona[0], usuario[0], MAXIMO_EVALUADORES)

            if resultado[0] >= 1:
                print(f"\nperfecto {usuario[1]}, {persona[1]} {persona[2]} quedo asignado(a) a la evidencia {evidencia[1]}")
            else:
                print("\nno se pudo asignar (puede que ya estuviera asignado)")