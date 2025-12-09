"""
Módulo ListaEmpleados.py
Gestiona la lista de empleados y operaciones relacionadas
"""

from typing import List
from Empleado import Empleado


class ListaEmpleados:
    """Clase que gestiona una lista de objetos Empleado"""
    
    def __init__(self):
        self.empleados: List[Empleado] = []
    
    def agregar_empleado(self, emp: Empleado) -> None:
        """Agrega un empleado a la lista"""
        self.empleados.append(emp)
    
    def calcular_total_nomina(self) -> float:
        """Calcula el total de la nómina sumando todos los salarios netos"""
        return sum(empleado.calcular_nomina() for empleado in self.empleados)
    
    def convertir_a_matriz(self) -> List[List[str]]:
        """
        Convierte la lista de empleados a una matriz para la tabla
        Retorna: Lista de listas con [nombre, apellidos, cargo, sueldo_neto]
        """
        matriz = []
        for empleado in self.empleados:
            sueldo_neto = empleado.calcular_nomina()
            fila = [
                empleado.nombre,
                empleado.apellidos,
                empleado.cargo.value,
                f"${sueldo_neto:,.2f}"
            ]
            matriz.append(fila)
        return matriz
    
    def convertir_a_texto(self) -> str:
        """
        Convierte la lista de empleados a texto formateado para el archivo
        Retorna: String con el reporte completo
        """
        from datetime import datetime
        
        texto = "=" * 80 + "\n"
        texto += "REPORTE DE NÓMINA\n"
        texto += "=" * 80 + "\n"
        texto += f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        texto += "=" * 80 + "\n\n"
        
        # Encabezados de tabla
        texto += f"{'Nombre':<20} {'Apellidos':<20} {'Cargo':<15} "
        texto += f"{'Género':<10} {'Sueldo Neto':>15}\n"
        texto += "-" * 80 + "\n"
        
        # Datos de empleados
        total = 0.0
        for empleado in self.empleados:
            sueldo_neto = empleado.calcular_nomina()
            total += sueldo_neto
            
            texto += f"{empleado.nombre:<20} {empleado.apellidos:<20} "
            texto += f"{empleado.cargo.value:<15} {empleado.genero.value:<10} "
            texto += f"${sueldo_neto:>14,.2f}\n"
        
        # Total
        texto += "-" * 80 + "\n"
        texto += f"{'TOTAL DE LA NÓMINA':<65} ${total:>14,.2f}\n"
        texto += "=" * 80 + "\n"
        
        return texto

