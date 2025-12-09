"""
Módulo VentanaAgregarEmpleado.py
Ventana para agregar un nuevo empleado
"""

import tkinter as tk
from tkinter import ttk, messagebox
from Empleado import Empleado, TipoCargo, TipoGenero
from ListaEmpleados import ListaEmpleados


class VentanaAgregarEmpleado(tk.Toplevel):
    """Ventana para agregar un nuevo empleado"""
    
    def __init__(self, parent: tk.Tk, lista_empleados: ListaEmpleados):
        super().__init__(parent)
        self.lista_empleados = lista_empleados
        
        self.title("Agregar Empleado")
        self.geometry("500x600")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        
        # Variable para género
        self.genero_var = tk.StringVar(value="Masculino")
        
        self._crear_widgets()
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
        """Crea todos los widgets del formulario usando Grid Layout"""
        # Frame principal con padding
        frame_principal = ttk.Frame(self, padding="20")
        frame_principal.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid weights
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        frame_principal.columnconfigure(1, weight=1)
        
        # Título
        titulo = ttk.Label(frame_principal, text="Formulario de Empleado", 
                          font=("Arial", 14, "bold"))
        titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Nombre
        ttk.Label(frame_principal, text="Nombre:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.entry_nombre = ttk.Entry(frame_principal, width=30)
        self.entry_nombre.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=10)
        
        # Apellidos
        ttk.Label(frame_principal, text="Apellidos:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.entry_apellidos = ttk.Entry(frame_principal, width=30)
        self.entry_apellidos.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=10)
        
        # Cargo (Combobox)
        ttk.Label(frame_principal, text="Cargo:").grid(row=3, column=0, sticky=tk.W, pady=5)
        valores_cargo = [cargo.value for cargo in TipoCargo]
        self.combo_cargo = ttk.Combobox(frame_principal, width=27, 
                                        values=valores_cargo,
                                        state="readonly")
        self.combo_cargo.current(0)
        self.combo_cargo.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=10)
        
        # Género (Radiobuttons)
        ttk.Label(frame_principal, text="Género:").grid(row=4, column=0, sticky=tk.W, pady=5)
        frame_genero = ttk.Frame(frame_principal)
        frame_genero.grid(row=4, column=1, sticky=tk.W, pady=5, padx=10)
        
        ttk.Radiobutton(frame_genero, text="Masculino", variable=self.genero_var, 
                       value="Masculino").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(frame_genero, text="Femenino", variable=self.genero_var, 
                       value="Femenino").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(frame_genero, text="Otro", variable=self.genero_var, 
                       value="Otro").pack(side=tk.LEFT, padx=5)
        
        # Salario día
        ttk.Label(frame_principal, text="Salario día:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.entry_salario = ttk.Entry(frame_principal, width=30)
        self.entry_salario.grid(row=5, column=1, sticky=(tk.W, tk.E), pady=5, padx=10)
        
        # Días trabajados (Spinbox)
        ttk.Label(frame_principal, text="Días trabajados:").grid(row=6, column=0, sticky=tk.W, pady=5)
        self.spinbox_dias = ttk.Spinbox(frame_principal, from_=1, to=31, width=27)
        self.spinbox_dias.set(30)
        self.spinbox_dias.grid(row=6, column=1, sticky=(tk.W, tk.E), pady=5, padx=10)
        
        # Otros ingresos
        ttk.Label(frame_principal, text="Otros ingresos:").grid(row=7, column=0, sticky=tk.W, pady=5)
        self.entry_otros_ingresos = ttk.Entry(frame_principal, width=30)
        self.entry_otros_ingresos.insert(0, "0")
        self.entry_otros_ingresos.grid(row=7, column=1, sticky=(tk.W, tk.E), pady=5, padx=10)
        
        # Pagos salud
        ttk.Label(frame_principal, text="Pagos salud:").grid(row=8, column=0, sticky=tk.W, pady=5)
        self.entry_salud = ttk.Entry(frame_principal, width=30)
        self.entry_salud.insert(0, "0")
        self.entry_salud.grid(row=8, column=1, sticky=(tk.W, tk.E), pady=5, padx=10)
        
        # Pensiones
        ttk.Label(frame_principal, text="Pensiones:").grid(row=9, column=0, sticky=tk.W, pady=5)
        self.entry_pensiones = ttk.Entry(frame_principal, width=30)
        self.entry_pensiones.insert(0, "0")
        self.entry_pensiones.grid(row=9, column=1, sticky=(tk.W, tk.E), pady=5, padx=10)
        
        # Botones
        frame_botones = ttk.Frame(frame_principal)
        frame_botones.grid(row=10, column=0, columnspan=2, pady=20)
        
        ttk.Button(frame_botones, text="Agregar", command=self._agregar_empleado).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_botones, text="Cancelar", command=self.destroy).pack(side=tk.LEFT, padx=5)
    
    def _validar_campos(self) -> bool:
        """Valida que todos los campos requeridos estén llenos"""
        if not self.entry_nombre.get().strip():
            messagebox.showerror("Error", "El nombre es obligatorio")
            return False
        if not self.entry_apellidos.get().strip():
            messagebox.showerror("Error", "Los apellidos son obligatorios")
            return False
        if not self.entry_salario.get().strip():
            messagebox.showerror("Error", "El salario día es obligatorio")
            return False
        return True
    
    def _agregar_empleado(self) -> None:
        """Valida, crea y guarda el empleado"""
        if not self._validar_campos():
            return
        
        try:
            # Obtener cargo del enum
            cargo_str = self.combo_cargo.get()
            cargo = next(c for c in TipoCargo if c.value == cargo_str)
            
            # Obtener género del enum
            genero_str = self.genero_var.get()
            genero = next(g for g in TipoGenero if g.value == genero_str)
            
            # Crear empleado
            empleado = Empleado(
                nombre=self.entry_nombre.get().strip(),
                apellidos=self.entry_apellidos.get().strip(),
                cargo=cargo,
                genero=genero,
                salario_dia=float(self.entry_salario.get()),
                dias_trabajados=int(self.spinbox_dias.get()),
                otros_ingresos=float(self.entry_otros_ingresos.get() or 0),
                pagos_salud=float(self.entry_salud.get() or 0),
                aporte_pensiones=float(self.entry_pensiones.get() or 0)
            )
            
            # Guardar en la lista
            self.lista_empleados.agregar_empleado(empleado)
            messagebox.showinfo("Éxito", "Empleado agregado correctamente")
            self.destroy()
        
        except ValueError as e:
            messagebox.showerror("Error", f"Error en los datos numéricos. Verifique que los campos numéricos contengan solo números.\n{str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar empleado: {str(e)}")

