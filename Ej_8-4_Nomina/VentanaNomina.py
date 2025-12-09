"""
Módulo VentanaNomina.py
Ventana para mostrar la nómina calculada
"""

import tkinter as tk
from tkinter import ttk
from ListaEmpleados import ListaEmpleados


class VentanaNomina(tk.Toplevel):
    """Ventana para mostrar la nómina calculada"""
    
    def __init__(self, parent: tk.Tk, lista_empleados: ListaEmpleados):
        super().__init__(parent)
        self.lista_empleados = lista_empleados
        
        self.title("Nómina")
        self.geometry("700x500")
        self.resizable(True, True)
        self.transient(parent)
        
        self._crear_widgets()
        self._cargar_datos()
        self._centrar_ventana()
    
    def _centrar_ventana(self) -> None:
        """Centra la ventana en la pantalla"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def _crear_widgets(self) -> None:
        """Crea los widgets de la ventana de nómina"""
        # Frame principal
        frame_principal = ttk.Frame(self, padding="20")
        frame_principal.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo = ttk.Label(frame_principal, text="Nómina de Empleados", 
                          font=("Arial", 14, "bold"))
        titulo.pack(pady=(0, 20))
        
        # Frame para la tabla con scrollbar
        frame_tabla = ttk.Frame(frame_principal)
        frame_tabla.pack(fill=tk.BOTH, expand=True)
        
        # Treeview (Tabla)
        columnas = ("Nombre", "Apellidos", "Cargo", "Sueldo Neto")
        self.tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=15)
        
        # Configurar columnas
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Apellidos", text="Apellidos")
        self.tree.heading("Cargo", text="Cargo")
        self.tree.heading("Sueldo Neto", text="Sueldo Neto")
        
        self.tree.column("Nombre", width=150, anchor=tk.W)
        self.tree.column("Apellidos", width=150, anchor=tk.W)
        self.tree.column("Cargo", width=150, anchor=tk.W)
        self.tree.column("Sueldo Neto", width=150, anchor=tk.E)
        
        # Scrollbar vertical
        scrollbar = ttk.Scrollbar(frame_tabla, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar tabla y scrollbar
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Label con el total
        self.label_total = ttk.Label(frame_principal, text="Total Nómina: $0.00", 
                                    font=("Arial", 12, "bold"))
        self.label_total.pack(pady=20)
    
    def _cargar_datos(self) -> None:
        """Carga los datos de empleados en la tabla"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Obtener matriz de datos
        matriz = self.lista_empleados.convertir_a_matriz()
        
        # Cargar datos en la tabla
        for fila in matriz:
            self.tree.insert("", tk.END, values=fila)
        
        # Actualizar total
        total = self.lista_empleados.calcular_total_nomina()
        self.label_total.config(text=f"Total Nómina: ${total:,.2f}")

