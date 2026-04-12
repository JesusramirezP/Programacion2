'''
Aplicación para tienda 
Version v2

Que incluye;
    -Ciclos, repeticiones, bucles
   

Que problemas tiene esta versión (v3): BUGS
    1. 
'''


el_nombre_tiene_error = True
while el_nombre_tiene_error == True:
    print("Ingrese el nombre del producto que va a comparar: ")
    nombre_del_producto = input()
    if nombre_del_producto == "":   #Solucion al BUG Numero 1
        print("ERROR: El nombre del producto no puede ser vacio")
    else:
        el_nombre_tiene_error = False

#output
print("Ingrese el precio del producto que va a comprar: ")

#input + variable
precio_del_producto = input()
if precio_del_producto == "":   #Solucion al BUG Numero 2
    print("ERROR: El precio del producto no puede ser vacio")

else: 
    precio_del_producto = float(precio_del_producto)
    if precio_del_producto < 0: #Solucion al BUG Numero 5
        print("ERROR: El precio del producto no puede ser negativo")
    else:
        #output
        print("Ingrese el descuento del producto: ")
        #input
        descuento = input()
        if descuento == "": #Solucion al BUG Numero 6
            descuento = "0"

        descuento = float(descuento)
        if descuento < 0:   #Solucion al BUG Numero 7
            print("ERROR: El precio del producto no puede ser negativo")
        else:
            if precio_del_producto < descuento: #Solucion al BUG Numero 8
                print("ERROR: El descuento no puede superar el valor del producto")
            else:
                precio_final_del_producto = precio_del_producto - descuento

                #output
                print(f"El producto que quiere compara se llama: {nombre_del_producto} y tiene un precio de {precio_final_del_producto}")


