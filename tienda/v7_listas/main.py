from typing import List
from producto import Producto

# Lista = arreglo = Collección
lista_productos: list[Producto] = [ ]

#--------------Funciones--------------

def agregar_producto():
    continuar_llevando_productos = True
    i = 0
    while continuar_llevando_productos == True:
        print(f"----------------- Ingrese los datos del producto {i + 1}:  -----------------")

        el_nombre_tiene_error = True    
        while el_nombre_tiene_error == True:    
            nombre_producto = input("Ingrese el nombre del producto: ")
            if(nombre_producto == ""):
                print("ERROR: El nombre del producto no puede ser vacio")
            else:
                if len(nombre_producto) > 20: #Solución al BUG número 10
                        print("ERROR: El nombre del producto no puede tener más de 20 caracteres")
                else:
                    el_nombre_tiene_error = False

                    el_precio_es_negativo = True        
                    while el_precio_es_negativo ==True:
                        el_precio_tiene_error = True    
                        while el_precio_tiene_error == True:     
                            precio_producto = input("Ingrese el precio del producto: ")
                            if precio_producto == "":   
                                print("ERROR: El precio del producto no puede ser vacio")
                            else: 
                                el_precio_tiene_error = False
                        
                        try:   
                            precio_producto = float(precio_producto)
                            if precio_producto < 0: 
                                print("ERROR: El precio del producto no puede ser negativo")
                            else:
                                el_precio_es_negativo = False

                                el_descuento_es_errado = True    
                                while el_descuento_es_errado == True:
                                    el_descuento_es_negativo = True     
                                    while el_descuento_es_negativo == True:
                                        descuento_producto = input("Ingrese el descuento del producto: ")
                                        if descuento_producto == "": 
                                            descuento_producto = "0"
                                        try:    
                                            descuento_producto = float(descuento_producto)
                                            if descuento_producto < 0:  
                                                print("ERROR: El descuento del producto no puede ser negativo")
                                            else:
                                                el_descuento_es_negativo = False
                                            if precio_producto < descuento_producto: 
                                                print("ERROR: El descuento no puede superar el valor del producto")
                                                el_descuento_es_negativo = True
                                            else:
                                                el_descuento_es_errado = False
                                                producto = Producto() # Creo el objeto producto a partir de la clase Producto
                                                producto.nombre = nombre_producto
                                                producto.precio = precio_producto
                                                producto.descuento = descuento_producto
                                                lista_productos.append(producto)

                                                i = i + 1
                                                print("Desea llevar otro producto? s/n: ")
                                                desea_llevar_otro_producto = input()
                                                                
                                                if(desea_llevar_otro_producto != "s" and desea_llevar_otro_producto != "n"):
                                                    print("Solo puede ingresar las opciones s o n")
                                                else:
                                                    if desea_llevar_otro_producto == "n":
                                                        continuar_llevando_productos = False
                                        except:
                                                print("ERROR: Para el descuento del producto por favor ingrese sólo números")
                        except:
                            print("ERROR: Para el precio del producto por favor ingrese sólo números")


def mostrar_total_venta():
    total_venta = 0
    for producto in lista_productos:
        total_producto = producto.precio - producto.descuento 
        total_venta = total_venta + total_producto
    print(f"El total de la venta es: {total_venta}")


def mostrar_productos():
    lista_productos.sort(key=lambda producto: producto.precio, reverse=True)
    for producto in lista_productos:
        print(f"{producto.nombre}: $ {producto.precio}")


def consultar_producto_mas_costoso():
    producto_mas_costoso = max(lista_productos, key=lambda producto: producto.precio)
    print(f"El producto más costos es: {producto_mas_costoso.nombre} con un precio de $ {producto_mas_costoso.precio}")


def buscar_producto():
    continuar_buscando_productos = True
    while continuar_buscando_productos == True:
        nombre_buscar_tiene_error = True   
        while nombre_buscar_tiene_error == True: 
            producto_a_buscar = input("Ingrese el nombre del producto a buscar: ")
            if producto_a_buscar == "":   
                print("ERROR: El nombre del producto no puede ser vacio")
            else:
                if len(producto_a_buscar) > 20: #Solución al BUG número 10
                        print("ERROR: El nombre del producto no puede tener más de 20 caracteres")
                else:
                    nombre_buscar_tiene_error = False
                    producto_encontrado = None
                    for producto in lista_productos:
                        if(producto.nombre == producto_a_buscar):
                            producto_encontrado = producto
                    
                    if producto_encontrado == None:
                        print("Producto no encontrado")
                    else:
                        print(f"Producto: {producto_encontrado.nombre}: ${producto_encontrado.precio}")

                    validacion_buscar_producto = True
                    while validacion_buscar_producto == True:
                        print("Desea buscar otro producto? s/n: ")
                        desea_buscar_otro_producto = input()
                                        
                        if(desea_buscar_otro_producto != "s" and desea_buscar_otro_producto != "n"):
                            print("Solo puede ingresar las opciones s o n")
                        else:
                            validacion_buscar_producto = False
                            if desea_buscar_otro_producto == "n":
                                continuar_buscando_productos = False
                                

def main():
    continuar = True    
    while continuar == True:
        print("...... Menú de opciones ......")
        print("1. Agregar producto")
        print("2. Mostrar el total de la venta")
        print("3. Mostrar todos los productos ordenados por precio")
        print("4. Consultar el producto más costoso")
        print("5. Buscar producto")
        print("6. Salir")
        opcion = input("Ingrese la oipción: ")
        if opcion == "1":
            agregar_producto()
        if opcion == "2":
            mostrar_total_venta()
        if opcion == "3":
            mostrar_productos()
        if opcion == "4":
            consultar_producto_mas_costoso()
        if opcion == "5":
            buscar_producto()
        if opcion == "6":
            continuar = False


if __name__ == "__main__":
    main()