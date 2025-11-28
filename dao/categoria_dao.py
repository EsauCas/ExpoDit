import mariadb
from database.connection import DatabaseConnection
from models.categoria import Categoria

class CategoriaDAO:
    def __init__(self):
        self.conn = DatabaseConnection.get_connection()
    
    def obtener_todas_categorias(self):
        sql = "SELECT * FROM CATEGORIAS ORDER BY nombre"
        categorias = []
        
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql)
            results = cursor.fetchall()
            
            for result in results:
                categoria = Categoria(
                    id_categoria=result[0],
                    nombre=result[1],
                    descripcion=result[2],
                    padre_id=result[3]
                )
                categorias.append(categoria)
            
            return categorias
        except mariadb.Error as e:
            print(f"Error al obtener categorías: {e}")
            return []