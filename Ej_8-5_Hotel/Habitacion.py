from Huesped import Huesped


class Habitacion:
    """Clase que representa una habitación del hotel."""
    
    def __init__(self, numero: int, precio_dia: float):
        """
        Constructor de la clase Habitacion.
        
        Args:
            numero: Número de la habitación
            precio_dia: Precio por día de la habitación
        """
        self.numero = numero
        self.disponible = True
        self.precio_dia = precio_dia
        self.huesped = None
    
    def get_numero(self) -> int:
        """Retorna el número de la habitación."""
        return self.numero
    
    def get_disponible(self) -> bool:
        """Retorna si la habitación está disponible."""
        return self.disponible
    
    def get_precio_dia(self) -> float:
        """Retorna el precio por día de la habitación."""
        return self.precio_dia
    
    def get_huesped(self) -> Huesped:
        """Retorna el huésped asignado a la habitación."""
        return self.huesped
    
    def set_disponible(self, disponible: bool):
        """Establece la disponibilidad de la habitación."""
        self.disponible = disponible
    
    def set_precio_dia(self, precio_dia: float):
        """Establece el precio por día de la habitación."""
        self.precio_dia = precio_dia
    
    def asignar_huesped(self, huesped: Huesped):
        """
        Asigna un huésped a la habitación y marca la habitación como ocupada.
        
        Args:
            huesped: Objeto Huesped a asignar
        """
        self.huesped = huesped
        self.disponible = False
    
    def liberar_habitacion(self):
        """Libera la habitación eliminando el huésped y marcándola como disponible."""
        self.huesped = None
        self.disponible = True
    
    def __str__(self) -> str:
        """Representación en string de la habitación."""
        estado = "Disponible" if self.disponible else f"Ocupada - {self.huesped}"
        return f"Habitación {self.numero}: {estado} - ${self.precio_dia:,.0f}/día"

