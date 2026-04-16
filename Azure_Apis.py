
import os
from dotenv import load_dotenv
import json
import requests
load_dotenv()



token = os.getenv("key")
endpoint = os.getenv("url")
api_url = f"{endpoint.rstrip("/")}/vision/v3.2/analyze"

cabeceras = {"Ocp-Apim-Subscription-Key": token,
           "Content-Type": "application/json"}

parametros = {"visualFeatures": "Description,tags", "language": "es"}

url_pic = "https://www.tooltyp.com/wp-content/uploads/2014/10/1900x920-8-beneficios-de-usar-imagenes-en-nuestros-sitios-web.jpg"
url_body = {"url:", url_pic}


response = requests.post(api_url, headers=cabeceras, params=parametros, json=url_body)

response_final = response.json()
description = response_final["description"]["captions"][0]["text"]
tags = response_final["description"]["tags"]
lista = response_final.get("tags",[])
for objeto in lista:
    nombre = objeto["name"]
    confianza = objeto["confidence"]
    if confianza >= 0.90:
     print(f"{nombre}")
     print(f"{confianza}")
    else:
       continue 
print(description)
print(tags)

   