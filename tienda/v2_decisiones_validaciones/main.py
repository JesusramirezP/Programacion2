'''
Aplicación para tienda 
Version v2

Que incluye;
    - Decisiones, validaciones
   

Que problemas tiene esta versión (v2): BUGS
    1. No valida que el nombre del producto No sea vacio: Se resuelve en la v2
    2. No valida que el precio del producto No sea vacio: Se resuelve en la v2
    3. No se valida que el precio del producto sea numerico* (No se resuelve en la version 2, si no en la version que contenga "Manejo de errores")
    4. No se valida que el descuento del producto sea numerico* (No se resuelve en la version 2, si no en la version que contenga "Manejo de errores")
    5. No se valida que el precio del producto sea positivo: Se resuelve en la v2
    6. No se valida que el descuento del producto sea positivo: se resuelve en la v2
    7. No se valida que el precio del producto sea menor o igual que el descuento. Es decir, el descuento no puede superar el valor del producto: se resuelve en la v2


'''


#output
print("Ingrese el nombre del producto que va a comparar: ")

#input
nombre_del_producto = input()
if nombre_del_producto == "":
    print("ERROR: El nombre del producto no puede ser vacio")
else:
    #output
    print("Ingrese el precio del producto que va a comprar: ")
    #input + variable
    precio_del_producto = input()
    precio_del_producto = float(precio_del_producto)

    #output
    print("Ingrese el descuento del producto: ")

    #input
    descuento = input()
    descuento = float(descuento)

    precio_final_del_producto = precio_del_producto - descuento


    #output
    print(f"El producto que quiere compara se llama: {nombre_del_producto} y tiene un precio de {precio_final_del_producto}")


