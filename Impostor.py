import funciones
opcion=input("Escribe iniciar para empezar el juego o salir para finalizar: ") 
while opcion=="iniciar":
    print("="*30)
    print("\n Bienvenido al juego del impostor \n")
    print("="*30+"\n")
    funciones.iniciar()
    impostor,palabra=funciones.roles()
    funciones.rondas()
    funciones.votacion(impostor,palabra)
    print("\n"*5)
    opcion=input("Escribe iniciar para emprezar el juego o salir para finalizar: ") 
print("\n"*5)
print("GRACIAS POR JUGAR")
