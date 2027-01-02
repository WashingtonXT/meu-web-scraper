# Web Scraper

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
   git clone https://github.com/WashingtonXT/Web-Scraper.git
   cd Web-Scraper

2. Crie e ative o ambiente virtual:
   - **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Execute o scraper:
   ```bash
   python scraper.py
   ```

Ao final da execução, o arquivo `livros.csv` será gerado na raiz do projeto.

## Estrutura do projeto

```text
Web-Scraper/
├── scraper.py        # Script principal de coleta e paginação
├── livros.csv        # Dados coletados pelo scraper
├── requirements.txt  # Dependências do projeto
└── README.md         # Documentação
```
