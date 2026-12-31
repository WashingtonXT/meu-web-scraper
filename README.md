# Meu Web Scraper

Scraper desenvolvido em Python para coletar automaticamente dados de livros do catálogo [Books to Scrape](https://books.toscrape.com/), percorrendo todas as páginas e exportando os resultados para um arquivo CSV.

## Funcionalidades

- Requisições HTTP com validação de código de status.
- Correção automática de codificação (`utf-8`) para exibição correta do símbolo `£` e caracteres especiais.
- Extração de título completo, preço e disponibilidade em estoque de cada livro.
- Paginação automática (`while` + `urljoin`) para percorrer todo o catálogo (50 páginas / 1.000 livros).
- Exportação estruturada para `livros.csv` (`utf-8-sig`) compatível com Excel e Google Sheets.

## Tecnologias utilizadas

- Python 3
- `requests`
- `beautifulsoup4`
- Módulos nativos: `csv` e `urllib.parse`

## Como executar o projeto

1. Clone o repositório:
   ```bash
   git clone [https://github.com/WashingtonXT/meu-web-scraper.git](https://github.com/WashingtonXT/meu-web-scraper.git)
   cd meu-web-scraper