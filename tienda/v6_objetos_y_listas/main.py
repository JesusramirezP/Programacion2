"""
    - Se agrega un nevo producto aparte de lo que se vio en la clase
    - BUG en la ejecucion de esta aplicacion, no se tuvo encuenta al final de la compara 
      el descuento, se corrige y se obtiene el valor real
"""

from producto import Producto

#Ya puedo crear objetos, también conocidos como instancias creadas con la clase producto
producto_1 = Producto()
producto_1.nombre = "zapatos"
producto_1.precio = 100

producto_2 = Producto()
producto_2.nombre = "camisa"
producto_2.precio = 300
producto_2.descuento = 50

producto_3 = Producto() # Trabajo individual
producto_3.nombre = "pantalon"
producto_3.precio = 400
producto_3.descuento = 20


total_de_la_compra = producto_1.precio + (producto_2.precio - producto_2.descuento) + (producto_3.precio - producto_3.descuento)    # Se agrega a la formula el descuento

print(f"El total de la compra es: {total_de_la_compra}")