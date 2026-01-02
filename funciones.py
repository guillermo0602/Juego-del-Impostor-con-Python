import random
Diccionario={"Playa": "Piscina",
    "Cine": "Teatro",
    "Pizza": "Hamburguesa",
    "Avión": "Helicóptero",
    "Hospital": "Clínica",
    "Escuela": "Instituto",
    "Perro": "Gato",
    "Café": "Té",
    "Fútbol": "Baloncesto",
    "Verano": "Invierno",
    "Montaña": "Playa",
    "Tren": "Metro",
    "Libro": "Revista",
    "Zapatos": "Zapatillas",
    "Ordenador": "Tablet"
    }
Jugadores=[]
def iniciar():
    numJugadores=int(input("Numero de jugadores: "))

    for i in range(numJugadores):
        nombre=input("Ingresa un nombre: ")
        i=nombre
        Jugadores.append(i)
    print(Jugadores)

def roles():
    impostor=random.choice(Jugadores)
    palabra=random.choice(list(Diccionario.keys()))
    for i in Jugadores:
        input(f"{i} presiona enter para ver tu rol...")
        if i!=impostor:
            print(f"{i} tu rol es TRIPULANTE ")
            print(f"{i} la palabra secreta es {palabra}")
        else:
            print(f"{i} eres el IMPOSTOR")
        input("Pulsa enter para borrar la pantalla")
        print("\n"*25)

