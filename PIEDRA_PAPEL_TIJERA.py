
# Importamos el módulo para realizar elecciones aleatorias
import random

# NUEVO - UNIDAD 4
# Tupla que almacena las opciones fijas del juego
opciones = ("piedra", "papel", "tijera")

# NUEVO - UNIDAD 4
# Diccionario para registrar las estadísticas del jugador
estadisticas = {
    "Victorias": 0,
    "Derrotas": 0,
    "Empates": 0
}

# NUEVO - UNIDAD 4
# Lista vacía para guardar los resultados de cada partida
historial = []

# Mensajes de bienvenida e indicaciones
print("Bienvenido al Juego de piedra papel o tijera")
print("Importante: escribe todas tus respuestas en minúsculas.")

# Inicializamos la variable para comenzar la primera ronda
jugar_de_nuevo = "si"

# Ciclo principal que permite jugar varias rondas
while jugar_de_nuevo == "si" or jugar_de_nuevo == "sí" or jugar_de_nuevo == "s":

    # Solicitamos la elección del jugador
    jugador = input("Elige una opcion [piedra, papel, tijera]: ")

    # Validamos que la opción ingresada sea correcta
    while jugador != "piedra" and jugador != "papel" and jugador != "tijera":
        print("La opcion no es válida")
        jugador = input("Elige una opcion [piedra, papel, tijera]: ")

    # NUEVO - UNIDAD 4
    # Seleccionamos aleatoriamente un elemento de la tupla
    computadora = random.choice(opciones)

    # Mostramos las elecciones de ambos participantes
    print("Tu elegiste:", jugador)
    print("La computadora eligió:", computadora)

    # Comprobamos si existe un empate
    if jugador == computadora:
        print("Resultado: Empate!")

        # Registramos el empate
        estadisticas["Empates"] += 1
        historial.append("Empate")

    # Comprobamos las tres combinaciones de victoria
    elif (
        (jugador == "piedra" and computadora == "tijera")
        or (jugador == "papel" and computadora == "piedra")
        or (jugador == "tijera" and computadora == "papel")
    ):
        print("Resultado: Has Ganado!")

        # Registramos la victoria
        estadisticas["Victorias"] += 1
        historial.append("Victoria")

    # Si no existe un empate ni una victoria, el jugador pierde
    else:
        print("Resultado: Has perdido!")

        # Registramos la derrota
        estadisticas["Derrotas"] += 1
        historial.append("Derrota")

    # Preguntamos si el jugador desea continuar
    jugar_de_nuevo = input("¿Quieres jugar otra ronda? (si/no): ")

    # Validamos la respuesta ingresada
    while jugar_de_nuevo not in ["si", "sí", "s", "no", "n"]:
        print("Esa respuesta no está bien hecha, escribe si o no.")
        jugar_de_nuevo = input("¿Quieres jugar otra ronda? (si/no): ")

    # Finalizamos el ciclo si el jugador decide salir
    if jugar_de_nuevo == "no" or jugar_de_nuevo == "n":
        break

# NUEVO - UNIDAD 4
# Mostramos el historial recorriendo la lista con un ciclo for
print("\n--- HISTORIAL DE PARTIDAS ---")

ronda = 1

for resultado in historial:
    print("Ronda", ronda, ":", resultado)
    ronda += 1

# NUEVO - UNIDAD 4
# Mostramos las estadísticas recorriendo el diccionario
print("\n--- ESTADÍSTICAS FINALES ---")

for clave, valor in estadisticas.items():
    print(clave, ":", valor)

# Mostramos la cantidad total de partidas realizadas
print("Total de partidas:", len(historial))

# Mensaje de despedida
print("\n¡Gracias por jugar! ¡Hasta luego!")

