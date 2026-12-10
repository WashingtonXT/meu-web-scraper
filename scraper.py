# Importamos a biblioteca requests para fazer requisições na web
import requests
from bs4 import BeautifulSoup

# Definimos o endereço (URL) do site de treino que vamos acessar
url = "https://books.toscrape.com/"

# Fazemos uma requisição do tipo GET (pedindo os dados da página)
resposta = requests.get(url)


if resposta.status_code == 200:
    soup = BeautifulSoup(resposta.text, "html.parser")

    titulo_vitrine = soup.find("h1").text
    print(f"Vitrine: {titulo_vitrine}")

    primeiro_livro = soup.find("article", class_="product_pod")
    titulo_livro = primeiro_livro.find("h3").find("a")["title"]
    print(f"Primeiro livro: {titulo_livro}")
    preco_livro = primeiro_livro.find("p", class_="price_color").text
    print(f"Preço: {preco_livro}")