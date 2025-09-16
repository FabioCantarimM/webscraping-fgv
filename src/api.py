import requests
import json
import pandas as pd

url = "https://api.vendas.gpa.digital/pa/search/search"

headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
    "content-type": "application/json",
    "priority": "u=1, i",
    "sec-ch-ua": '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"macOS"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "cross-site",
    "Referer": "https://www.paodeacucar.com/"
}

payload = {
    "terms": "sabao",
    "page": 1,
    "sortBy": "relevance",
    "resultsPerPage": 12,
    "allowRedirect": True,
    "storeId": 461,
    "department": "ecom",
    "customerPlus": True,
    "partner": "linx",
    "userHash": "2389495420b4bec1c9f550cd1b2c6a14c64f2c93d7291fc956d84dfc37e189ba"
}

response = requests.post(url, headers=headers, data=json.dumps(payload))

if response.status_code == 200:
    dados = response.json()["products"]
    items = []
    for product in dados:
        title = product.get("name")
        price = product.get("price")
        link = product.get("urlDetails")
        items.append({"nome": title, "preco": price, "link": link})
    
    # Cria DataFrame
    df = pd.DataFrame(items)
    
    # Salva em CSV
    df.to_csv("produtos-api.csv", index=False, encoding="utf-8-sig")
    print("Arquivo produtos.csv salvo com sucesso!")
else:
    print("Erro:", response.status_code, response.text)