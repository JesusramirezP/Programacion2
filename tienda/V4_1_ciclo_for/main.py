'''
Aplicación para tienda 
Version v4_1

Que incluye;
    - En esta versión se pueden comprar N (muchos - varios) productos
    - Solución a los bugs 10 y 11
   

Que problemas tiene esta versión (v4_1): BUGS
    12. El cliente NO SABE cuantos productos va a llevar
'''


print("Ingrese la cantidad de productos que va a llevar")
cuantos_productos = input()
cuantos_productos = int(cuantos_productos)
valor_total_compra = 0


#El ciclo for-range se utiliza cuando se sabe cuantas veces se va a repetir
for i in range(cuantos_productos):
    print(f"----------------- Ingrese los datos del producto {i + 1}:  -----------------")


    el_nombre_tiene_error = True    #trabajo en clase
    while el_nombre_tiene_error == True:    #Solucion al BUG 9
        print("Ingrese el nombre del producto que va a comparar: ")
        nombre_del_producto = input()
        if nombre_del_producto == "":   #Solucion al BUG Numero 1
            print("ERROR: El nombre del producto no puede ser vacio")
        else:
            if len(nombre_del_producto) > 20: #Solución al BUG número 10
                    print("ERROR: El nombre del producto no puede tener más de 20 caracteres")
            else:
                el_nombre_tiene_error = False

    el_precio_es_negativo = True       #Trabajo individual 
    while el_precio_es_negativo ==True:     #Solucion al BUG 9
        el_precio_tiene_error = True    #Trabajo individual
        while el_precio_tiene_error == True:
            print("Ingrese el precio del producto que va a comprar: ")
            precio_del_producto = input()
            if precio_del_producto == "":   #Solucion al BUG Numero 2
                print("ERROR: El precio del producto no puede ser vacio")
            else: 
                el_precio_tiene_error = False

        precio_del_producto = float(precio_del_producto)
        if precio_del_producto < 0: #Solucion al BUG Numero 5
            print("ERROR: El precio del producto no puede ser negativo")
        else:
            el_precio_es_negativo = False


    el_descuento_es_errado = True   #Trabajo individual 
    while el_descuento_es_errado == True:   #Solucion al BUG 9
        el_descuento_es_negativo = True     #Trabajo individual
        while el_descuento_es_negativo == True:
            print("Ingrese el descuento del producto: ")
            descuento = input()
            if descuento == "": #Solucion al BUG Numero 6
                descuento = "0"

            descuento = float(descuento)
            if descuento < 0:   #Solucion al BUG Numero 7
                print("ERROR: El descuento del producto no puede ser negativo")
            else:
                el_descuento_es_negativo = False

        if precio_del_producto < descuento: #Solucion al BUG Numero 8
            print("ERROR: El descuento no puede superar el valor del producto")
        else:
            el_descuento_es_errado = False

    precio_final_del_producto = precio_del_producto - descuento
    #output
    print(f"El producto que quiere compara se llama: {nombre_del_producto} y tiene un precio de {precio_final_del_producto}")
    valor_total_compra = valor_total_compra + precio_final_del_producto

print(f"El valor total de la compra es: {valor_total_compra}")
print("Gracias por su compra")
