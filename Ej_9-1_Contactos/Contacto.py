class Contacto:
    """Clase que representa un contacto con sus datos personales."""
    
    def __init__(self, nombres, apellidos, fecha_nacimiento, direccion, telefono, correo):
        """
        Constructor de la clase Contacto.
        
        Args:
            nombres: Nombres del contacto
            apellidos: Apellidos del contacto
            fecha_nacimiento: Fecha de nacimiento del contacto
            direccion: Dirección del contacto
            telefono: Teléfono del contacto
            correo: Correo electrónico del contacto
        """
        self._nombres = nombres
        self._apellidos = apellidos
        self._fecha_nacimiento = fecha_nacimiento
        self._direccion = direccion
        self._telefono = telefono
        self._correo = correo
    
    # Getters
    @property
    def nombres(self):
        return self._nombres
    
    @property
    def apellidos(self):
        return self._apellidos
    
    @property
    def fecha_nacimiento(self):
        return self._fecha_nacimiento
    
    @property
    def direccion(self):
        return self._direccion
    
    @property
    def telefono(self):
        return self._telefono
    
    @property
    def correo(self):
        return self._correo
    
    # Setters
    @nombres.setter
    def nombres(self, value):
        self._nombres = value
    
    @apellidos.setter
    def apellidos(self, value):
        self._apellidos = value
    
    @fecha_nacimiento.setter
    def fecha_nacimiento(self, value):
        self._fecha_nacimiento = value
    
    @direccion.setter
    def direccion(self, value):
        self._direccion = value
    
    @telefono.setter
    def telefono(self, value):
        self._telefono = value
    
    @correo.setter
    def correo(self, value):
        self._correo = value
    
    def __str__(self):
        """
        Representación en texto del contacto separado por guiones.
        
        Returns:
            String con la información del contacto formateada con guiones
        """
        return f"{self._nombres}-{self._apellidos}-{self._fecha_nacimiento}-{self._direccion}-{self._telefono}-{self._correo}"

