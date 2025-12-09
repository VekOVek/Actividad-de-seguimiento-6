from Contacto import Contacto


class ListaContacto:
    """Clase que gestiona una lista de contactos."""
    
    def __init__(self):
        """Constructor que inicializa una lista vacía de contactos."""
        self.lista = []
    
    def agregar(self, contacto):
        """
        Agrega un contacto a la lista.
        
        Args:
            contacto: Objeto de tipo Contacto a agregar
        """
        self.lista.append(contacto)

