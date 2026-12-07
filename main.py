from dotenv import load_dotenv
import os
import requests 
load_dotenv()



url = os.getenv("OLLAMA_URL")
modelo = os.getenv("OLLAMA_MODEL")

compras =input ("Digite suas compras:")

dados ={
    "model": modelo,
    "messages": [{"role": "user", "content":f"Organizar os gastos por categoria:\n{compras}"}],
    "stream": False,
}

dados=requests.post(url, json=dados)
resultado = dados.json()
texto_da_ia = resultado["message"]["content"]
print(texto_da_ia)