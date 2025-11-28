import tkinter as tk
from tkinter import ttk, messagebox
from dao.recursos_dao import RecursoDAO
from dao.categoria_dao import CategoriaDAO
from models.recurso import Recurso

class RecursosWindow:
    def __init__(self, usuario):
        self.usuario = usuario
        self.recurso_dao = RecursoDAO()
        self.categoria_dao = CategoriaDAO()
        
        self.window = tk.Toplevel()
        self.window.title("Gestión de Recursos Educativos")
        self.window.geometry("1200x800")
        
        self.create_widgets()
        self.cargar_recursos()
        self.cargar_categorias()
    
    def create_widgets(self):
        # Frame de búsqueda
        search_frame = tk.LabelFrame(self.window, text="Búsqueda de Recursos", padx=10, pady=10)
        search_frame.pack(fill='x', padx=10, pady=5)
        
        tk.Label(search_frame, text="Término:").grid(row=0, column=0, padx=5)
        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.grid(row=0, column=1, padx=5)
        
        tk.Label(search_frame, text="Categoría:").grid(row=0, column=2, padx=5)
        self.categoria_combo = ttk.Combobox(search_frame, state="readonly", width=20)
        self.categoria_combo.grid(row=0, column=3, padx=5)
        
        search_btn = tk.Button(search_frame, text="Buscar", command=self.buscar_recursos)
        search_btn.grid(row=0, column=4, padx=5)
        
        add_btn = tk.Button(search_frame, text="Agregar Recurso", 
                          command=self.agregar_recurso, bg='#4CAF50', fg='white')
        add_btn.grid(row=0, column=5, padx=5)
        
        # Treeview para recursos
        tree_frame = tk.Frame(self.window)
        tree_frame.pack(expand=True, fill='both', padx=10, pady=5)
        
        columns = ('Título', 'Categoría', 'Usuario', 'Rating', 'Estado', 'Fecha')
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='headings')
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        
        self.tree.column('Título', width=250)
        self.tree.column('Usuario', width=150)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(expand=True, fill='both')
        
        # Bind double click
        self.tree.bind('<Double-1>', self.on_item_double_click)
    
    def cargar_categorias(self):
        categorias = self.categoria_dao.obtener_todas_categorias()
        self.categoria_combo['values'] = ["Todas"] + [cat.nombre for cat in categorias]
        self.categoria_combo.set("Todas")
    
    def cargar_recursos(self, termino="", id_categoria=None):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        recursos = self.recurso_dao.buscar_recursos(termino, id_categoria)
        
        for recurso in recursos:
            self.tree.insert('', 'end', values=(
                recurso.titulo,
                recurso.nombre_categoria,
                recurso.nombre_usuario,
                f"{recurso.promedio_rating:.2f}",
                recurso.estado,
                recurso.fecha_subida.strftime('%d/%m/%Y') if recurso.fecha_subida else ''
            ), tags=(recurso.id_recurso,))
    
    def buscar_recursos(self):
        termino = self.search_entry.get()
        categoria_nombre = self.categoria_combo.get()
        
        id_categoria = None
        if categoria_nombre and categoria_nombre != "Todas":
            categorias = self.categoria_dao.obtener_todas_categorias()
            for cat in categorias:
                if cat.nombre == categoria_nombre:
                    id_categoria = cat.id_categoria
                    break
        
        self.cargar_recursos(termino, id_categoria)
    
    def agregar_recurso(self):
        add_window = tk.Toplevel(self.window)
        add_window.title("Agregar Nuevo Recurso")
        add_window.geometry("500x400")
        
        tk.Label(add_window, text="Título:").pack(pady=5)
        titulo_entry = tk.Entry(add_window, width=50)
        titulo_entry.pack(pady=5)
        
        tk.Label(add_window, text="Descripción:").pack(pady=5)
        descripcion_text = tk.Text(add_window, width=50, height=5)
        descripcion_text.pack(pady=5)
        
        tk.Label(add_window, text="URL del Archivo:").pack(pady=5)
        archivo_entry = tk.Entry(add_window, width=50)
        archivo_entry.pack(pady=5)
        
        tk.Label(add_window, text="Categoría:").pack(pady=5)
        categoria_combo = ttk.Combobox(add_window, state="readonly", width=47)
        categorias = self.categoria_dao.obtener_todas_categorias()
        categoria_combo['values'] = [cat.nombre for cat in categorias]
        if categorias:
            categoria_combo.set(categorias[0].nombre)
        categoria_combo.pack(pady=5)
        
        def guardar_recurso():
            titulo = titulo_entry.get()
            descripcion = descripcion_text.get("1.0", tk.END).strip()
            archivo_url = archivo_entry.get()
            categoria_nombre = categoria_combo.get()
            
            if not all([titulo, descripcion, archivo_url, categoria_nombre]):
                messagebox.showerror("Error", "Todos los campos son obligatorios")
                return
            
            # Buscar ID de categoría
            id_categoria = None
            for cat in categorias:
                if cat.nombre == categoria_nombre:
                    id_categoria = cat.id_categoria
                    break
            
            recurso = Recurso(
                titulo=titulo,
                descripcion=descripcion,
                archivo_url=archivo_url,
                id_usuario=self.usuario.id_usuario,
                id_categoria=id_categoria
            )
            
            if self.recurso_dao.crear_recurso(recurso):
                messagebox.showinfo("Éxito", "Recurso agregado correctamente")
                add_window.destroy()
                self.buscar_recursos()
            else:
                messagebox.showerror("Error", "Error al agregar recurso")
        
        tk.Button(add_window, text="Guardar", command=guardar_recurso, 
                 bg='#4CAF50', fg='white').pack(pady=20)
    
    def on_item_double_click(self, event):
        item = self.tree.selection()[0]
        item_values = self.tree.item(item, 'values')
        item_id = self.tree.item(item, 'tags')[0]
        
        # Mostrar detalles del recurso
        self.mostrar_detalles_recurso(item_id)
    
    def mostrar_detalles_recurso(self, id_recurso):
        # Implementar ventana de detalles
        messagebox.showinfo("Detalles", f"Mostrando detalles del recurso ID: {id_recurso}")

