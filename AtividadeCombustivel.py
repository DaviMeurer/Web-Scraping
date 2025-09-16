import datetime
import mysql
import mysql.connector
import requests
from bs4 import BeautifulSoup

url = 'https://precos.petrobras.com.br/sele%C3%A7%C3%A3o-de-estados-gasolina'
    
def consulta_preco():
    # URL do site
    
    try:
        # Faz a requisição HTTP para obter o conteúdo da página
        response = requests.get(url)
        response.raise_for_status()  # Levanta um erro se o status code não for 200
        
        # Verifica se a requisição foi bem-sucedida (status 200)
        if response.status_code == 200:
            # Parseia o conteúdo HTML com BeautifulSoup
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Tenta encontrar o elemento <p> com a classe 'h1 real-value'
            price_element = soup.find('p', class_='h1 real-value', id='telafinal-precofinal')
            
            price = price_element.get_text()
            print("preço combustível:", price)

            return price
        
    except requests.exceptions.RequestException as e:
        print(f"Erro na requisição: {e}")
    except Exception as e:
        print(f"Erro ao processar a página: {e}")


def envia_banco(preco):
    conexao = None
    cursor = None
    try:
        conexao = mysql.connector.connect(
            host="srv950.hstgr.io",
            user="u287123255_senac",
            password="12345678",
            database="u287123255_gasolina",
        )
        print("Conectado!")
        
        cursor = conexao.cursor()
        SQL = "INSERT INTO historico values(%s, %s, %s ) "
        data =  datetime.now()
        cursor.execute(SQL, (data,preco,'Professor'))
        print(f"Salvo")
    except mysql.connector.Error as e:
        print(f"Erro ao conectar com o BD: {e}")
    finally:
        if conexao:
            conexao.close()
        if cursor:
            cursor.close()





envia_banco(consulta_preco())