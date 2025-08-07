#Desafio
#el nombre en la segunda solicitud
#lo ingresado por el usuario sea lowerCase de tal forma de comparar minúscula con minúscula.
#mas de 1 turno con el bucle while (de tres turnos o de cinco turnos)

nombre1 = input("¿Cómo se llamará el jugador 1?: ")
nombre2 = input("¿Cómo se llamará el jugador 2?: ")

turno = 1
total_turnos = 3

while turno <= total_turnos:
    print(f"\n--- Ronda {turno} de {total_turnos} ---")
    
    jugador1 = input(f"¡Hola {nombre1}! ¿Que eliges? ¿Piedra, papel o tijeras?: ").lower()
    jugador2 = input(f"¡Hola {nombre2}! ¿Que eliges? ¿Piedra, papel o tijeras?: ").lower()

    condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

    if jugador1 == jugador2:
        print("¡Ha sido un empate!")
    elif condicion1 or condicion2 or condicion3:
        print("Ha ganado:", nombre1)
    else:
        print("Ha ganado:", nombre2)

    turno += 1
    




