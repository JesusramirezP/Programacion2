'''
Aplicación para tienda 
Version v5

Que incluye;
    - Se resuelven los BUGS 3 y 4, validando que los valores sean numéricos
   

Que problemas tiene esta versión (v5): BUGS
    - No permite realizar cálculos en el futuro ni agregar más productos, ni eliminar productos
'''


continuar_llevando_productos = True
valor_total_compra = 0
i = 0
#El ciclo while se utiliza cuando NO se sabe cuantas veces se va a repetir
while continuar_llevando_productos == True:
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
        
        try:    #Solucion al BUG Numero 3
            precio_del_producto = float(precio_del_producto)
            if precio_del_producto < 0: #Solucion al BUG Numero 5
                print("ERROR: El precio del producto no puede ser negativo")
            else:
                el_precio_es_negativo = False
        except:
            print("ERROR: Para el precio del producto por favor ingrese sólo números")


    el_descuento_es_errado = True   #Trabajo individual 
    while el_descuento_es_errado == True:   #Solucion al BUG 9
        el_descuento_es_negativo = True     #Trabajo individual
        while el_descuento_es_negativo == True:
            print("Ingrese el descuento del producto: ")
            descuento = input()
            if descuento == "": #Solucion al BUG Numero 6
                descuento = "0"
            try:    #Solucion al BUG 4
                descuento = float(descuento)
                if descuento < 0:   #Solucion al BUG Numero 7
                    print("ERROR: El descuento del producto no puede ser negativo")
                else:
                    el_descuento_es_negativo = False
                if precio_del_producto < descuento: #Solucion al BUG Numero 8
                    print("ERROR: El descuento no puede superar el valor del producto")
                    el_descuento_es_negativo = True
                else:
                    el_descuento_es_errado = False
            except:
                print("ERROR: Para el descuento del producto por favor ingrese sólo números")

    precio_final_del_producto = precio_del_producto - descuento
    #output
    print(f"El producto que quiere compara se llama: {nombre_del_producto} y tiene un precio de {precio_final_del_producto}")
    valor_total_compra = valor_total_compra + precio_final_del_producto
    i = i + 1

    print("Desea llevar otro producto? s/n: ")
    desea_llevar_otro_producto = input()
                    
    if(desea_llevar_otro_producto != "s" and desea_llevar_otro_producto != "n"):
        print("Solo puede ingresar las opciones s o n")
    else:
        if desea_llevar_otro_producto == "n":
            continuar_llevando_productos = False

print(f"El valor total de la compra es: {valor_total_compra}")
print("Gracias por su compra")
