
# Importamos el módulo random para realizar elecciones aleatorias
import random

# Mensajes de bienvenida e indicaciones para el jugador
print("Bienvenido al Juego de piedra papel o tijera")
print("Importante: escribe todas tus respuestas en minúsculas.")

# Inicializamos la variable en "si" para comenzar la primera ronda
jugar_de_nuevo = "si"

# Ciclo principal que permite jugar varias rondas
while jugar_de_nuevo == "si" or jugar_de_nuevo == "sí" or jugar_de_nuevo == "s":

    # Solicitamos la elección del jugador
    jugador = input("Elige una opcion [piedra, papel, tijera]: ")

    # El ciclo se repite mientras la opción ingresada no sea válida
    # El operador and permite comprobar las tres condiciones
    while jugador != "piedra" and jugador != "papel" and jugador != "tijera":
        print("La opcion no es válida, intente nuevamente")
        jugador = input("Elige una opcion [piedra, papel, tijera]: ")

    # random.choice selecciona al azar un elemento de la lista
    # La opción seleccionada se guarda en la variable computadora
    computadora = random.choice(["piedra", "papel", "tijera"])

    # Mostramos las elecciones de ambos participantes
    print("Tu elegiste:", jugador)
    print("La computadora eligió:", computadora)

    # Si las dos elecciones son iguales, se produce un empate
    if jugador == computadora:
        print("Resultado: Empate!")

    # Comprobamos las tres combinaciones en las que el jugador gana
    # and une las dos elecciones necesarias para cada combinación
    # or permite que se cumpla cualquiera de las tres combinaciones
    elif (
        (jugador == "piedra" and computadora == "tijera")
        or (jugador == "papel" and computadora == "piedra")
        or (jugador == "tijera" and computadora == "papel")
    ):
        print("Resultado: Has Ganado!")

    # Si no existe un empate ni una victoria, el jugador pierde
    else:
        print("Resultado: Has perdido!")

    # Preguntamos al jugador si desea continuar jugando
    jugar_de_nuevo = input("¿Quieres jugar otra ronda? (si/no): ")

    # not in comprueba si la respuesta no está dentro de la lista
    # Si la respuesta es incorrecta, se vuelve a solicitar
    while jugar_de_nuevo not in ["si", "sí", "s", "no", "n"]:
        print("Esa respuesta no está bien hecha, escribe si o no.")
        jugar_de_nuevo = input("¿Quieres jugar otra ronda? (si/no): ")

    # Si el jugador responde "no" o "n", se termina el ciclo principal
    # break permite salir inmediatamente del ciclo
    if jugar_de_nuevo == "no" or jugar_de_nuevo == "n":
        break

# Este mensaje se muestra al finalizar el ciclo principal
print("¡Gracias por jugar! ¡Hasta luego!")
