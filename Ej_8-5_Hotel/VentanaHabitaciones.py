import tkinter as tk
from tkinter import messagebox
from Hotel import Hotel
from VentanaIngreso import VentanaIngreso


class VentanaHabitaciones(tk.Toplevel):
    """Ventana para consultar el estado de las habitaciones."""
    
    def __init__(self, parent, hotel: Hotel):
        """
        Constructor de la ventana de habitaciones.
        
        Args:
            parent: Ventana padre
            hotel: Instancia del hotel
        """
        super().__init__(parent)
        self.hotel = hotel
        
        self.title("Estado de Habitaciones")
        self.geometry("600x500")
        self.resizable(False, False)
        
        # Centrar ventana
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        self.actualizar_estado_habitaciones()
    
    def crear_widgets(self):
        """Crea los widgets de la interfaz."""
        # Título
        titulo = tk.Label(self, text="Estado de Habitaciones", 
                         font=("Arial", 14, "bold"))
        titulo.pack(pady=10)
        
        # Frame para mostrar habitaciones
        frame_habitaciones = tk.LabelFrame(self, text="Habitaciones", padx=10, pady=10)
        frame_habitaciones.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Crear grid de habitaciones
        self.labels_habitaciones = {}
        for i, habitacion in enumerate(self.hotel.get_lista_habitaciones()):
            row = i // 5
            col = i % 5
            
            # Frame para cada habitación
            frame_hab = tk.Frame(frame_habitaciones, relief=tk.RAISED, borderwidth=2)
            frame_hab.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
            
            # Label con número de habitación
            label_num = tk.Label(frame_hab, text=f"Habitación {habitacion.get_numero()}", 
                                font=("Arial", 9, "bold"))
            label_num.pack()
            
            # Label con estado
            label_estado = tk.Label(frame_hab, text="", font=("Arial", 8))
            label_estado.pack()
            
            # Label con precio
            label_precio = tk.Label(frame_hab, text=f"${habitacion.get_precio_dia():,.0f}/día", 
                                   font=("Arial", 7))
            label_precio.pack()
            
            self.labels_habitaciones[habitacion.get_numero()] = label_estado
        
        # Configurar grid weights
        for i in range(2):
            frame_habitaciones.grid_rowconfigure(i, weight=1)
        for i in range(5):
            frame_habitaciones.grid_columnconfigure(i, weight=1)
        
        # Frame para selección de habitación
        frame_seleccion = tk.LabelFrame(self, text="Asignar Huésped", padx=10, pady=10)
        frame_seleccion.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_seleccion, text="Número de Habitación:", anchor="w").pack(side=tk.LEFT, padx=5)
        self.entry_numero = tk.Entry(frame_seleccion, width=10)
        self.entry_numero.pack(side=tk.LEFT, padx=5)
        
        btn_aceptar = tk.Button(frame_seleccion, text="Aceptar", command=self.abrir_ventana_ingreso,
                               bg="#4CAF50", fg="white", width=15)
        btn_aceptar.pack(side=tk.LEFT, padx=5)
        
        # Frame para botones
        frame_botones = tk.Frame(self)
        frame_botones.pack(pady=10)
        
        btn_actualizar = tk.Button(frame_botones, text="Actualizar", command=self.actualizar_estado_habitaciones,
                                  bg="#2196F3", fg="white", width=15)
        btn_actualizar.pack(side=tk.LEFT, padx=5)
        
        btn_cerrar = tk.Button(frame_botones, text="Cerrar", command=self.destroy,
                              bg="#f44336", fg="white", width=15)
        btn_cerrar.pack(side=tk.LEFT, padx=5)
    
    def actualizar_estado_habitaciones(self):
        """Actualiza el estado visual de todas las habitaciones."""
        for habitacion in self.hotel.get_lista_habitaciones():
            label = self.labels_habitaciones[habitacion.get_numero()]
            if habitacion.get_disponible():
                label.config(text="Disponible", fg="green", font=("Arial", 8, "bold"))
            else:
                huesped = habitacion.get_huesped()
                label.config(text=f"Ocupada\n{huesped.nombres}", fg="red", font=("Arial", 8, "bold"))
    
    def abrir_ventana_ingreso(self):
        """Abre la ventana de ingreso si la habitación está disponible."""
        try:
            numero = int(self.entry_numero.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número de habitación válido")
            return
        
        habitacion = self.hotel.buscar_habitacion(numero)
        if habitacion is None:
            messagebox.showerror("Error", "Habitación no encontrada")
            return
        
        if not habitacion.get_disponible():
            messagebox.showwarning("Advertencia", "La habitación ya está ocupada")
            return
        
        # Abrir ventana de ingreso
        ventana_ingreso = VentanaIngreso(self, self.hotel, numero)
        ventana_ingreso.wait_window()
        
        # Actualizar estado después de cerrar la ventana de ingreso
        self.actualizar_estado_habitaciones()

