# Proyecto: Piedra, Papel o Tijera (Avance Paso 1)
# Materia: Lógica de Programación

import random

OPCIONES = ["piedra", "papel", "tijera"]

def mostrar_menu():
    print("\n=== JUEGO: PIEDRA, PAPEL O TIJERA ===")
    print("1. Jugar una ronda")
    print("2. Salir")

def iniciar_avance():
    mostrar_menu()
    opcion = input("Selecciona una opción (1-2): ")
    
    if opcion == "1":
        jugada_usuario = input("Elige piedra, papel o tijera: ").lower().strip()
        jugada_cpu = random.choice(OPCIONES)
        print(f"Tú elegiste: {jugada_usuario} | CPU eligió: {jugada_cpu}")
        print("Lógica de ganador en desarrollo para el Paso 2...")
    elif opcion == "2":
        print("Saliendo del programa...")
    else:
        print("Opción no válida.")

if __name__ == "__main__":
    iniciar_avance()