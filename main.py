from misfunciones import calcular_total,  aplicar_descuento

print("Hello World")
print("Welcome to the world of programming..")

#Ejemplo de uso de funciones
precio = 10
cantidad = 5
descuento = 0.2

total = calcular_total(precio,cantidad)
total_descuento = aplicar_descuento(total,descuento)

print("Total sin descuento", total)

print("Toal con descuento",total_descuento)