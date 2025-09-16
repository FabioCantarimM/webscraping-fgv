from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import pandas as pd
import time

def buscar_produtos(termo_busca):
    # Configurações do Selenium
    options = Options()
    # options.add_argument("--headless")  # roda sem abrir navegador
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=options)

    # Monta URL de busca
    url = f"https://www.paodeacucar.com/busca?terms={termo_busca}"
    driver.get(url)

    # Espera um tempo para carregar os produtos
    time.sleep(5)

    # Pega HTML renderizado
    html = driver.page_source

    # Usa BeautifulSoup para parsear
    soup = BeautifulSoup(html, "html.parser")

    produtos = []
    for item in soup.find_all("div", {"class": "MuiGrid-root sc-6scn59-0 jwYpAF MuiGrid-item MuiGrid-grid-xs-6 MuiGrid-grid-sm-4 MuiGrid-grid-md-3 MuiGrid-grid-lg-2 MuiGrid-grid-xl-2"}):
        try:
            text = item.find("a").find("img").get("alt")
            preco = item.contents[0].find("p", class_="PriceValue-sc-20azeh-4 hHjSYF").get_text()
            link = item.find("a").get("href")
        except:
            text = None

        produtos.append({"nome": text, "preco": preco, "link": link})

    # Cria DataFrame
    df = pd.DataFrame(produtos)
    driver.quit()
    return df

# Exemplo de uso
if __name__ == "__main__":
    termo = "azeite"
    df_produtos = buscar_produtos(termo)
    print(df_produtos)

    # Salva em CSV
    df_produtos.to_csv("produtos.csv", index=False, encoding="utf-8-sig")
    print("Arquivo produtos.csv salvo com sucesso!")