from entidades.ingredientes import Ingrediente
from entidades.procedimientos import Procedimiento
from entidades.receta import Receta

ingrediente1 = Ingrediente("Carne machucada", "200 gr", 67)
ingrediente2 = Ingrediente("Tomate", "1 pieza", 69)
ingrediente3 = Ingrediente("Queso amarillo", "1 pieza", 10)

ingredientes = [ingrediente1, ingrediente2, ingrediente3]


proc1 = Procedimiento(1, "Poner la carne a 100 c*")
proc2 = Procedimiento(2, "calentar el pan")

procedimientos = [proc1, proc2]

object1 = Receta("Hamburguesa", 1, ingredientes, procedimientos)

precio_total = object1.calcular_precio()

print( f"El precio total de la receta es: {precio_total}")
print("")