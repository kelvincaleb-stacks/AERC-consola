import hashlib
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class usuario:

    def __init__(self, nombre, apellidos, email, password, documento="", rol=""):
        self.nombre = nombre
        self.apellidos = apellidos
        self.email = email
        self.password = password
        self.documento = documento
        self.rol = rol

    def registrar(self):
        # buscar el id del rol por su nombre
        cursor.execute("SELECT id_rol FROM rol WHERE nombre_rol = %s", (self.rol,))
        fila = cursor.fetchone()

        if fila is None:
            return [0, self]

        # cifrar contraseña
        cifrado = hashlib.sha256()
        cifrado.update(self.password.encode('utf8'))

        sql = """INSERT INTO usuario
                 (id_rolFK, numero_documento_usuario, nombres_usuario,
                  apellidos_usuario, correo_usuario, password_usuario)
                 VALUES(%s, %s, %s, %s, %s, %s)"""
        usuario = (fila[0], self.documento, self.nombre, self.apellidos, self.email, cifrado.hexdigest())

        try:
            cursor.execute(sql, usuario)
            database.commit()
            result = [cursor.rowcount, self]
        except:
            result = [0, self]

        return result

    def identificar(self):
        # consulta para comprobar si existe el usuario (trae tambien el nombre del rol)
        sql = """SELECT u.id_usuario, u.nombres_usuario, u.apellidos_usuario,
                        u.correo_usuario, r.nombre_rol
                 FROM usuario u
                 INNER JOIN rol r ON u.id_rolFK = r.id_rol
                 WHERE u.correo_usuario = %s
                   AND u.password_usuario = %s
                   AND u.estado_usuario = 'activo'"""

        # cifrar contraseña
        cifrado = hashlib.sha256()
        cifrado.update(self.password.encode('utf8'))

        # datos para la consulta
        usuario = (self.email, cifrado.hexdigest())

        cursor.execute(sql, usuario)
        result = cursor.fetchone()

        return result