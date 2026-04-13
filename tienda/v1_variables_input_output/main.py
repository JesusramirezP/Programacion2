'''
Aplicación para tienda 
Version v1

Que incluye;
    - Variables
        - input
        - output
        - Tipos de variables:
            - String (str) cadena de texto o cadena de caracteres. Ejemplo: "Hola", "precio es 50", "10"
            - Numericas (int): 5, 100, 134, -1234
            - Numericas float (float): 70.5, 83.1235
            - Boolean (bool): True or False
            - Objeto: Tipos personalizados
        - Operadores
            - + : suma
            - - : resta
            - * : multiplicacion
            - / : divicion

Que problemas tiene esta versión (v1): BUGS
    1. No valida que el nombre del producto NO sea vacío: Se resuelve en la v2
    2. No valida que el precio del producto NO sea vacío: Se resuelve en la v2
    3. No se valida que el precio del producto sea numérico* (No se resuelve en la versión 2, sino en una versión que contenga "Manejo de errores")
    4. No se valida que el descuento del producto sea numérico* (No se resuelve en la versión 2, sino en una versión que contenga "Manejo de errores")
    5. No se valida que el precio del producto sea positivo: Se resuelve en la v2
    6. Si el descuento es vacío, entonces no se debe aplicar descuento
    7. No se valida que el descuento del producto sea positivo: Se resuelve en la v2
    8. No se valida que el precio del producto sea menor o igual que el descuento del producto. Es decir, el descuento no puede superar el valor
        del producto: Se resuelve en la v2


'''


#output
print("Ingrese el nombre del producto que va a comparar: ")

#input
nombre_del_producto = input()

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


