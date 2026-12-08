# Proyecto: Piedra, Papel o Tijera (Paso 2 - Avance 2)
# Materia: Lógica de Programación

import random

OPCIONES = ["piedra", "papel", "tijera"]
REGLAS_VICTORIA = {
    "piedra": "tijera",
    "papel": "piedra",
    "tijera": "papel"
}


def mostrar_menu():
    print("\n=== JUEGO: PIEDRA, PAPEL O TIJERA ===")
    print("1. Jugar una ronda")
    print("2. Salir")


def validar_jugada():
    """Valida que jugada_usuario esté dentro de OPCIONES usando un bucle while."""
    while True:
        jugada_usuario = input("Elige piedra, papel o tijera (o 'salir'): ").lower().strip()
        if jugada_usuario == "salir":
            return None
        if jugada_usuario in OPCIONES:
            return jugada_usuario
        print(f"[Error]: '{jugada_usuario}' no es válida. Intenta de nuevo.")


def determinar_ganador(jugada_usuario, jugada_cpu):
    """Evalúa quién gana la ronda comparando jugada_usuario contra jugada_cpu."""
    if jugada_usuario == jugada_cpu:
        return "empate"
    elif REGLAS_VICTORIA[jugada_usuario] == jugada_cpu:
        return "usuario"
    else:
        return "cpu"


def iniciar_juego():
    victorias_usuario = 0
    victorias_cpu = 0
    empates = 0
    racha_actual = 0

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-2): ").strip()

        if opcion == "1":
            jugada_usuario = validar_jugada()
            if jugada_usuario is None:
                continue

            jugada_cpu = random.choice(OPCIONES)
            resultado = determinar_ganador(jugada_usuario, jugada_cpu)

            print(f"\nTú elegiste: {jugada_usuario} | CPU eligió: {jugada_cpu}")

            if resultado == "usuario":
                victorias_usuario += 1
                racha_actual += 1
                print(f"¡GANASTE! (Racha actual: {racha_actual})")
            elif resultado == "cpu":
                victorias_cpu += 1
                racha_actual = 0
                print("PERDISTE. La racha vuelve a 0.")
            else:
                empates += 1
                print("EMPATE.")

        elif opcion == "2":
            print(f"\nMarcador -> Tú: {victorias_usuario} | CPU: {victorias_cpu} | Empates: {empates}")
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    iniciar_juego()