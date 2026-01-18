import funciones
opcion=input("Escribe iniciar para empezar el juego o salir para finalizar: ") 
while opcion=="iniciar":
    print("nivel del juego: ")
    print("1.- Facil")
    print("2.- Medio")
    print("3.- Dificil")
    nivel=int(input("Selecciona el nivel: "))
    match nivel:
        case 1:
            print("="*30)
            print("\n Bienvenido al juego del impostor \n")
            print("="*30+"\n")
            funciones.iniciar()
            impostor,palabra=funciones.rolesfacil()
            funciones.rondasfacil(impostor,palabra)
            print("\n"*5)
            break
        case 2:
            print("="*30)
            print("\n Bienvenido al juego del impostor \n")
            print("="*30+"\n")
            funciones.iniciar()
            impostor,palabra=funciones.roles()
            funciones.rondasMedio(impostor,palabra)
            print("\n"*5)
            break

        case 3:
            print("="*30)
            print("\n Bienvenido al juego del impostor \n")
            print("="*30+"\n")
            funciones.iniciar()
            impostor,palabra=funciones.roles()
            funciones.rondasDificil(impostor,palabra)
            print("\n"*5)
            break
    opcion=input("Escribe iniciar para empezar el juego o salir para finalizar: ") 









    
print("\n"*5)
print("GRACIAS POR JUGAR")
