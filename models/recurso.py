class Recurso:
    def __init__(self, id_recurso=None, titulo="", descripcion="", archivo_url="",
                 fecha_subida=None, id_usuario=None, id_categoria=None,
                 estado="pendiente", promedio_rating=0.0, nombre_usuario="", nombre_categoria=""):
        self.id_recurso = id_recurso
        self.titulo = titulo
        self.descripcion = descripcion
        self.archivo_url = archivo_url
        self.fecha_subida = fecha_subida
        self.id_usuario = id_usuario
        self.id_categoria = id_categoria
        self.estado = estado
        self.promedio_rating = promedio_rating
        self.nombre_usuario = nombre_usuario
        self.nombre_categoria = nombre_categoria
    
    def __str__(self):
        return f"{self.titulo} - {self.nombre_categoria} (Rating: {self.promedio_rating})"