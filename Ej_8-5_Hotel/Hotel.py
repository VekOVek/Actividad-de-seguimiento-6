from Habitacion import Habitacion


class Hotel:
    """Clase que representa el hotel y gestiona las habitaciones."""
    
    def __init__(self):
        """Constructor que inicializa el hotel con 10 habitaciones."""
        self.lista_habitaciones = []
        
        # Inicializar habitaciones 1-5 con precio $120,000
        for i in range(1, 6):
            habitacion = Habitacion(i, 120000.0)
            self.lista_habitaciones.append(habitacion)
        
        # Inicializar habitaciones 6-10 con precio $160,000
        for i in range(6, 11):
            habitacion = Habitacion(i, 160000.0)
            self.lista_habitaciones.append(habitacion)
    
    def buscar_habitacion(self, numero: int) -> Habitacion:
        """
        Busca una habitación por su número.
        
        Args:
            numero: Número de la habitación a buscar
            
        Returns:
            Habitacion: La habitación encontrada o None si no existe
        """
        for habitacion in self.lista_habitaciones:
            if habitacion.get_numero() == numero:
                return habitacion
        return None
    
    def verificar_disponibilidad(self, numero: int) -> bool:
        """
        Verifica si una habitación está disponible.
        
        Args:
            numero: Número de la habitación a verificar
            
        Returns:
            bool: True si está disponible, False si no lo está o no existe
        """
        habitacion = self.buscar_habitacion(numero)
        if habitacion is None:
            return False
        return habitacion.get_disponible()
    
    def get_lista_habitaciones(self):
        """Retorna la lista de habitaciones del hotel."""
        return self.lista_habitaciones

