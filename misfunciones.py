#crear funciones propias para utilizarlas en futuros proyectos
def calcular_total(precio, cantidad):
    total = precio * cantidad
    return total


def aplicar_descuento(total, descuento):
    valor_descuento = total * descuento
    total_con_descuento = total - valor_descuento
    return total_con_descuento