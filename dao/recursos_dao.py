import mariadb
from database.connection import DatabaseConnection
from models.recurso import Recurso

class RecursoDAO:
    def __init__(self):
        self.conn = DatabaseConnection.get_connection()
    
    def crear_recurso(self, recurso):
        sql = """INSERT INTO RECURSOS (titulo, descripcion, archivo_url, id_usuario, id_categoria) 
                 VALUES (?, ?, ?, ?, ?)"""
        
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql, (recurso.titulo, recurso.descripcion, recurso.archivo_url,
                               recurso.id_usuario, recurso.id_categoria))
            self.conn.commit()
            recurso.id_recurso = cursor.lastrowid
            return True
        except mariadb.Error as e:
            print(f"Error al crear recurso: {e}")
            return False
    
    def buscar_recursos(self, termino="", id_categoria=None, estado="aprobado"):
        recursos = []
        sql = """SELECT r.*, u.nombre, u.apellido, c.nombre as categoria_nombre 
                 FROM RECURSOS r 
                 JOIN USUARIOS u ON r.id_usuario = u.id_usuario 
                 JOIN CATEGORIAS c ON r.id_categoria = c.id_categoria 
                 WHERE r.estado = ?"""
        
        params = [estado]
        
        if termino:
            sql += " AND (r.titulo LIKE ? OR r.descripcion LIKE ?)"
            params.extend([f"%{termino}%", f"%{termino}%"])
        
        if id_categoria:
            sql += " AND r.id_categoria = ?"
            params.append(id_categoria)
        
        sql += " ORDER BY r.promedio_rating DESC, r.fecha_subida DESC"
        
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql, params)
            results = cursor.fetchall()
            
            for result in results:
                recurso = Recurso(
                    id_recurso=result[0],
                    titulo=result[1],
                    descripcion=result[2],
                    archivo_url=result[3],
                    fecha_subida=result[4],
                    id_usuario=result[5],
                    id_categoria=result[6],
                    estado=result[7],
                    promedio_rating=float(result[8]) if result[8] else 0.0,
                    nombre_usuario=f"{result[9]} {result[10]}",
                    nombre_categoria=result[11]
                )
                recursos.append(recurso)
            
            return recursos
        except mariadb.Error as e:
            print(f"Error al buscar recursos: {e}")
            return []
    
    def registrar_descarga(self, id_usuario, id_recurso):
        sql = "INSERT INTO DESCARGAS (id_usuario, id_recurso) VALUES (?, ?)"
        
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql, (id_usuario, id_recurso))
            self.conn.commit()
            return True
        except mariadb.Error as e:
            print(f"Error al registrar descarga: {e}")
            return False