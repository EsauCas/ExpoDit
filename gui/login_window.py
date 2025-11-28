import tkinter as tk
from main_window import MainWindow
from usuarios_window import UsuariosWindow

class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        
        # ... tu interfaz de login actual ...
        
        # Después del login exitoso:
        # self.abrir_ventana_principal(usuario)
    
    def login_exitoso(self, usuario):
        """Se llama cuando el login es exitoso"""
        # Cerrar ventana de login
        self.root.destroy()
        
        # Abrir ventana principal
        self.abrir_ventana_principal(usuario)
    
    def abrir_ventana_principal(self, usuario):
        """Abre la ventana principal después del login"""
        new_root = tk.Tk()
        app = MainWindow(new_root, usuario)
        new_root.mainloop()