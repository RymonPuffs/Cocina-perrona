from entidades.ingredientes import Ingrediente
from entidades.procedimientos import Procedimiento

class Receta:

    def __init__ (self, nombre: str, porciones: int, ingredientes: list[Ingrediente], procedimientos: list[Procedimiento]):
        self.nombre = nombre
        self.porciones = porciones
        self.ingredientes = ingredientes
        self.procedimientos = procedimientos


def calcular_precio(self) -> float:
    total = 0
    for i in self.ingredientes:
        total += i.precio
    return total