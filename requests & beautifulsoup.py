import requests
from bs4 import BeautifulSoup

url = 'https://www.mercadolivre.com.br/apple-iphone-16-plus-128-gb-preto-distribuidor-autorizado/p/MLB1040287827'

try: 
    response = requests.get(url)
    response.raise_for_status() #levanta erro se o status não for 200

    if  response.status_code == 200: #deu certo
        conteudo=BeautifulSoup(response.content, 'html.parser')

        contentDiv =  conteudo.find('div', class_='ui-pdp-price__main-container')
        preco = contentDiv.find('span', class_='andes-money-amount__fraction')

        print("Preço", preco.get_text())

except requests.exceptions.RequestException as e:
    print("Erro ao se conectar a site", e)
except Exception as e:
    print("Erro desconhecido",e)