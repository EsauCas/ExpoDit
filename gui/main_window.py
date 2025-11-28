import tkinter as tk
from tkinter import messagebox

class MainWindow:
    def __init__(self, root, usuario_actual):
        self.root = root
        self.usuario_actual = usuario_actual
        
        self.root.title("Sistema Principal")
        
        # Frame para botones de navegación
        frame_nav = tk.Frame(self.root)
        frame_nav.pack(pady=10)
        
        # Botón Volver (si aplica)
        self.btn_volver = tk.Button(
            frame_nav,
            text="Volver",
            command=self.volver,
            bg="lightblue"
        )
        self.btn_volver.pack(side=tk.LEFT, padx=5)
        
        # Botón Cerrar Sesión
        self.btn_cerrar_sesion = tk.Button(
            frame_nav,
            text="Cerrar Sesión",
            command=self.cerrar_sesion,
            bg="lightcoral"
        )
        self.btn_cerrar_sesion.pack(side=tk.LEFT, padx=5)
        
        # ... resto de tu interfaz principal ...
    
    def volver(self):
        """Vuelve a la ventana anterior (si aplica)"""
        # Aquí puedes implementar lógica específica para volver
        self.root.destroy()
    
    def cerrar_sesion(self):
        """Cierra sesión y vuelve al login"""
        if messagebox.askyesno("Cerrar Sesión", "¿Estás seguro de que quieres cerrar sesión?"):
            # Cerrar esta ventana
            self.root.destroy()
            
            # Abrir ventana de login
            self.abrir_login()
    
    def abrir_login(self):
        """Abre la ventana de login"""
        from login_window import LoginWindow
        
        new_root = tk.Tk()
        app = LoginWindow(new_root)
        new_root.mainloop()