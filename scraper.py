# Importamos a biblioteca requests para fazer requisições na web
import csv
import requests
from bs4 import BeautifulSoup

# Definimos o endereço (URL) do site de treino que vamos acessar
url = "https://books.toscrape.com/"

# Fazemos uma requisição do tipo GET (pedindo os dados da página)
resposta = requests.get(url)


if resposta.status_code == 200:
    resposta.encoding = "utf-8"
    soup = BeautifulSoup(resposta.text, "html.parser")

    # Busca TODOS os blocos <article class="product_pod"> e guarda em uma lista
    livros = soup.find_all("article", class_="product_pod")
    print(f"Total de livros encontrados: {len(livros)}\n")

    with open("livros.csv", mode="w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.writer(arquivo)
        # Escreve a primeira linha (cabeçalho das colunas)
        escritor.writerow(["Título", "Preço", "Estoque"])
         
        # Percorre cada livro da lista, um por um
        for livro in livros:
            titulo = livro.find("h3").find("a")["title"]
            preco = livro.find("p", class_="price_color").text
            estoque = livro.find("p", class_="instock availability").text.strip()
            escritor.writerow([titulo, preco, estoque])
    print("Dados salvos com sucesso em livros.csv!")    
else:
    print(f"Falha na conexão. Código de status: {resposta.status_code}")


   