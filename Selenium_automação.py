import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By #pip install selenium
from dotenv import load_dotenv

load_dotenv()

# URL da plataforma
url = 'https://cloud.plataforma.senac.br/senacportalaluno/'
driver = webdriver.Chrome()

try:
    driver.get(url)
    time.sleep(3)

    input_user=driver.find_element(By.ID, 'mat-input-0' )
    input_senha=driver.find_element(By.ID, 'mat-input-1' )

    input_user.send_keys("rafael.chimenes@ms.senac.br")
    input_senha.send_keys(os.getenv("Senha"))

    botao = driver.find_element(By.CLASS_NAME, "mat-raised-button")
    botao.click()

    time.sleep(10)
except Exception as e:
    print ("Erro desconhecido:",e)
finally:
    driver.quit()