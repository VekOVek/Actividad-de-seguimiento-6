import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from Huesped import Huesped
from Habitacion import Habitacion
from Hotel import Hotel


class VentanaIngreso(tk.Toplevel):
    """Ventana para registrar el ingreso de un huésped a una habitación."""
    
    def __init__(self, parent, hotel: Hotel, numero_habitacion: int):
        """
        Constructor de la ventana de ingreso.
        
        Args:
            parent: Ventana padre
            hotel: Instancia del hotel
            numero_habitacion: Número de la habitación seleccionada
        """
        super().__init__(parent)
        self.hotel = hotel
        self.numero_habitacion = numero_habitacion
        
        self.title(f"Ingreso - Habitación {numero_habitacion}")
        self.geometry("400x300")
        self.resizable(False, False)
        
        # Centrar ventana
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
    
    def crear_widgets(self):
        """Crea los widgets de la interfaz."""
        # Título
        titulo = tk.Label(self, text=f"Registrar Ingreso - Habitación {self.numero_habitacion}", 
                         font=("Arial", 12, "bold"))
        titulo.pack(pady=10)
        
        # Frame para los campos
        frame_campos = tk.Frame(self)
        frame_campos.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Campo Nombres
        tk.Label(frame_campos, text="Nombres:", anchor="w").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_nombres = tk.Entry(frame_campos, width=30)
        self.entry_nombres.grid(row=0, column=1, pady=5, padx=10)
        
        # Campo Apellidos
        tk.Label(frame_campos, text="Apellidos:", anchor="w").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_apellidos = tk.Entry(frame_campos, width=30)
        self.entry_apellidos.grid(row=1, column=1, pady=5, padx=10)
        
        # Campo Documento
        tk.Label(frame_campos, text="Documento:", anchor="w").grid(row=2, column=0, sticky="w", pady=5)
        self.entry_documento = tk.Entry(frame_campos, width=30)
        self.entry_documento.grid(row=2, column=1, pady=5, padx=10)
        
        # Campo Fecha Ingreso
        tk.Label(frame_campos, text="Fecha Ingreso\n(AAAA-MM-DD):", anchor="w").grid(row=3, column=0, sticky="w", pady=5)
        self.entry_fecha_ingreso = tk.Entry(frame_campos, width=30)
        self.entry_fecha_ingreso.grid(row=3, column=1, pady=5, padx=10)
        self.entry_fecha_ingreso.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # Frame para botones
        frame_botones = tk.Frame(self)
        frame_botones.pack(pady=20)
        
        # Botón Confirmar
        btn_confirmar = tk.Button(frame_botones, text="Confirmar", command=self.confirmar_ingreso,
                                 bg="#4CAF50", fg="white", width=15, height=2)
        btn_confirmar.pack(side=tk.LEFT, padx=10)
        
        # Botón Cancelar
        btn_cancelar = tk.Button(frame_botones, text="Cancelar", command=self.destroy,
                                bg="#f44336", fg="white", width=15, height=2)
        btn_cancelar.pack(side=tk.LEFT, padx=10)
    
    def confirmar_ingreso(self):
        """Confirma el ingreso del huésped y lo asigna a la habitación."""
        # Validar campos
        nombres = self.entry_nombres.get().strip()
        apellidos = self.entry_apellidos.get().strip()
        documento = self.entry_documento.get().strip()
        fecha_ingreso_str = self.entry_fecha_ingreso.get().strip()
        
        if not nombres or not apellidos or not documento or not fecha_ingreso_str:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        
        # Validar y parsear fecha
        try:
            fecha_ingreso = datetime.strptime(fecha_ingreso_str, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Formato de fecha inválido. Use AAAA-MM-DD")
            return
        
        # Buscar habitación
        habitacion = self.hotel.buscar_habitacion(self.numero_habitacion)
        if habitacion is None:
            messagebox.showerror("Error", "Habitación no encontrada")
            self.destroy()
            return
        
        # Verificar disponibilidad
        if not habitacion.get_disponible():
            messagebox.showerror("Error", "La habitación ya está ocupada")
            return
        
        # Crear huésped
        huesped = Huesped(nombres, apellidos, documento, fecha_ingreso)
        
        # Asignar huésped a la habitación
        habitacion.asignar_huesped(huesped)
        
        messagebox.showinfo("Éxito", f"Huésped registrado exitosamente en la habitación {self.numero_habitacion}")
        self.destroy()

