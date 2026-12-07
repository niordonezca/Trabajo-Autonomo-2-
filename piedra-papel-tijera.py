
import random

print("Bienvenido al Juego de piedra papel o tijera")
print("Importante: escribe todas tus respuestas en minúsculas.")
jugar_de_nuevo = "si"

while jugar_de_nuevo == "si" or jugar_de_nuevo == "sí" or jugar_de_nuevo == "s":
  jugador = input("Elige una opcion [piedra, papel, tijera]: ")

  while jugador != "piedra" and jugador != "papel" and jugador != "tijera":
    print("La opcion no es válida, intenta de nuevo")
    jugador = input("Elige una opcion [piedra, papel, tijera]: ")

  computadora = random.choice(["piedra", "papel", "tijera"])
  print("Tu elegiste:", jugador)
  print("La computadora eligió:", computadora)

  if jugador == computadora:
    print("Resultado: Empate!")
  elif (
      (jugador == "piedra" and computadora == "tijera")
      or (jugador == "papel" and computadora == "piedra")
      or (jugador == "tijera" and computadora == "papel")
  ):
    print("Resultado: Has Ganado!")
  else:
    print("Resultado: Has perdido!")

  jugar_de_nuevo = input("¿Quieres jugar otra ronda? (si/no): ")

  while jugar_de_nuevo not in ["si", "sí", "s", "no", "n"]:
    print("Respuesta incorrecta solo responde si o no.")
    jugar_de_nuevo = input("¿Quieres jugar otra ronda? (si/no): ")

  if jugar_de_nuevo == "no" or jugar_de_nuevo == "n":
    break

print("¡Gracias por jugar! ¡Hasta luego!")