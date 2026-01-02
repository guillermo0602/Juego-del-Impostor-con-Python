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
    while True:
        try:
            numJugadores=int(input("Numero de jugadores(minimo 3): "))
            if numJugadores<3:
                print("Debes ser minimo 3 jugadores: ")
                continue
            break
        except ValueError:
            print("ingresa un numero valido")

    for i in range(numJugadores):
        nombre=input("Ingresa un nombre: ")
        Jugadores.append(nombre)

def roles():
    impostor=random.choice(Jugadores)
    palabra=random.choice(list(Diccionario.keys()))
    for i in Jugadores:
        print("\n"*3)
        input(f"{i} presiona enter para ver tu rol...")
        if i!=impostor:
            print(f"{i} tu rol es TRIPULANTE ")
            print(f"{i} la palabra secreta es {palabra}")
        else:
            print(f"{i} eres el IMPOSTOR")
        input("Pulsa enter para borrar la pantalla")
        print("\n"*25)
    return impostor,palabra

def rondas():
    palabrasecreta={j: [] for j in Jugadores}
    ronda=3
    for i in range(ronda):
        print("="*30)
        print(f"\n  Ronda {i+1} ")
        print("="*30)
        for j in Jugadores:
            print("-"*30)
            palabra=input(f"{j} ingresa una palabra: ")
            print("-"*30)
            palabrasecreta[j].append(palabra)
            print("\n"*4)
    for jugador,palabras in palabrasecreta.items():
        print(f"\n{jugador} escribio: {palabras} ")
    
def votacion(impostor,palabra):
    correcto=0
    incorrecto=0
    for i in Jugadores:
        while True:
            print("\n"*3)
            eliminar=input(f"{i} quien es el IMPOSTOR: ")
            print("\n"*3)
            if eliminar==i:
                print("No puedes votarte a ti mismo")
                continue
            if eliminar not in Jugadores:
                print("El jugador no existe")
                continue
            if eliminar==impostor:
                correcto+=1
            elif eliminar!=impostor:
                incorrecto+=1
            else:
                input(f"El jugador ingresado no existe, vuelve a untentar: ")
                continue
            break
    if correcto>incorrecto:
        print(f"GANAN LOS TRIPULANTES, el impostor era {impostor}")
        print(f"La palabra secreta era: {palabra}")
    else:
        print(f"GANA EL IMPOSTOR, el impostor era {impostor}")
        print(f"La palabra secreta era: {palabra}")
