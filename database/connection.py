import mariadb
from .config import DatabaseConfig

class DatabaseConnection:
    _instance = None
    
    @classmethod
    def get_connection(cls):
        if cls._instance is None:
            try:
                cls._instance = mariadb.connect(
                    host=DatabaseConfig.DB_HOST,
                    port=DatabaseConfig.DB_PORT,
                    user=DatabaseConfig.DB_USER,
                    password=DatabaseConfig.DB_PASSWORD,
                    database=DatabaseConfig.DB_NAME
                    # charset fue removido - no es necesario en esta versión
                )
                print("✅ Conexión exitosa a MariaDB")
            except mariadb.Error as e:
                print(f"❌ Error al conectar con MariaDB: {e}")
                # Para debugging, mostramos más información
                print(f"Host: {DatabaseConfig.DB_HOST}")
                print(f"Usuario: {DatabaseConfig.DB_USER}")
                print(f"Base de datos: {DatabaseConfig.DB_NAME}")
                return None
        return cls._instance
    
    @classmethod
    def close_connection(cls):
        if cls._instance:
            cls._instance.close()
            cls._instance = None
            print("🔌 Conexión cerrada")
    
    @classmethod
    def test_connection(cls):
        """Método para probar la conexión"""
        try:
            conn = cls.get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT VERSION()")
                version = cursor.fetchone()
                print(f"✅ Versión de MariaDB: {version[0]}")
                return True
        except mariadb.Error as e:
            print(f"❌ Error en test de conexión: {e}")
            return False