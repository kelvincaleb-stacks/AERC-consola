import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class programa:

    def __init__(self, codigo="", nombre="", area_id=0):
        self.codigo = codigo
        self.nombre = nombre
        self.area_id = area_id

    def listar(self, filtro=""):
        sql = """SELECT p.id_programa, p.codigo_programa, p.nombre_programa, a.nombre_area
                 FROM programa p
                 INNER JOIN area a ON p.id_areaFK = a.id_area
                 WHERE p.nombre_programa LIKE %s
                 ORDER BY p.nombre_programa"""

        cursor.execute(sql, (f"%{filtro}%",))
        result = cursor.fetchall()

        return result