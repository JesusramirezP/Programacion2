'''
Aplicación para tienda 
Version v2

Que incluye;
    -Ciclos, repeticiones, bucles
   

Que problemas tiene esta versión (v3): BUGS
    10. El nombre del producto acepta más de 20 caracteres, lo cual puede ser un problema de seguridad. Se soluciona en la versión 4
        - El nombre del producto debe tener MÁXIMO 20 caracteres
    11. El sistema permita comprar SOLAMENTE 1 producto. Deberían ser la cantidad de productos que el cliente quiera comprar. 
        El cliente debería poder comprar N productos
        Se soluciona en la versión 4
'''


el_nombre_tiene_error = True    #trabajo en clase
while el_nombre_tiene_error == True:    #Solucion al BUG 9
    print("Ingrese el nombre del producto que va a comparar: ")
    nombre_del_producto = input()
    if nombre_del_producto == "":   #Solucion al BUG Numero 1
        print("ERROR: El nombre del producto no puede ser vacio")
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


