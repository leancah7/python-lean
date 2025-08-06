
def mostrar_tabla():
    n = int(input("Ingresa un número entre 1 y 10: "))
    nombre_archivo = "tabla-" + str(n) + ".txt"
    try:
        archivo = open(nombre_archivo, "r")
        for linea in archivo:
            print(linea)
        archivo.close()
    except FileNotFoundError:
        print("El archivo", nombre_archivo, "no existe.")

mostrar_tabla()
