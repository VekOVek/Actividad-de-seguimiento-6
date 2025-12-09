import tkinter as tk
from tkinter import messagebox
from Hotel import Hotel
from VentanaHabitaciones import VentanaHabitaciones
from VentanaSalida import VentanaSalida


class VentanaPrincipal(tk.Tk):
    """Ventana principal de la aplicación de gestión de hotel."""
    
    def __init__(self):
        """Constructor de la ventana principal."""
        super().__init__()
        
        # Instanciar Hotel una única vez (singleton implícito)
        self.hotel = Hotel()
        
        self.title("Sistema de Gestión de Hotel")
        self.geometry("500x400")
        self.resizable(False, False)
        
        # Centrar ventana
        self.center_window()
        
        self.crear_menu()
        self.crear_widgets()
    
    def center_window(self):
        """Centra la ventana en la pantalla."""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def crear_menu(self):
        """Crea el menú superior de la aplicación."""
        menubar = tk.Menu(self)
        self.config(menu=menubar)
        
        # Menú Archivo
        menu_archivo = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=menu_archivo)
        menu_archivo.add_command(label="Consultar habitaciones", command=self.abrir_ventana_habitaciones)
        menu_archivo.add_command(label="Salida huéspedes", command=self.abrir_ventana_salida)
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Salir", command=self.quit)
    
    def crear_widgets(self):
        """Crea los widgets principales de la ventana."""
        # Título principal
        titulo = tk.Label(self, text="Sistema de Gestión de Hotel", 
                         font=("Arial", 16, "bold"))
        titulo.pack(pady=30)
        
        # Subtítulo
        subtitulo = tk.Label(self, text="Bienvenido al sistema de gestión", 
                            font=("Arial", 10))
        subtitulo.pack(pady=10)
        
        # Frame para botones principales
        frame_botones = tk.Frame(self)
        frame_botones.pack(pady=40)
        
        # Botón Consultar Habitaciones
        btn_habitaciones = tk.Button(frame_botones, text="Consultar Habitaciones", 
                                    command=self.abrir_ventana_habitaciones,
                                    bg="#2196F3", fg="white", width=25, height=3,
                                    font=("Arial", 10, "bold"))
        btn_habitaciones.pack(pady=10)
        
        # Botón Salida Huéspedes
        btn_salida = tk.Button(frame_botones, text="Salida Huéspedes", 
                              command=self.abrir_ventana_salida,
                              bg="#FF9800", fg="white", width=25, height=3,
                              font=("Arial", 10, "bold"))
        btn_salida.pack(pady=10)
        
        # Información
        info = tk.Label(self, text="Use el menú 'Archivo' o los botones para acceder a las funciones", 
                       font=("Arial", 8), fg="gray")
        info.pack(pady=20)
    
    def abrir_ventana_habitaciones(self):
        """Abre la ventana de consulta de habitaciones."""
        ventana = VentanaHabitaciones(self, self.hotel)
    
    def abrir_ventana_salida(self):
        """Abre la ventana de registro de salida."""
        ventana = VentanaSalida(self, self.hotel)

