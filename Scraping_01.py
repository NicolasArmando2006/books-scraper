import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

url="https://books.toscrape.com/index.html"
datos=[]

while True:
    repuesta= requests.get(url)
    soup = BeautifulSoup(repuesta.content, 'html.parser')
    libros=soup.find_all("article", class_="product_pod")

    for libro in libros:
     enlace=libro.find("h3").find("a")
     precio=libro.find("p", class_="price_color")
    
     datos.append({
         "titulo": enlace["title"],
         "precio": precio.text
        })

    next_botton=soup.find("li", class_="next")
    if next_botton is None:
        break
    
    link=next_botton.find("a")
    siguiente=link["href"]
    
    url = urljoin(url, siguiente)
  
with open("Web_Scraping/libros.json", "w", encoding="utf-8") as archivo:
    json.dump(datos, archivo, indent=4, ensure_ascii=False)
print (len(datos))