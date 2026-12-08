# Proyecto: Torneo de Piedra, Papel o Tijera (Paso 2 - Parte 1)
# Materia: Lógica de Programación

import random

OPCIONES_VALIDAS = ("piedra", "papel", "tijera")

def obtener_jugada_usuario():
    """Valida la entrada del usuario mediante un bucle while."""
    while True:
        entrada = input("\nElige (piedra / papel / tijera) o 'salir': ").lower().strip()
        if entrada == "salir":
            return None
        if entrada in OPCIONES_VALIDAS:
            return entrada
        print(f"[Error]: '{entrada}' no es válido. Intenta nuevamente.")

def ejecutar_programa():
    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Jugar ronda")
        print("2. Salir")
        opcion = input("Selecciona una opción (1-2): ").strip()

        if opcion == "1":
            jugada = obtener_jugada_usuario()
            if jugada is None:
                continue
            cpu = random.choice(OPCIONES_VALIDAS)
            print(f"Tú: {jugada} | CPU: {cpu}")
        elif opcion == "2":
            print("Programa finalizado.")
            break
        else:
            print("[Advertencia]: Opción no reconocida.")

if __name__ == "__main__":
    ejecutar_programa()