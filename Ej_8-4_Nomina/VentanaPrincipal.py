"""
Módulo VentanaPrincipal.py
Ventana principal de la aplicación con menú
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from ListaEmpleados import ListaEmpleados
from VentanaAgregarEmpleado import VentanaAgregarEmpleado
from VentanaNomina import VentanaNomina


class VentanaPrincipal(tk.Tk):
    """Clase principal de la aplicación que hereda de tk.Tk"""
    
    def __init__(self):
        super().__init__()
        self.lista_empleados = ListaEmpleados()
        
        self.title("Sistema de Nómina")
        self.geometry("600x450")
        self.resizable(False, False)
        
        self._crear_menu()
        self._crear_widgets()
        self._centrar_ventana()
    
    def _centrar_ventana(self) -> None:
        """Centra la ventana principal en la pantalla"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def _crear_menu(self) -> None:
        """Crea el menú superior"""
        menubar = tk.Menu(self)
        self.config(menu=menubar)
        
        # Menú Archivo
        menu_archivo = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=menu_archivo)
        menu_archivo.add_command(label="Agregar empleado", command=self._abrir_agregar_empleado)
        menu_archivo.add_command(label="Calcular nómina", command=self._abrir_nomina)
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Guardar archivo", command=self._guardar_archivo)
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Salir", command=self.quit)
    
    def _crear_widgets(self) -> None:
        """Crea los widgets de la ventana principal"""
        # Frame principal
        frame_principal = ttk.Frame(self, padding="30")
        frame_principal.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo = ttk.Label(frame_principal, text="Sistema de Nómina", 
                          font=("Arial", 18, "bold"))
        titulo.pack(pady=(0, 15))
        
        # Subtítulo
        subtitulo = ttk.Label(frame_principal, 
                             text="Gestión de Empleados y Cálculo de Nómina",
                             font=("Arial", 10))
        subtitulo.pack(pady=(0, 25))
        
        # Frame para botones
        frame_botones = ttk.Frame(frame_principal)
        frame_botones.pack(pady=(0, 25))
        
        # Botón Agregar Empleado
        btn_agregar = ttk.Button(frame_botones, text="Agregar Empleado", 
                                command=self._abrir_agregar_empleado, width=28)
        btn_agregar.pack(pady=8)
        
        # Botón Calcular Nómina
        btn_nomina = ttk.Button(frame_botones, text="Calcular Nómina", 
                               command=self._abrir_nomina, width=28)
        btn_nomina.pack(pady=8)
        
        # Botón Guardar Archivo
        btn_guardar = ttk.Button(frame_botones, text="Guardar Archivo", 
                                command=self._guardar_archivo, width=28)
        btn_guardar.pack(pady=8)
        
        # Información
        info = ttk.Label(frame_principal, 
                        text="Use el menú superior o los botones para navegar",
                        font=("Arial", 9), foreground="gray")
        info.pack(pady=(0, 10))
        
        # Contador de empleados
        self.label_contador = ttk.Label(frame_principal, 
                                       text="Empleados registrados: 0",
                                       font=("Arial", 10))
        self.label_contador.pack(pady=(0, 5))
        self._actualizar_contador()
    
    def _actualizar_contador(self) -> None:
        """Actualiza el contador de empleados"""
        cantidad = len(self.lista_empleados.empleados)
        self.label_contador.config(text=f"Empleados registrados: {cantidad}")
    
    def _abrir_agregar_empleado(self) -> None:
        """Abre la ventana para agregar un empleado"""
        ventana = VentanaAgregarEmpleado(self, self.lista_empleados)
        # Actualizar contador cuando se cierre la ventana
        self.after(100, self._actualizar_contador)
    
    def _abrir_nomina(self) -> None:
        """Abre la ventana de nómina"""
        if not self.lista_empleados.empleados:
            messagebox.showwarning("Advertencia", 
                                 "No hay empleados registrados. Agregue empleados primero.")
            return
        VentanaNomina(self, self.lista_empleados)
    
    def _guardar_archivo(self) -> None:
        """Guarda el reporte de nómina en un archivo de texto"""
        if not self.lista_empleados.empleados:
            messagebox.showwarning("Advertencia", 
                                 "No hay empleados registrados para guardar.")
            return
        
        try:
            # Usar filedialog para elegir carpeta
            archivo = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
                initialfile="Nomina.txt",
                title="Guardar archivo de nómina"
            )
            
            if not archivo:  # Usuario canceló
                return
            
            # Obtener el texto formateado de la lista
            texto = self.lista_empleados.convertir_a_texto()
            
            # Guardar archivo con codificación UTF-8
            with open(archivo, 'w', encoding='utf-8') as f:
                f.write(texto)
            
            messagebox.showinfo("Éxito", f"Archivo guardado exitosamente:\n{archivo}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar el archivo: {str(e)}")

