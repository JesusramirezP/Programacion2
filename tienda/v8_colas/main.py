from tienda import Tienda
from usuario import Usuario


def main():
    tienda = Tienda()

    while True:
        print("1. Registrar usuario ala cola")
        print("2. Atender un usuario")
        print("3. Consultar el usuario que sigue en la cola")
        print("4. Consultar toda la cola")
        print("5. Salir")
        opcion = input("Digite una opcion: ")
        if opcion == "1":
            nombre = input("Ingrese nombre: ")
            tipo_tramite = input("selecciona un tramite: 0:Viene a comprar (compras) de contado, 1: Viene a pagar una deuda, 2: Viene a pedir credito (fiado)")
            monto_transaccion = float(input("Ingrese monto de la transaccion"))
            usuario = Usuario()
            usuario.nombre = nombre
            usuario.tipo_tramite = tipo_tramite
            usuario.monto_transaccion = monto_transaccion
            tienda.encolar_usuario(usuario)

        if opcion == "2":
            tienda.atender_siguiente_usuario()

        if opcion == "3":
            tienda.consultar_siguiente_usuario()

        if opcion == "4":
            tienda.consultar_cola_de_usuarios()

        if opcion == "5":
            break
        

if __name__ == "__main__":
    main()