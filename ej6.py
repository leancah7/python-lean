import csv

def leer_cotizaciones(nombre_archivo):
    diccionario = {}
    with open(nombre_archivo, "r", newline='', encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo, delimiter=';')
        for campo in lector.fieldnames:
            diccionario[campo] = []
        for fila in lector:
            for campo in lector.fieldnames:
                diccionario[campo].append(fila[campo])
    return diccionario


def resumen_cotizaciones(diccionario):
    archivo = open("resumen.csv", "w", newline='', encoding='utf-8')
    escritor = csv.writer(archivo)
    escritor.writerow(["Columna", "Mínimo", "Máximo", "Media"])
    for columna in diccionario:
        if columna == "Nombre":
            continue

        lista = []
        for x in diccionario[columna]:
            numero = float(x.replace(",", "."))
            lista.append(numero)

        minimo = min(lista)
        maximo = max(lista)
        media = sum(lista) / len(lista)

        escritor.writerow([columna, minimo, maximo, media])
    archivo.close()

resumen_cotizaciones(leer_cotizaciones("cotizacion.csv"))