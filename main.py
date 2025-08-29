import bs4
import lxml
import requests

link = 'https://books.toscrape.com/'
for num in range(1,4):
    url_base = 'https://books.toscrape.com/catalogue/page-{}.html'
    resultado = requests.get(url_base.format(num))
    print(resultado)
    print(num)
    sopita = bs4.BeautifulSoup(resultado.text, 'lxml')
    imagenes = sopita.select('.image_container img')
    for i, imagen in enumerate(imagenes[:20]):
        ruta_imagen = imagen['src'] #Obtenemos el atributo src de cada etiqueta img
        ruta_imagen = link+ruta_imagen.replace('../','')
        imagen_binario = requests.get(ruta_imagen).content  # Guardar imagen en PC
        archivo = open(f'imagen{i + 1}pagina{num}.png', 'wb')
        archivo.write(imagen_binario)
        archivo.close()









