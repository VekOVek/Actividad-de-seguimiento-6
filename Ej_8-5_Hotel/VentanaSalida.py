import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from Hotel import Hotel


class VentanaSalida(tk.Toplevel):
    """Ventana para registrar la salida de un huésped y calcular el pago."""
    
    def __init__(self, parent, hotel: Hotel):
        """
        Constructor de la ventana de salida.
        
        Args:
            parent: Ventana padre
            hotel: Instancia del hotel
        """
        super().__init__(parent)
        self.hotel = hotel
        self.habitacion_actual = None
        
        self.title("Registrar Salida")
        self.geometry("500x450")
        self.resizable(False, False)
        
        # Centrar ventana
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
    
    def crear_widgets(self):
        """Crea los widgets de la interfaz."""
        # Título
        titulo = tk.Label(self, text="Registrar Salida de Huésped", 
                         font=("Arial", 12, "bold"))
        titulo.pack(pady=10)
        
        # Frame para buscar habitación
        frame_buscar = tk.Frame(self)
        frame_buscar.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_buscar, text="Número de Habitación:", anchor="w").pack(side=tk.LEFT, padx=5)
        self.entry_numero = tk.Entry(frame_buscar, width=10)
        self.entry_numero.pack(side=tk.LEFT, padx=5)
        
        btn_buscar = tk.Button(frame_buscar, text="Buscar", command=self.buscar_habitacion,
                              bg="#2196F3", fg="white", width=10)
        btn_buscar.pack(side=tk.LEFT, padx=5)
        
        # Frame para mostrar datos del huésped
        self.frame_datos = tk.LabelFrame(self, text="Datos del Huésped", padx=10, pady=10)
        self.frame_datos.pack(pady=10, padx=20, fill="both", expand=True)
        
        self.label_datos = tk.Label(self.frame_datos, text="Busque una habitación para ver los datos del huésped",
                                    justify=tk.LEFT, anchor="w")
        self.label_datos.pack(fill="both", expand=True)
        
        # Frame para fecha de salida
        frame_fecha = tk.Frame(self)
        frame_fecha.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_fecha, text="Fecha Salida (AAAA-MM-DD):", anchor="w").pack(side=tk.LEFT, padx=5)
        self.entry_fecha_salida = tk.Entry(frame_fecha, width=15)
        self.entry_fecha_salida.pack(side=tk.LEFT, padx=5)
        self.entry_fecha_salida.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # Frame para resultados
        self.frame_resultados = tk.LabelFrame(self, text="Cálculo", padx=10, pady=10)
        self.frame_resultados.pack(pady=10, padx=20, fill="x")
        
        self.label_resultados = tk.Label(self.frame_resultados, text="", justify=tk.LEFT)
        self.label_resultados.pack(fill="x")
        
        # Frame para botones
        frame_botones = tk.Frame(self)
        frame_botones.pack(pady=10)
        
        # Botón Calcular
        self.btn_calcular = tk.Button(frame_botones, text="Calcular", command=self.calcular_pago,
                                     bg="#FF9800", fg="white", width=15, height=2, state=tk.DISABLED)
        self.btn_calcular.pack(side=tk.LEFT, padx=5)
        
        # Botón Registrar Salida
        self.btn_registrar = tk.Button(frame_botones, text="Registrar Salida", command=self.registrar_salida,
                                      bg="#4CAF50", fg="white", width=15, height=2, state=tk.DISABLED)
        self.btn_registrar.pack(side=tk.LEFT, padx=5)
        
        # Botón Cancelar
        btn_cancelar = tk.Button(frame_botones, text="Cancelar", command=self.destroy,
                                bg="#f44336", fg="white", width=15, height=2)
        btn_cancelar.pack(side=tk.LEFT, padx=5)
    
    def buscar_habitacion(self):
        """Busca la habitación y muestra los datos del huésped."""
        try:
            numero = int(self.entry_numero.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número de habitación válido")
            return
        
        habitacion = self.hotel.buscar_habitacion(numero)
        if habitacion is None:
            messagebox.showerror("Error", "Habitación no encontrada")
            self.habitacion_actual = None
            self.actualizar_estado()
            return
        
        if habitacion.get_disponible():
            messagebox.showwarning("Advertencia", "La habitación está disponible (sin huésped)")
            self.habitacion_actual = None
            self.actualizar_estado()
            return
        
        self.habitacion_actual = habitacion
        huesped = habitacion.get_huesped()
        
        # Mostrar datos del huésped
        datos_texto = f"Nombres: {huesped.nombres}\n"
        datos_texto += f"Apellidos: {huesped.apellidos}\n"
        datos_texto += f"Documento: {huesped.documento}\n"
        datos_texto += f"Fecha Ingreso: {huesped.fecha_ingreso.strftime('%Y-%m-%d')}\n"
        datos_texto += f"Precio por día: ${habitacion.get_precio_dia():,.0f}"
        
        self.label_datos.config(text=datos_texto)
        self.actualizar_estado()
    
    def actualizar_estado(self):
        """Actualiza el estado de los botones según si hay habitación seleccionada."""
        if self.habitacion_actual is None:
            self.btn_calcular.config(state=tk.DISABLED)
            self.btn_registrar.config(state=tk.DISABLED)
        else:
            self.btn_calcular.config(state=tk.NORMAL)
            self.btn_registrar.config(state=tk.NORMAL)
    
    def calcular_pago(self):
        """Calcula los días de alojamiento y el total a pagar."""
        if self.habitacion_actual is None:
            return
        
        fecha_salida_str = self.entry_fecha_salida.get().strip()
        if not fecha_salida_str:
            messagebox.showerror("Error", "Ingrese la fecha de salida")
            return
        
        try:
            fecha_salida = datetime.strptime(fecha_salida_str, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Formato de fecha inválido. Use AAAA-MM-DD")
            return
        
        huesped = self.habitacion_actual.get_huesped()
        fecha_ingreso = huesped.fecha_ingreso
        
        if fecha_salida < fecha_ingreso:
            messagebox.showerror("Error", "La fecha de salida no puede ser anterior a la fecha de ingreso")
            return
        
        # Calcular días
        diferencia = fecha_salida - fecha_ingreso
        dias = diferencia.days
        
        if dias == 0:
            dias = 1  # Mínimo un día
        
        # Calcular total
        precio_dia = self.habitacion_actual.get_precio_dia()
        total = dias * precio_dia
        
        # Mostrar resultados
        resultados_texto = f"Días de alojamiento: {dias}\n"
        resultados_texto += f"Precio por día: ${precio_dia:,.0f}\n"
        resultados_texto += f"TOTAL A PAGAR: ${total:,.0f}"
        
        self.label_resultados.config(text=resultados_texto, font=("Arial", 10, "bold"))
    
    def registrar_salida(self):
        """Registra la salida del huésped y libera la habitación."""
        if self.habitacion_actual is None:
            return
        
        fecha_salida_str = self.entry_fecha_salida.get().strip()
        if not fecha_salida_str:
            messagebox.showerror("Error", "Ingrese la fecha de salida")
            return
        
        try:
            fecha_salida = datetime.strptime(fecha_salida_str, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Formato de fecha inválido. Use AAAA-MM-DD")
            return
        
        huesped = self.habitacion_actual.get_huesped()
        fecha_ingreso = huesped.fecha_ingreso
        
        if fecha_salida < fecha_ingreso:
            messagebox.showerror("Error", "La fecha de salida no puede ser anterior a la fecha de ingreso")
            return
        
        # Actualizar fecha de salida del huésped
        huesped.fecha_salida = fecha_salida
        
        # Calcular días y total
        diferencia = fecha_salida - fecha_ingreso
        dias = diferencia.days if diferencia.days > 0 else 1
        total = dias * self.habitacion_actual.get_precio_dia()
        
        # Liberar habitación
        numero_habitacion = self.habitacion_actual.get_numero()
        self.habitacion_actual.liberar_habitacion()
        
        messagebox.showinfo("Éxito", 
                           f"Salida registrada exitosamente.\n"
                           f"Habitación {numero_habitacion} liberada.\n"
                           f"Total a pagar: ${total:,.0f}")
        
        # Limpiar campos
        self.habitacion_actual = None
        self.label_datos.config(text="Busque una habitación para ver los datos del huésped")
        self.label_resultados.config(text="")
        self.entry_numero.delete(0, tk.END)
        self.actualizar_estado()

