import tkinter as tk
from tkinter import messagebox
# ... otros imports ...

class UsuariosWindow:
    def __init__(self, root, usuario_actual, volver_callback=None):
        self.root = root
        self.usuario_actual = usuario_actual
        self.volver_callback = volver_callback
        
        # Configurar la ventana
        self.root.title("Gestión de Usuarios")
        
        # Frame para los botones de navegación
        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=10)
        
        # Botón Volver
        self.btn_volver = tk.Button(
            frame_botones, 
            text="Volver", 
            command=self.volver,
            bg="lightblue"
        )
        self.btn_volver.pack(side=tk.LEFT, padx=5)
        
        # Botón Cerrar Sesión
        self.btn_cerrar_sesion = tk.Button(
            frame_botones, 
            text="Cerrar Sesión", 
            command=self.cerrar_sesion,
            bg="lightcoral"
        )
        self.btn_cerrar_sesion.pack(side=tk.LEFT, padx=5)
        
        # ... resto de tu interfaz de usuarios ...
        
    def volver(self):
        """Vuelve a la ventana anterior"""
        if self.volver_callback:
            self.volver_callback()
        else:
            self.root.destroy()
    
    def cerrar_sesion(self):
        """Cierra la sesión actual y vuelve al login"""
        if messagebox.askyesno("Cerrar Sesión", "¿Estás seguro de que quieres cerrar sesión?"):
            # Guardar información si es necesario
            self.guardar_cambios()
            
            # Cerrar esta ventana
            self.root.destroy()
            
            # Volver a abrir la ventana de login
            self.abrir_login()
    
    def guardar_cambios(self):
        """Guarda cualquier cambio pendiente en la base de datos"""
        # Aquí puedes agregar lógica para guardar cambios si es necesario
        pass
    
    def abrir_login(self):
        """Abre la ventana de login"""
        # Importar aquí para evitar dependencias circulares
        from login_window import LoginWindow
        
        # Crear nueva ventana de login
        new_root = tk.Tk()
        app = LoginWindow(new_root)
        new_root.mainloop()