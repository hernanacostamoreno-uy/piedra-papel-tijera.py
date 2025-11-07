


nombre1 = input("Nombre P1: ")
nombre2 = input("Nombre P2: ")



jugador1 = input(f"Hola {nombre1}, ¿qué eliges? piedra, papel o tijera:  ").lower()
jugador2 = input(f"Hola {nombre2}, ¿qué eliges? piedra, papel o tijera:  ").lower()

opciones_validas = ["piedra", "papel", "tijera"]

if jugador1 not in opciones_validas or jugador2 not in opciones_validas:
    print("Error: solo se puede elegir piedra, papel o tijera.")

else:

 condicion1 = jugador1 == "piedra" and jugador2 == "tijera"
 condicion2 = jugador1 == "papel" and jugador2 == "piedra"
 condicion3 = jugador1 == "tijera" and jugador2 == "papel"



 if jugador1 == jugador2: 
    print("Ha sido un empate")
 elif condicion1 or condicion2 or condicion3:
  print("ha ganado:", nombre1)
 else:
  print("ha ganado:", nombre2)
