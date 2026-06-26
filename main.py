# FUNCUIÓN PARA SALUDAR A UN USUARIO
def saludar(nombre):
    return f"Hola, {nombre}! Bienvenido a ML."

if __name__ == '__main__':
    mensaje = saludar("Estudiante")
    print(mensaje)
