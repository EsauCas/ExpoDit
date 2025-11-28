class Usuario:
    def __init__(self, id_usuario=None, email="", password_hash="", nombre="", 
                 apellido="", rol="educador", fecha_registro=None, activo=True):
        self.id_usuario = id_usuario
        self.email = email
        self.password_hash = password_hash
        self.nombre = nombre
        self.apellido = apellido
        self.rol = rol
        self.fecha_registro = fecha_registro
        self.activo = activo
    
    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.email}) - {self.rol}"
    
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"