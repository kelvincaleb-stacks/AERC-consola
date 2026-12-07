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
        sql = """SELECT id_registro_calificado, codigo_registro, fecha_vencimiento_registro
                 FROM registro_calificado
                 WHERE id_registro_calificado = %s AND id_programaFK = %s"""

        cursor.execute(sql, (id_registro, id_programa))
        result = cursor.fetchone()

        return result

    def listar_por_registro(self):
        # solo las de seguimiento: la 1 y la 2
        sql = """SELECT id_autoevaluacion, numero_autoevaluacion, estado_autoevaluacion
                 FROM autoevaluacion
                 WHERE id_registro_calificadoFK = %s AND numero_autoevaluacion IN (1, 2)
                 ORDER BY numero_autoevaluacion"""

        cursor.execute(sql, (self.registro_id,))
        result = cursor.fetchall()

        return result

    def buscar_renovacion(self):
        # la autoevaluacion de renovacion es la numero 3
        sql = """SELECT id_autoevaluacion, numero_autoevaluacion, estado_autoevaluacion
                 FROM autoevaluacion
                 WHERE id_registro_calificadoFK = %s AND numero_autoevaluacion = 3"""

        cursor.execute(sql, (self.registro_id,))
        result = cursor.fetchone()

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

    def listar_condiciones(self, solo_renovacion=False):
        sql = "SELECT id_condicion, nombre_condicion, peso_condicion FROM condicion"

        if solo_renovacion:
            sql += " WHERE aplica_renovacion = 1"

        sql += " ORDER BY id_condicion"

        cursor.execute(sql)
        result = cursor.fetchall()

        return result

    def buscar_condicion(self, id_condicion, solo_renovacion=False):
        sql = "SELECT id_condicion, nombre_condicion FROM condicion WHERE id_condicion = %s"

        if solo_renovacion:
            sql += " AND aplica_renovacion = 1"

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

    def buscar_id_evidencia(self, id_item):
        sql = """SELECT id_evidencia
                 FROM evidencia
                 WHERE id_autoevaluacionFK = %s AND id_itemFK = %s
                 ORDER BY id_evidencia DESC
                 LIMIT 1"""

        cursor.execute(sql, (self.id, id_item))
        result = cursor.fetchone()

        return result

    def listar_cargos_evidencia(self, id_item):
        sql = """SELECT c.id_cargo, c.nombre_cargo
                 FROM item_cargo ic
                 INNER JOIN cargo c ON ic.id_cargoFK = c.id_cargo
                 WHERE ic.id_itemFK = %s
                 ORDER BY c.nombre_cargo"""

        cursor.execute(sql, (id_item,))
        result = cursor.fetchall()

        return result

    def listar_evaluadores(self, id_cargo, id_evidencia):
        sql = """SELECT u.id_usuario, u.nombres_usuario, u.apellidos_usuario,
                        (SELECT COUNT(*) FROM asignacion a
                         WHERE a.id_evidenciaFK = %s AND a.id_usuario_evaluadorFK = u.id_usuario) AS asignado
                 FROM usuario_cargo uc
                 INNER JOIN usuario u ON uc.id_usuarioFK = u.id_usuario
                 WHERE uc.id_cargoFK = %s AND u.estado_usuario = 'activo'
                 ORDER BY u.nombres_usuario, u.apellidos_usuario"""

        cursor.execute(sql, (id_evidencia, id_cargo))
        result = cursor.fetchall()

        return result

    def buscar_evaluador(self, id_usuario, id_item):
        # solo sirve si la persona tiene uno de los cargos que pide la evidencia
        sql = """SELECT u.id_usuario, u.nombres_usuario, u.apellidos_usuario
                 FROM usuario u
                 WHERE u.id_usuario = %s
                   AND u.estado_usuario = 'activo'
                   AND EXISTS (SELECT 1
                               FROM usuario_cargo uc
                               INNER JOIN item_cargo ic ON ic.id_cargoFK = uc.id_cargoFK
                               WHERE uc.id_usuarioFK = u.id_usuario AND ic.id_itemFK = %s)"""

        cursor.execute(sql, (id_usuario, id_item))
        result = cursor.fetchone()

        return result

    def contar_asignaciones(self, id_evidencia):
        sql = "SELECT COUNT(*) FROM asignacion WHERE id_evidenciaFK = %s"

        cursor.execute(sql, (id_evidencia,))
        result = cursor.fetchone()

        return result[0]

    def asignar(self, id_evidencia, id_evaluador, id_asigna, maximo):
        # solo inserta si la evidencia todavia no llego al maximo de evaluadores
        sql = """INSERT INTO asignacion
                 (id_evidenciaFK, id_usuario_evaluadorFK, id_usuario_asignaFK)
                 SELECT %s, %s, %s FROM DUAL
                 WHERE (SELECT COUNT(*) FROM asignacion WHERE id_evidenciaFK = %s) < %s"""

        try:
            cursor.execute(sql, (id_evidencia, id_evaluador, id_asigna, id_evidencia, maximo))
            database.commit()
            result = [cursor.rowcount, self]
        except:
            database.rollback()
            result = [0, self]

        return result

    def programa_de_evidencia(self, id_evidencia):
        sql = """SELECT r.id_programaFK
                 FROM evidencia e
                 INNER JOIN autoevaluacion au ON e.id_autoevaluacionFK = au.id_autoevaluacion
                 INNER JOIN registro_calificado r ON au.id_registro_calificadoFK = r.id_registro_calificado
                 WHERE e.id_evidencia = %s"""

        cursor.execute(sql, (id_evidencia,))
        result = cursor.fetchone()

        return result[0]

    def tiene_cargo_de_un_programa(self, id_usuario):
        # cuenta los cargos de la persona que solo pueden evaluar un programa (Instructor, Egresado, Aprendiz)
        sql = """SELECT COUNT(*)
                 FROM usuario_cargo uc
                 INNER JOIN cargo c ON uc.id_cargoFK = c.id_cargo
                 WHERE uc.id_usuarioFK = %s AND c.un_solo_programa = 1"""

        cursor.execute(sql, (id_usuario,))
        result = cursor.fetchone()

        return result[0]

    def programas_del_evaluador(self, id_usuario):
        sql = """SELECT DISTINCT r.id_programaFK
                 FROM asignacion a
                 INNER JOIN evidencia e ON a.id_evidenciaFK = e.id_evidencia
                 INNER JOIN autoevaluacion au ON e.id_autoevaluacionFK = au.id_autoevaluacion
                 INNER JOIN registro_calificado r ON au.id_registro_calificadoFK = r.id_registro_calificado
                 WHERE a.id_usuario_evaluadorFK = %s"""

        cursor.execute(sql, (id_usuario,))
        result = cursor.fetchall()

        return result