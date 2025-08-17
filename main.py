from selenium import webdriver
from bs4 import BeautifulSoup
import time

url = "https://www.jucesponline.sp.gov.br/Pre_Visualiza.aspx?nire=35234743785&idproduto="

# abre o navegador
driver = webdriver.Chrome()
driver.get(url)

time.sleep(3)  # espera o JS carregar

html = driver.page_source
soup = BeautifulSoup(html, "html.parser")

dados_endereco = soup.find(id="dados_endereco")

if dados_endereco:
    print(dados_endereco.get_text(strip=True))
else:
    print("Elemento não encontrado.")

driver.quit()
