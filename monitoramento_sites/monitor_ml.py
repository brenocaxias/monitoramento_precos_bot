import requests
from bs4 import BeautifulSoup
import time
import os
from dotenv import load_dotenv

load_dotenv()

#conectando com telegram
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
#a url é o link do produto que quero monitorar
#headers=user-agent é para o site não bloquear nosso acesso achando que somos robô
url= 'https://www.mercadolivre.com.br/tarot-lenormand-baralho-cigano-amanhecer-com-livreto-caixa/up/MLBU784361730#polycard_client=search-desktop&search_layout=grid&position=7&type=product&tracking_id=576010ff-2317-4528-af3a-379f4a2ff2d3&wid=MLB4866951804&sid=search'
headers= {
        "User-Agent":'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36'
}

preco_que_quero= 100.0 #so se me avise se for menor que isso

def enviar_telegram(mensagem):
    api_url= f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    dados={
        "chat_id": CHAT_ID,
        "text": mensagem
    }
    try:
        requests.post(api_url,data=dados)
        print("Mensagem enviada para o Telegram")
    except Exception as e:
        print(f"Erro ao enviar para o telegram {e}") 


def verificador():
    try:
        site=requests.get(url,headers=headers) #o request simula como se fosse a gente digitando o link no navegador e dado enter
        soup= BeautifulSoup(site.content,'html.parser') # como estamos utilizando uma biblioteca de 'raspagem de dados', o site.content vai trazer os dados brutos do site em html e o 'html.parser' é como o beuatiful vai interpretar esses dados

        tag_preco= soup.find("meta",itemprop="price") # Procura a tag <meta> onde o atributo 'itemprop' seja igual a 'price'

        if tag_preco:
            preco=float(tag_preco['content']) #convert o preço para float
            print(f"Preço encontrado= {preco}", f"Preço que você quer= {preco_que_quero}")

            if preco<=preco_que_quero:
                msg= f'Baixou o preço: preço atual: R${preco}, \n link {url}'
                enviar_telegram(msg)
                return True
            else:
                msg= f'Ainda não está no valor que você quer.": R${preco}, \n link {url}'
                enviar_telegram(msg)
                return False
        else:
            print("Erro: Não achei a tag do preço")
    
    except Exception as e:
        print(f"Deu erro de conexão:{e}")
        return False
while True:
    achou= verificador()

    if achou:
        print("Achamos")
        break #sai do loop se achar
    time.sleep(30) #espera 30 segundos antes de tentar de novo
