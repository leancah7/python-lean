
import urllib.request

def pib_pais():
    url = "https://ec.europa.eu/eurostat/estat-navtree-portlet-prod/BulkDownloadListing?file=data/sdg_08_10.tsv.gz&unzip=true"
    respuesta = urllib.request.urlopen(url)
    texto = respuesta.read().decode("utf-8")
    iniciales = input("Ingresa las iniciales del país: ")
    for linea in texto.split("\n"):
        if linea.startswith(iniciales):
            print(linea)

pib_pais()
