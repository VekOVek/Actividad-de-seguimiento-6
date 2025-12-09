"""
Módulo Empleado.py
Contiene la clase Empleado y los Enums TipoCargo y TipoGenero
"""

from enum import Enum
from dataclasses import dataclass


class TipoCargo(Enum):
    """Enum para los tipos de cargo"""
    DIRECTIVO = "Directivo"
    ESTRATEGICO = "Estratégico"
    OPERATIVO = "Operativo"


class TipoGenero(Enum):
    """Enum para los tipos de género"""
    MASCULINO = "Masculino"
    FEMENINO = "Femenino"
    OTRO = "Otro"


@dataclass
class Empleado:
    """Clase que representa un empleado con sus datos y cálculo de nómina"""
    nombre: str
    apellidos: str
    cargo: TipoCargo
    genero: TipoGenero
    salario_dia: float
    dias_trabajados: int
    otros_ingresos: float
    pagos_salud: float
    aporte_pensiones: float
    
    def calcular_nomina(self) -> float:
        """
        Calcula la nómina del empleado
        Fórmula: (salario_dia * dias) + otros_ingresos - salud - pensiones
        """
        salario_base = self.salario_dia * self.dias_trabajados
        nomina = salario_base + self.otros_ingresos - self.pagos_salud - self.aporte_pensiones
        return max(0, nomina)  # Asegurar que no sea negativo

