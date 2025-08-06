def guardar_tabla():
    n = int(input("Ingresa un número entre 1 y 10: "))
    if n < 1 or n > 10:
        print("El número no está entre 1 y 10.")
        return
    nombre_archivo = "tabla-" + str(n) + ".txt"
    archivo = open(nombre_archivo, "w")
    for i in range(1, 11):
        linea = str(n) + " x " + str(i) + " = " + str(n*i) + "\n"
        archivo.write(linea)
    archivo.close()
    print("Tabla guardada en", nombre_archivo)

guardar_tabla()