
def mostrar_linea_tabla():
    n = int(input("Ingresa un número entre 1 y 10: "))
    m = int(input("Ingresa qué línea quieres ver (entre 1 y 10): "))
    nombre_archivo = "tabla-" + str(n) + ".txt"
    try:
        archivo = open(nombre_archivo, "r")
        lineas = archivo.readlines()
        archivo.close()
        if m < 1 or m > 10:
            print("La línea debe ser entre 1 y 10.")
            return
        print(lineas[m-1].strip())
    except FileNotFoundError:
        print("El archivo", nombre_archivo, "no existe.")

mostrar_linea_tabla()
