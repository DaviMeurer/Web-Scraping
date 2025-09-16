import requests
from bs4 import BeautifulSoup

url = 'https://www.cnnbrasil.com.br/?s=SAFRA&orderby=date&order=desc'


try: 
    response = requests.get(url)
    response.raise_for_status() #levanta erro se o status não for 200

    if  response.status_code == 200: #deu certo
        conteudo=BeautifulSoup(response.content, 'html.parser')

        news = conteudo.find_all('h3', class_='news-item-header__title')
        date = conteudo.find_all('span', class_='home__title__date')
        i=0
        for manchete in news:
            
            title = manchete.get_text()
            print(f"{i+1} {title} \n {date[i].get_text()}")
            print("\n")
            i+=1


except requests.exceptions.RequestException as e:
    print("Erro ao se conectar a site", e)
except Exception as e:
    print("Erro desconhecido",e)