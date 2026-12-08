"""
Proyecto: Piedra, Papel o Tijera (Versión Final - Paso 2)
Materia: Lógica de Programación - UIDE
Descripción: Programa en consola con validación de entradas (while),
             evaluación de reglas (if/elif/else), historial cronológico (for)
             y cálculo de estadísticas de sesión.
"""

import random

# Lista de opciones válidas del juego (mantenida desde Paso 1)
OPCIONES = ["piedra", "papel", "tijera"]

# Diccionario de reglas: la clave vence al valor asociado
REGLAS_VICTORIA = {
    "piedra": "tijera",
    "papel": "piedra",
    "tijera": "papel"
}


def mostrar_menu():
    """Muestra las opciones principales del sistema en consola."""
    print("\n=== JUEGO: PIEDRA, PAPEL O TIJERA ===")
    print("1. Jugar una ronda")
    print("2. Ver estadísticas e historial")
    print("3. Salir")


def validar_jugada():
    """
    Solicita y valida jugada_usuario mediante un bucle while.
    Maneja entradas erróneas o contradictorias sin detener el programa.
    """
    while True:
        jugada_usuario = input("Elige piedra, papel o tijera (o 'salir'): ").lower().strip()
        if jugada_usuario == "salir":
            return None
        if jugada_usuario in OPCIONES:
            return jugada_usuario
        print(f"[Error]: '{jugada_usuario}' no es válida. Intenta de nuevo.")


def determinar_ganador(jugada_usuario, jugada_cpu):
    """
    Aplica estructuras condicionales para evaluar el resultado de la ronda.
    Retorna: 'usuario', 'cpu' o 'empate'.
    """
    if jugada_usuario == jugada_cpu:
        return "empate"
    elif REGLAS_VICTORIA[jugada_usuario] == jugada_cpu:
        return "usuario"
    else:
        return "cpu"


def mostrar_estadisticas(historial, victorias_usuario, victorias_cpu, empates, racha_maxima):
    """
    Recorre la lista historial con un bucle 'for' y muestra el resumen de la sesión.
    """
    print("\n---------------------------------------------")
    print("RESUMEN Y ESTADÍSTICAS DE LA SESIÓN")
    print("---------------------------------------------")

    total_partidas = len(historial)
    if total_partidas == 0:
        print("Aún no se han jugado rondas en esta sesión.")
        print("---------------------------------------------")
        return

    efectividad = (victorias_usuario / total_partidas) * 100

    print(f"Total de rondas jugadas : {total_partidas}")
    print(f"Victorias Usuario       : {victorias_usuario}")
    print(f"Victorias CPU           : {victorias_cpu}")
    print(f"Empates                 : {empates}")
    print(f"Mejor racha de victorias: {racha_maxima}")
    print(f"Efectividad del jugador : {efectividad:.1f}%")

    print("\nDetalle cronológico de rondas:")
    # Bucle for para recorrer cada ronda guardada en el historial
    for indice, registro in enumerate(historial, start=1):
        print(f"  Ronda {indice}: Tú [{registro['usuario']}] vs CPU [{registro['cpu']}] -> {registro['resultado']}")
    print("---------------------------------------------")


def iniciar_juego():
    """Controla el ciclo principal del programa y el estado de las partidas."""
    historial = []
    victorias_usuario = 0
    victorias_cpu = 0
    empates = 0
    racha_actual = 0
    racha_maxima = 0

    # Bucle principal del menú
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-3): ").strip()

        if opcion == "1":
            jugada_usuario = validar_jugada()
            if jugada_usuario is None:
                print("Volviendo al menú principal...")
                continue

            jugada_cpu = random.choice(OPCIONES)
            resultado = determinar_ganador(jugada_usuario, jugada_cpu)

            print(f"\nTú elegiste: {jugada_usuario} | CPU eligió: {jugada_cpu}")

            # Actualización de contadores y racha máxima
            if resultado == "usuario":
                victorias_usuario += 1
                racha_actual += 1
                if racha_actual > racha_maxima:
                    racha_maxima = racha_actual
                etiqueta_resultado = "GANASTE"
                print(f"¡Resultado: {etiqueta_resultado}! (Racha actual: {racha_actual})")
            elif resultado == "cpu":
                victorias_cpu += 1
                racha_actual = 0
                etiqueta_resultado = "PERDISTE"
                print(f"Resultado: {etiqueta_resultado}. La racha vuelve a 0.")
            else:
                empates += 1
                etiqueta_resultado = "EMPATE"
                print(f"Resultado: {etiqueta_resultado}.")

            # Guardar los datos de la ronda en la lista historial
            historial.append({
                "usuario": jugada_usuario,
                "cpu": jugada_cpu,
                "resultado": etiqueta_resultado
            })

        elif opcion == "2":
            mostrar_estadisticas(
                historial,
                victorias_usuario,
                victorias_cpu,
                empates,
                racha_maxima
            )

        elif opcion == "3":
            mostrar_estadisticas(
                historial,
                victorias_usuario,
                victorias_cpu,
                empates,
                racha_maxima
            )
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida. Por favor ingresa 1, 2 o 3.")


if __name__ == "__main__":
    iniciar_juego()