import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class registro:

    def __init__(self, programa_id=0, centro_id=0, codigo="", modalidad="", fecha="", documento=""):
        self.programa_id = programa_id
        self.centro_id = centro_id
        self.codigo = codigo
        self.modalidad = modalidad
        self.fecha = fecha
        self.documento = documento

    def listar_programas(self, filtro=""):
        sql = """SELECT p.id_programa, p.codigo_programa, p.nombre_programa, a.nombre_area
                 FROM programa p
                 INNER JOIN area a ON p.id_areaFK = a.id_area
                 WHERE p.nombre_programa LIKE %s
                 ORDER BY p.nombre_programa"""

        cursor.execute(sql, (f"%{filtro}%",))
        result = cursor.fetchall()

        return result

    def listar_centros(self, filtro=""):
        sql = """SELECT c.id_centro_formacion, c.codigo_centro_formacion,
                        c.nombre_centro_formacion, m.nombre_municipio
                 FROM centro_formacion c
                 INNER JOIN municipio m ON c.id_municipioFK = m.id_municipio
                 WHERE c.nombre_centro_formacion LIKE %s OR m.nombre_municipio LIKE %s
                 ORDER BY c.nombre_centro_formacion"""

        cursor.execute(sql, (f"%{filtro}%", f"%{filtro}%"))
        result = cursor.fetchall()

        return result

    def buscar_programa(self, id_programa):
        sql = "SELECT id_programa, codigo_programa, nombre_programa FROM programa WHERE id_programa = %s"

        cursor.execute(sql, (id_programa,))
        result = cursor.fetchone()

        return result

    def buscar_centro(self, id_centro):
        sql = """SELECT c.id_centro_formacion, c.codigo_centro_formacion,
                        c.nombre_centro_formacion, m.nombre_municipio
                 FROM centro_formacion c
                 INNER JOIN municipio m ON c.id_municipioFK = m.id_municipio
                 WHERE c.id_centro_formacion = %s"""

        cursor.execute(sql, (id_centro,))
        result = cursor.fetchone()

        return result