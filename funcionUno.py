# Registro y Login con 3 intentos

# Estructura para guardar usuarios
usuarios = {}

def registrar_usuario(correo, contraseña):
    if correo in usuarios:
        print("El correo ya está registrado.")
    else:
        usuarios[correo] = contraseña
        print("Usuario registrado exitosamente.")

def validar_credenciales(numero_intentos):
    contador = 0
    while(contador < numero_intentos):
        correo = input("Ingrese su correo: ")
        contraseña = input("Ingrese su contraseña: ")
        
        if(correo in usuarios and usuarios[correo] == contraseña):
            print("Login exitoso")
            # Aquí podrías continuar con el menú
            return True
        else:
            contador += 1
            intentos_restantes = numero_intentos - contador
            if(intentos_restantes > 0):
                print("Credenciales incorrectas. Intentos restantes:", intentos_restantes)
            else:
                print("Cuenta bloqueada temporalmente")
                return False

