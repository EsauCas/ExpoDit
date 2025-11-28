import mariadb
from database.connection import DatabaseConnection
from models.usuario import Usuario
import hashlib

class UsuarioDAO:
    def __init__(self):
        self.conn = DatabaseConnection.get_connection()
    
    def _hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def crear_usuario(self, usuario, password):
        sql = """INSERT INTO USUARIOS (email, password_hash, nombre, apellido, rol) 
                 VALUES (?, ?, ?, ?, ?)"""
        
        try:
            cursor = self.conn.cursor()
            password_hash = self._hash_password(password)
            cursor.execute(sql, (usuario.email, password_hash, usuario.nombre, 
                               usuario.apellido, usuario.rol))
            self.conn.commit()
            usuario.id_usuario = cursor.lastrowid
            return True
        except mariadb.Error as e:
            print(f"Error al crear usuario: {e}")
            return False
    
    def autenticar_usuario(self, email, password):
        sql = "SELECT * FROM USUARIOS WHERE email = ? AND activo = TRUE"
        
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql, (email,))
            result = cursor.fetchone()
            
            if result:
                password_hash = self._hash_password(password)
                if result[2] == password_hash:  # password_hash está en índice 2
                    usuario = Usuario(
                        id_usuario=result[0],
                        email=result[1],
                        password_hash=result[2],
                        nombre=result[3],
                        apellido=result[4],
                        rol=result[5],
                        fecha_registro=result[6],
                        activo=result[7]
                    )
                    return usuario
            return None
        except mariadb.Error as e:
            print(f"Error en autenticación: {e}")
            return None
    
    def obtener_todos_usuarios(self):
        sql = "SELECT * FROM USUARIOS WHERE activo = TRUE ORDER BY fecha_registro DESC"
        usuarios = []
        
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql)
            results = cursor.fetchall()
            
            for result in results:
                usuario = Usuario(
                    id_usuario=result[0],
                    email=result[1],
                    password_hash=result[2],
                    nombre=result[3],
                    apellido=result[4],
                    rol=result[5],
                    fecha_registro=result[6],
                    activo=result[7]
                )
                usuarios.append(usuario)
            
            return usuarios
        except mariadb.Error as e:
            print(f"Error al obtener usuarios: {e}")
            return []