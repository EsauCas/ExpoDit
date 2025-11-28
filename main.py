import tkinter as tk
from gui.login_window import LoginWindow
from gui.main_window import MainWindow

class EduShareApp:
    def __init__(self):
        self.root = tk.Tk()
        self.current_user = None
    
    def on_login_success(self, usuario):
        self.current_user = usuario
        main_window = MainWindow(usuario)
        main_window.run()
    
    def run(self):
        login_window = LoginWindow(self.root, self.on_login_success)
        self.root.mainloop()

if __name__ == "__main__":
    app = EduShareApp()
    app.run()