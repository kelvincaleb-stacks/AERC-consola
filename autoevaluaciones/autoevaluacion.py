import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class autoevaluacion:

    def __init__(self, registro_id=0, numero=0):
        self.id = 0
        self.registro_id = registro_id
        self.numero = numero

    def listar_registros(self, id_programa):
        sql = """SELECT r.id_registro_calificado, r.codigo_registro,
                        r.fecha_vencimiento_registro, c.nombre_centro_formacion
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

    def listar_por_registro(self):
        sql = """SELECT id_autoevaluacion, numero_autoevaluacion, estado_autoevaluacion
                 FROM autoevaluacion
                 WHERE id_registro_calificadoFK = %s
                 ORDER BY numero_autoevaluacion"""

        cursor.execute(sql, (self.registro_id,))
        result = cursor.fetchall()

        return result

    def guardar(self):
        sql = """INSERT INTO autoevaluacion
                 (id_registro_calificadoFK, numero_autoevaluacion, fecha_inicio_autoevaluacion)
                 VALUES(%s, %s, CURDATE())"""

        try:
            cursor.execute(sql, (self.registro_id, self.numero))
            database.commit()
            self.id = cursor.lastrowid
            result = [cursor.rowcount, self]
        except:
            database.rollback()
            result = [0, self]

        return result

    def listar_condiciones(self):
        sql = "SELECT id_condicion, nombre_condicion, peso_condicion FROM condicion ORDER BY id_condicion"

        cursor.execute(sql)
        result = cursor.fetchall()

        return result

    def buscar_condicion(self, id_condicion):
        sql = "SELECT id_condicion, nombre_condicion FROM condicion WHERE id_condicion = %s"

        cursor.execute(sql, (id_condicion,))
        result = cursor.fetchone()

        return result

    def listar_evidencias(self, id_condicion):
        sql = """SELECT i.id_item, i.codigo_item, i.descripcion_item,
                        (SELECT COUNT(*) FROM evidencia e
                         WHERE e.id_itemFK = i.id_item AND e.id_autoevaluacionFK = %s) AS subidas
                 FROM item i
                 WHERE i.id_condicionFK = %s
                 ORDER BY i.id_item"""

        cursor.execute(sql, (self.id, id_condicion))
        result = cursor.fetchall()

        return result

    def buscar_evidencia(self, codigo, id_condicion):
        sql = """SELECT id_item, codigo_item, descripcion_item
                 FROM item
                 WHERE codigo_item = %s AND id_condicionFK = %s"""

        cursor.execute(sql, (codigo, id_condicion))
        result = cursor.fetchone()

        return result

    def buscar_subida(self, id_item):
        sql = """SELECT nombre_evidencia, enlace_evidencia, fecha_carga_evidencia
                 FROM evidencia
                 WHERE id_autoevaluacionFK = %s AND id_itemFK = %s
                 ORDER BY id_evidencia DESC
                 LIMIT 1"""

        cursor.execute(sql, (self.id, id_item))
        result = cursor.fetchone()

        return result
        def guardar_evidencia(self, id_item, id_usuario, nombre, enlace):
            sql = """INSERT INTO evidencia
                 (id_autoevaluacionFK, id_itemFK, id_usuarioFK, nombre_evidencia, enlace_evidencia)
                 VALUES(%s, %s, %s, %s, %s)"""

            try:
                cursor.execute(sql, (self.id, id_item, id_usuario, nombre, enlace))
                database.commit()
                result = [cursor.rowcount, self]
            except:
                database.rollback()
                result = [0, self]

            return result