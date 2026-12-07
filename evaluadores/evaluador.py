import hashlib
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class evaluador:

    def __init__(self, nombre="", apellidos="", email="", password="", documento="", cargo_id=0):
        self.nombre = nombre
        self.apellidos = apellidos
        self.email = email
        self.password = password
        self.documento = documento
        self.cargo_id = cargo_id

    def cifrar(self, texto):
        cifrado = hashlib.sha256()
        cifrado.update(texto.encode('utf8'))

        return cifrado.hexdigest()

    def buscar_por_documento(self, documento):
        sql = """SELECT u.id_usuario, u.nombres_usuario, u.correo_usuario, r.nombre_rol, u.clave_definida_fecha
                 FROM usuario u
                 INNER JOIN rol r ON u.id_rolFK = r.id_rol
                 WHERE u.numero_documento_usuario = %s"""

        cursor.execute(sql, (documento,))
        result = cursor.fetchone()

        return result

    def existe_correo(self, correo):
        cursor.execute("SELECT id_usuario FROM usuario WHERE correo_usuario = %s", (correo,))

        return cursor.fetchone() is not None

    def listar_cargos(self):
        cursor.execute("SELECT id_cargo, nombre_cargo FROM cargo ORDER BY id_cargo")
        result = cursor.fetchall()

        return result

    def activar(self, id_usuario, password):
        # solo se activa si todavia no tiene clave definida
        sql = """UPDATE usuario
                 SET password_usuario = %s, clave_definida_fecha = NOW()
                 WHERE id_usuario = %s AND clave_definida_fecha IS NULL"""

        try:
            cursor.execute(sql, (self.cifrar(password), id_usuario))
            database.commit()
            result = cursor.rowcount
        except:
            database.rollback()
            result = 0

        return result

    def registrar(self):
        cursor.execute("SELECT id_rol FROM rol WHERE nombre_rol = 'Evaluador'")
        rol = cursor.fetchone()

        if rol is None:
            return [0, self]

        sql = """INSERT INTO usuario
                 (id_rolFK, id_cargoFK, numero_documento_usuario, nombres_usuario,
                  apellidos_usuario, correo_usuario, password_usuario, clave_definida_fecha)
                 VALUES(%s, %s, %s, %s, %s, %s, %s, NOW())"""
        datos = (rol[0], self.cargo_id, self.documento, self.nombre, self.apellidos,
                 self.email, self.cifrar(self.password))

        try:
            database.start_transaction()
            cursor.execute(sql, datos)
            id_usuario = cursor.lastrowid
            cursor.execute("INSERT INTO usuario_cargo (id_usuarioFK, id_cargoFK) VALUES (%s, %s)", (id_usuario, self.cargo_id))
            database.commit()
            result = [1, self]
        except:
            database.rollback()
            result = [0, self]

        return result

    def cargos_de(self, id_usuario):
        sql = """SELECT c.nombre_cargo, c.un_solo_programa
                 FROM usuario_cargo uc
                 INNER JOIN cargo c ON uc.id_cargoFK = c.id_cargo
                 WHERE uc.id_usuarioFK = %s
                 ORDER BY c.nombre_cargo"""

        cursor.execute(sql, (id_usuario,))
        result = cursor.fetchall()

        return result

    def datos_de(self, id_usuario):
        sql = """SELECT numero_documento_usuario, nombres_usuario, apellidos_usuario, correo_usuario
                 FROM usuario WHERE id_usuario = %s"""

        cursor.execute(sql, (id_usuario,))
        result = cursor.fetchone()

        return result

    def listar_asignaciones(self, id_usuario):
        sql = """SELECT a.id_asignacion, p.nombre_programa, r.codigo_registro, au.numero_autoevaluacion,
                        i.codigo_item,
                        (SELECT COUNT(*) FROM calificacion k WHERE k.id_asignacionFK = a.id_asignacion) AS calificada
                 FROM asignacion a
                 INNER JOIN evidencia e ON a.id_evidenciaFK = e.id_evidencia
                 INNER JOIN item i ON e.id_itemFK = i.id_item
                 INNER JOIN autoevaluacion au ON e.id_autoevaluacionFK = au.id_autoevaluacion
                 INNER JOIN registro_calificado r ON au.id_registro_calificadoFK = r.id_registro_calificado
                 INNER JOIN programa p ON r.id_programaFK = p.id_programa
                 WHERE a.id_usuario_evaluadorFK = %s
                 ORDER BY p.nombre_programa, r.id_registro_calificado, au.numero_autoevaluacion, i.id_item"""

        cursor.execute(sql, (id_usuario,))
        result = cursor.fetchall()

        return result

    def detalle_asignacion(self, id_asignacion, id_usuario):
        sql = """SELECT p.nombre_programa, r.codigo_registro, au.numero_autoevaluacion,
                        co.nombre_condicion, i.codigo_item, i.descripcion_item,
                        e.nombre_evidencia, e.enlace_evidencia,
                        a.fecha_asignacion, u.nombres_usuario, u.apellidos_usuario
                 FROM asignacion a
                 INNER JOIN evidencia e ON a.id_evidenciaFK = e.id_evidencia
                 INNER JOIN item i ON e.id_itemFK = i.id_item
                 INNER JOIN condicion co ON i.id_condicionFK = co.id_condicion
                 INNER JOIN autoevaluacion au ON e.id_autoevaluacionFK = au.id_autoevaluacion
                 INNER JOIN registro_calificado r ON au.id_registro_calificadoFK = r.id_registro_calificado
                 INNER JOIN programa p ON r.id_programaFK = p.id_programa
                 INNER JOIN usuario u ON a.id_usuario_asignaFK = u.id_usuario
                 WHERE a.id_asignacion = %s AND a.id_usuario_evaluadorFK = %s"""

        cursor.execute(sql, (id_asignacion, id_usuario))
        result = cursor.fetchone()

        return result