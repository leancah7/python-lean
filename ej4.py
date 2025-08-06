
import urllib.request

def contar_palabras_url():
    url = input("Ingresa la URL: ")
    respuesta = urllib.request.urlopen(url)
    texto = respuesta.read().decode("utf-8")
    palabras = texto.split()
    print("El número de palabras es:", len(palabras))

contar_palabras_url()
