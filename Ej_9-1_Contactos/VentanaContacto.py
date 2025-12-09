import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from Contacto import Contacto
from ListaContacto import ListaContacto


class VentanaContacto(tk.Tk):
    """Clase que representa la ventana principal de la aplicación de contactos."""
    
    def __init__(self):
        """Constructor que inicializa la GUI y la lista de contactos."""
        super().__init__()
        
        # Configuración de la ventana
        self.title("Detalles del contacto")
        self.geometry("700x500")
        
        # Configurar estilos modernos
        self._configurar_estilos()
        
        # Instancia de ListaContacto
        self.lista_contactos = ListaContacto()
        
        # Crear y configurar la interfaz
        self._crear_interfaz()
    
    def _configurar_estilos(self):
        """Configura los estilos modernos usando ttk.Style."""
        self.style = ttk.Style()
        
        # Intentar usar un tema moderno
        try:
            self.style.theme_use('clam')
        except:
            pass
        
        # Configurar fuente moderna para todos los widgets
        fuente_base = ('Segoe UI', 10)
        
        # Configurar estilos personalizados
        self.style.configure('TLabel', font=fuente_base, padding=5)
        self.style.configure('TEntry', font=fuente_base, padding=5)
        self.style.configure('TButton', font=fuente_base, padding=8)
    
    def _crear_interfaz(self):
        """Método privado que crea todos los componentes de la interfaz."""
        
        # Frame principal con padding
        frame_principal = tk.Frame(self, padx=15, pady=15)
        frame_principal.pack(fill=tk.BOTH, expand=True)
        
        # ========== PANEL IZQUIERDO: Formulario ==========
        self.frame_izq = ttk.Frame(frame_principal, padding=15)
        self.frame_izq.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10))
        
        # Campos del formulario usando grid
        # Nombres
        ttk.Label(self.frame_izq, text="Nombres:").grid(
            row=0, column=0, sticky='e', padx=10, pady=5)
        self.entry_nombres = ttk.Entry(self.frame_izq, width=30)
        self.entry_nombres.grid(row=0, column=1, sticky='w', padx=10, pady=5)
        
        # Apellidos
        ttk.Label(self.frame_izq, text="Apellidos:").grid(
            row=1, column=0, sticky='e', padx=10, pady=5)
        self.entry_apellidos = ttk.Entry(self.frame_izq, width=30)
        self.entry_apellidos.grid(row=1, column=1, sticky='w', padx=10, pady=5)
        
        # Fecha de Nacimiento (usando DateEntry de tkcalendar con estilo específico)
        ttk.Label(self.frame_izq, text="Fecha nacimiento:").grid(
            row=2, column=0, sticky='e', padx=10, pady=5)
        self.date_fecha = DateEntry(self.frame_izq, width=12, 
                                    background='darkblue',
                                    foreground='white', 
                                    borderwidth=2,
                                    date_pattern='yyyy-mm-dd')
        self.date_fecha.grid(row=2, column=1, sticky='w', padx=10, pady=5)
        
        # Dirección
        ttk.Label(self.frame_izq, text="Dirección:").grid(
            row=3, column=0, sticky='e', padx=10, pady=5)
        self.entry_direccion = ttk.Entry(self.frame_izq, width=30)
        self.entry_direccion.grid(row=3, column=1, sticky='w', padx=10, pady=5)
        
        # Teléfono
        ttk.Label(self.frame_izq, text="Teléfono:").grid(
            row=4, column=0, sticky='e', padx=10, pady=5)
        self.entry_telefono = ttk.Entry(self.frame_izq, width=30)
        self.entry_telefono.grid(row=4, column=1, sticky='w', padx=10, pady=5)
        
        # Correo
        ttk.Label(self.frame_izq, text="Correo:").grid(
            row=5, column=0, sticky='e', padx=10, pady=5)
        self.entry_correo = ttk.Entry(self.frame_izq, width=30)
        self.entry_correo.grid(row=5, column=1, sticky='w', padx=10, pady=5)
        
        # Botón Agregar (centrado debajo de los campos)
        boton_agregar = ttk.Button(self.frame_izq, text="Agregar", 
                                  command=self.agregar)
        boton_agregar.grid(row=6, column=0, columnspan=2, padx=10, pady=15)
        
        # ========== PANEL DERECHO: Lista ==========
        frame_der = ttk.Frame(frame_principal, padding=15)
        frame_der.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Frame para el Listbox y scrollbars
        frame_lista = tk.Frame(frame_der)
        frame_lista.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar vertical
        scrollbar_vertical = ttk.Scrollbar(frame_lista, orient=tk.VERTICAL)
        scrollbar_vertical.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Scrollbar horizontal
        scrollbar_horizontal = ttk.Scrollbar(frame_lista, orient=tk.HORIZONTAL)
        scrollbar_horizontal.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Listbox estándar (NO Treeview) con ambos scrollbars
        self.listbox_contactos = tk.Listbox(frame_lista,
                                           yscrollcommand=scrollbar_vertical.set,
                                           xscrollcommand=scrollbar_horizontal.set,
                                           width=50)
        self.listbox_contactos.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Conectar scrollbars
        scrollbar_vertical.config(command=self.listbox_contactos.yview)
        scrollbar_horizontal.config(command=self.listbox_contactos.xview)
    
    def agregar(self):
        """
        Método que lee los campos del formulario, valida los datos,
        crea un contacto y lo agrega a la lista.
        """
        # Leer los valores de los campos
        nombres = self.entry_nombres.get().strip()
        apellidos = self.entry_apellidos.get().strip()
        fecha_nacimiento = self.date_fecha.get_date().strftime('%Y-%m-%d')
        direccion = self.entry_direccion.get().strip()
        telefono = self.entry_telefono.get().strip()
        correo = self.entry_correo.get().strip()
        
        # Validar que no haya campos vacíos
        if not nombres or not apellidos or not fecha_nacimiento or \
           not direccion or not telefono or not correo:
            messagebox.showwarning("Advertencia", 
                                 "Por favor, complete todos los campos.")
            return
        
        # Crear el objeto Contacto
        contacto = Contacto(nombres, apellidos, fecha_nacimiento, 
                           direccion, telefono, correo)
        
        # Agregar a la lista
        self.lista_contactos.agregar(contacto)
        
        # Insertar en el Listbox usando el método __str__ del contacto
        self.listbox_contactos.insert(tk.END, str(contacto))
        
        # Limpiar los campos
        self.limpiar_campos()
    
    def limpiar_campos(self):
        """Limpia todos los campos del formulario."""
        self.entry_nombres.delete(0, tk.END)
        self.entry_apellidos.delete(0, tk.END)
        # La fecha se resetea a la fecha actual (comportamiento por defecto de DateEntry)
        self.entry_direccion.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)
        self.entry_correo.delete(0, tk.END)
