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
    pista_impostor=Diccionario[palabra]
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

def rolesfacil():
    impostor=random.choice(Jugadores)
    palabra=random.choice(list(Diccionario.keys()))
    pista_impostor=Diccionario[palabra]
    for i in Jugadores:
        print("\n"*3)
        input(f"{i} presiona enter para ver tu rol...")
        if i!=impostor:
            print(f"{i} tu rol es TRIPULANTE ")
            print(f"{i} la palabra secreta es {palabra}")
        else:
            print(f"{i} eres el IMPOSTOR")
            print(f"Tu pista es: {pista_impostor}")
        input("Pulsa enter para borrar la pantalla")
        print("\n"*25)
    return impostor,palabra


def rondasGenericas(impostor,palabra,ronda):
    palabrasecreta={j: [] for j in Jugadores}
    ronda=3
    for i in range(ronda):
        print("="*30)
        print(f"\n  Ronda {i+1} ")
        print("="*30)
        for j in Jugadores:
            print("-"*30)
            frase=input(f"{j} ingresa una palabra: ")
            print("-"*30)
            palabrasecreta[j].append(frase)
            print("\n"*4)

        eliminado=votacion(impostor,palabra)
        Jugadores.remove(eliminado)
        print(f"El jugador eliminado es: {eliminado}")
        if eliminado==impostor:
            print(f"GANAN los tripulantes, el impostor era: {impostor}")
            print(f"La palabra secreta era: {palabra}")
            return
    
        if len(Jugadores)<=2:
            print(f"GANA el impostor, el impostor era: {impostor}")
            print(f"La palabra secreta era: {palabra}")
            return
    
    print(f"GANA el impostor, el impostor era: {impostor}")
    print(f"La palabra secreta era: {palabra}")
    

def rondasfacil(impostor,palabra):
    return rondasGenericas(impostor,palabra,6)

def rondasMedio(impostor,palabra):
    return rondasGenericas(impostor,palabra,3)

def rondasDificil(impostor,palabra):
    return rondasGenericas(impostor,palabra,2)
    
def votacion(impostor,palabra):
    votos={j:0 for j in Jugadores}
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
            votos[eliminar]+=1
            break
    
    max_votos=max(votos.values())
    candidatos=[j for j, v in votos.items() if v==max_votos]
    elegido=candidatos[0]
        
    print(f"El jugador mas votado fue: {elegido}")
    return elegido
