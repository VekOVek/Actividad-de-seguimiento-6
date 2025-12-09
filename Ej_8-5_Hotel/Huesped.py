from datetime import datetime


class Huesped:
    """Clase que representa un huésped del hotel."""
    
    def __init__(self, nombres: str, apellidos: str, documento: str, 
                 fecha_ingreso: datetime, fecha_salida: datetime = None):
        """
        Constructor de la clase Huesped.
        
        Args:
            nombres: Nombres del huésped
            apellidos: Apellidos del huésped
            documento: Número de documento del huésped
            fecha_ingreso: Fecha de ingreso al hotel
            fecha_salida: Fecha de salida del hotel (opcional)
        """
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento = documento
        self.fecha_ingreso = fecha_ingreso
        self.fecha_salida = fecha_salida
    
    def calcular_dias_alojamiento(self) -> int:
        """
        Calcula la diferencia en días entre la fecha de salida y la fecha de ingreso.
        
        Returns:
            int: Número de días de alojamiento. Retorna 0 si no hay fecha de salida.
        """
        if self.fecha_salida is None:
            return 0
        diferencia = self.fecha_salida - self.fecha_ingreso
        return diferencia.days
    
    def __str__(self) -> str:
        """Representación en string del huésped."""
        return f"{self.nombres} {self.apellidos} - Doc: {self.documento}"

