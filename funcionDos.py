# Lista vacía para almacenar jugadores
jugadores_tenis = []

def registrar_jugadores():
    cantidad_maxima = 10
    contador = 0
    
    while(contador < cantidad_maxima):
        print(f"\n=== Registro del jugador {contador+1} de {cantidad_maxima} ===")
        id_jugador = int(input("Ingrese el ID: "))
        nombre = input("Ingrese el nombre: ")
        pais = input("Ingrese el país: ")
        edad = int(input("Ingrese la edad: "))
        
        # Lista de partidos ganados (el usuario digita varios números separados por comas)
        partidos = input("Ingrese los partidos ganados separados por comas: ")
        partidos_ganados = [int(x) for x in partidos.split(",")]
        
        estado = input("Ingrese el estado (ACTIVO/LESIONADO): ").upper()
        
        # Crear diccionario del jugador
        jugador = {
            "id": id_jugador,
            "nombre": nombre,
            "pais": pais,
            "edad": edad,
            "partidosGanados": partidos_ganados,
            "estado": estado
        }
        
        # Agregar a la lista
        jugadores_tenis.append(jugador)
        contador += 1
    
    print("\nRegistro completado exitosamente ✅ (10 jugadores registrados)")


def mostrar_jugadores():
    print("\n=== Lista de jugadores registrados ===")
    for jugador in jugadores_tenis:
        print(f"ID: {jugador['id']}, Nombre: {jugador['nombre']}, País: {jugador['pais']}, "
              f"Edad: {jugador['edad']}, Partidos Ganados: {jugador['partidosGanados']}, Estado: {jugador['estado']}")


def ordenar_por_partidos():
    print("\n=== Jugadores ordenados por partidos ganados (menor a mayor) ===")
    jugadores_ordenados = sorted(jugadores_tenis, key=lambda j: sum(j["partidosGanados"]))
    for jugador in jugadores_ordenados:
        print(f"Nombre: {jugador['nombre']}, Total Ganados: {sum(jugador['partidosGanados'])}")


def menu_principal():
    # Primero registrar los 10 jugadores
    registrar_jugadores()
    
    while True:
        print("\n=== Gestionar jugadores de tenis ===")
        print("1. Mostrar todos los jugadores")
        print("2. Ordenar jugadores por cantidad de partidos ganados")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mostrar_jugadores()
        elif opcion == "2":
            ordenar_por_partidos()
        elif opcion == "3":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida, intente nuevamente.")
