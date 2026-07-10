from funcionUno import registrar_usuario, validar_credenciales
from funcionDos import menu_principal

def main():
    # Flujo del programa
    print("=== Registro de usuario ===")
    correo_registro = input("Ingrese su correo: ")
    contraseña_registro = input("Ingrese su contraseña: ")
    registrar_usuario(correo_registro, contraseña_registro)

    print("\n=== Login ===")
    if validar_credenciales(3):
        # Si el login es exitoso, se abre el menú de jugadores
        menu_principal()
    else:
        print("No se pudo iniciar sesión. Programa finalizado.")

# Punto de entrada
if __name__ == "__main__":
    main()
