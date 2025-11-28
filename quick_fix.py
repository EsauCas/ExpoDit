import mariadb

def test_connection():
    """Probar diferentes configuraciones de conexión"""
    configs = [
        {"user": "root", "password": ""},  # Sin contraseña
        {"user": "root", "password": None},  # Password None
    ]
    
    for config in configs:
        try:
            print(f"🔍 Probando: usuario={config['user']}, password={config['password']}")
            conn = mariadb.connect(
                host="localhost",
                user=config["user"],
                password=config["password"]
            )
            print("✅ Conexión exitosa!")
            
            # Crear base de datos si no existe
            cursor = conn.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS edushare_db")
            print("✅ Base de datos verificada/creada")
            
            conn.close()
            return True
            
        except mariadb.Error as e:
            print(f"❌ Error: {e}")
    
    return False

def create_tables():
    """Crear las tablas necesarias"""
    try:
        conn = mariadb.connect(
            host="localhost",
            user="root",
            password=""
        )
        cursor = conn.cursor()
        cursor.execute("USE edushare_db")
        
        # Tablas básicas
        tables_sql = [
            """
            CREATE TABLE IF NOT EXISTS USUARIOS(
                id_usuario INT PRIMARY KEY AUTO_INCREMENT,
                email VARCHAR(255) UNIQUE NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                nombre VARCHAR(100) NOT NULL,
                apellido VARCHAR(100) NOT NULL,
                rol ENUM('admin', 'moderador', 'educador', 'visitante') NOT NULL DEFAULT 'educador',
                fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
                activo BOOLEAN DEFAULT TRUE
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS CATEGORIAS(
                id_categoria INT PRIMARY KEY AUTO_INCREMENT,
                nombre VARCHAR(100) NOT NULL,
                descripcion TEXT,
                padre_id INT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS RECURSOS(
                id_recurso INT PRIMARY KEY AUTO_INCREMENT,
                titulo VARCHAR(255) NOT NULL,
                descripcion TEXT,
                archivo_url VARCHAR(500) NOT NULL,
                fecha_subida DATETIME DEFAULT CURRENT_TIMESTAMP,
                id_usuario INT NOT NULL,
                id_categoria INT NOT NULL,
                estado ENUM('pendiente', 'aprobado', 'rechazado') DEFAULT 'pendiente',
                promedio_rating DECIMAL(3,2) DEFAULT 0.00
            )
            """
        ]
        
        for sql in tables_sql:
            cursor.execute(sql)
            print("✅ Tabla creada")
        
        # Insertar usuario admin
        cursor.execute("""
            INSERT IGNORE INTO USUARIOS (email, password_hash, nombre, apellido, rol) 
            VALUES ('admin@edushare.com', '8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918', 'Admin', 'Sistema', 'admin')
        """)
        
        # Insertar categorías
        categorias = [
            ('Matemáticas', 'Recursos de matemáticas'),
            ('Ciencias', 'Recursos de ciencias naturales'),
            ('Literatura', 'Recursos de literatura y lengua')
        ]
        
        for nombre, desc in categorias:
            cursor.execute("INSERT IGNORE INTO CATEGORIAS (nombre, descripcion) VALUES (?, ?)", (nombre, desc))
        
        conn.commit()
        conn.close()
        print(" Base de datos configurada exitosamente!")
        return True
        
    except mariadb.Error as e:
        print(f" Error creando tablas: {e}")
        return False

if __name__ == "__main__":
    print(" Configurando conexión a MariaDB...")
    if test_connection():
        print(" Creando tablas...")
        create_tables()
    else:
        print(" ¿Tienes MariaDB instalado y corriendo?")