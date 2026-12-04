import calendar
import datetime
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

def sumar_meses(fecha, meses):
    mes = fecha.month - 1 + meses
    anio = fecha.year + mes // 12
    mes = mes % 12 + 1
    dia = min(fecha.day, calendar.monthrange(anio, mes)[1])
    return datetime.date(anio, mes, dia)

class registro:

    def __init__(self, programa_id=0, centro_id=0, codigo="", modalidad="", fecha="", documento=""):
        self.programa_id = programa_id
        self.centro_id = centro_id
        self.codigo = codigo
        self.modalidad = modalidad
        self.fecha = fecha
        self.documento = documento

    def calcular_fechas(self, inicio):
        fin = sumar_meses(inicio, 84)
        renovacion = fin - datetime.timedelta(days=367)
        autoevaluacion1 = sumar_meses(inicio, 30)
        autoevaluacion2 = sumar_meses(inicio, 60)

        return [inicio, fin, renovacion, autoevaluacion1, autoevaluacion2]

    def listar_programas(self, filtro=""):
        sql = """SELECT p.id_programa, p.codigo_programa, p.nombre_programa, a.nombre_area
                 FROM programa p
                 INNER JOIN area a ON p.id_areaFK = a.id_area
                 WHERE p.nombre_programa LIKE %s
                 ORDER BY p.nombre_programa"""

        cursor.execute(sql, (f"%{filtro}%",))
        result = cursor.fetchall()

        return result

    def buscar_programa(self, id_programa):
        sql = "SELECT id_programa, codigo_programa, nombre_programa FROM programa WHERE id_programa = %s"

        cursor.execute(sql, (id_programa,))
        result = cursor.fetchone()

        return result

    def listar_por_programa(self, id_programa):
        sql = """SELECT r.id_registro_calificado, r.codigo_registro, r.modalidad_registro,
                        c.nombre_centro_formacion
                 FROM registro_calificado r
                 INNER JOIN centro_formacion c ON r.id_centro_formacionFK = c.id_centro_formacion
                 WHERE r.id_programaFK = %s
                 ORDER BY r.id_registro_calificado"""

        cursor.execute(sql, (id_programa,))
        result = cursor.fetchall()

        return result

    def buscar_registro(self, id_registro, id_programa):
        sql = """SELECT id_registro_calificado, codigo_registro
                 FROM registro_calificado
                 WHERE id_registro_calificado = %s AND id_programaFK = %s"""

        cursor.execute(sql, (id_registro, id_programa))
        result = cursor.fetchone()

        return result