class Categoria:
    def __init__(self, id_categoria=None, nombre="", descripcion="", padre_id=None):
        self.id_categoria = id_categoria
        self.nombre = nombre
        self.descripcion = descripcion
        self.padre_id = padre_id
    
    def __str__(self):
        return self.nombre