import csv
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"
pagina = 1
total_livros = 0

with open("livros.csv", mode="w", newline="", encoding="utf-8-sig") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["Título", "Preço", "Estoque"])

    while url:
        print(f"Coletando página {pagina}...")
        resposta = requests.get(url)

        if resposta.status_code != 200:
            print(f"Falha ao acessar {url}. Código: {resposta.status_code}")
            break

        resposta.encoding = "utf-8"
        soup = BeautifulSoup(resposta.text, "html.parser")

        livros = soup.find_all("article", class_="product_pod")
        for livro in livros:
            titulo = livro.find("h3").find("a")["title"]
            preco = livro.find("p", class_="price_color").text
            estoque = livro.find("p", class_="instock availability").text.strip()
            escritor.writerow([titulo, preco, estoque])
            total_livros += 1

        # Procura o botão "next" para descobrir a próxima página
        botao_next = soup.find("li", class_="next")
        if botao_next:
            proximo_link = botao_next.find("a")["href"]
            url = urljoin(url, proximo_link)
            pagina += 1
        else:
            url = None

print(f"\nFinalizado! {total_livros} livros salvos em livros.csv.")