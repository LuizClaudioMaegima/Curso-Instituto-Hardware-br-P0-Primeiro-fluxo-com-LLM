from dotenv import load_dotenv
import os
import requests 
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")



def carregar_configuracao(exigir_chave=False):
  load_dotenv()
  url = os.getenv("OLLAMA_URL")
  modelo = os.getenv("OLLAMA_MODEL")
  api_key = (os.getenv("OLLAMA_API_KEY") or "").strip()

  if not url or not modelo:
    raise ValueError("Configuração ausente: defina OLLAMA_URL e OLLAMA_MODEL no .env.")

  if not url.startswith(("http://", "https://")):
   raise ValueError("Configuração inválida: OLLAMA_URL deve começar com http:// ou https://.")

  if exigir_chave and not api_key:
   raise ValueError("Credencial ausente: defina OLLAMA_API_KEY no .env.")
  
  system_prompt = (os.getenv("OLLAMA_SYSTEM_PROMPT") or "Você é um assistente que organiza compras e gastos pessoais por categoria.").strip()
  
  try:
   temperatura = float(os.getenv("OLLAMA_TEMPERATURE") or "0.2")
   num_predict = int(os.getenv("OLLAMA_NUM_PREDICT") or "500")
  except ValueError:
    raise ValueError("Configuração inválida: OLLAMA_TEMPERATURE e OLLAMA_NUM_PREDICT devem ser números.")
     
  return {"url": url, "modelo": modelo, "api_key": api_key, "temperatura":temperatura,"num_predict":num_predict,"system_prompt":system_prompt}

def capturar_entrada():

   compras =input("Digite suas compras:").strip()
  
   if not compras: 
    raise ValueError("Digite pelo menos uma compra:") 
  
   return compras

def preparar_solicitacao(compras, modelo, temperatura=0.2, num_predict=500, system_prompt=""):
  mensagens = []
  if system_prompt:
    mensagens.append({"role": "system", "content": system_prompt})
  mensagens.append({"role": "user", "content": f"Organizar os gastos por categoria:\n{compras}"})

  dados = {
      "model": modelo,
      "messages": mensagens,
      "stream": False,
      "options": {
          "temperature": temperatura,
          "num_predict": num_predict,
      },
  }
  return dados


 
def chamar_modelo(url , dados ,api_key="",timeout = 30):
  if api_key:
  
   headers = {"Authorization": f"Bearer {api_key}"}
   
  else:
   
   headers = {}

  try:
   resposta = requests.post(url, json=dados, headers=headers, timeout=timeout)
  except requests.exceptions.Timeout:
   raise RuntimeError("Tempo esgotado: o modelo demorou muito para responder.")

  except requests.exceptions.ConnectionError: 
   raise RuntimeError (" Não foi possivel conectar ao LLM")

  except requests.exceptions.RequestException: 
   raise RuntimeError("Falha de comunicação com o modelo")

  if resposta.status_code in (401, 403):
   raise RuntimeError( "Credencial inválida")
  if resposta.status_code >= 500:
    raise RuntimeError(" Serviço do LLM indisponível no momento")
  
  
  return resposta

def tratar_resposta(resposta):
  try:
    resultado = resposta.json()

  except ValueError:
   raise ValueError("Resposta em formato inesperado: não foi possível ler o JSON.")
  
  try:
   texto = resultado["message"]["content"]

  except (KeyError, TypeError):
   raise ValueError("Resposta em formato inesperado do modelo.")

  if not isinstance(texto, str) or not texto.strip(): 
     raise ValueError("O modelo devolveu uma resposta vazia.")
     
  return texto.strip()

def apresentar_resultado(texto):
  print("\n--- Gastos organizados ---")
  print(texto)
  

def main():
  try: 
   config = carregar_configuracao()
   logging.info("Configuração carregada(modelo=%s)",config["modelo"])
   compras = capturar_entrada()
   logging.info("Entrada recebida(%d caracteres)",len(compras))
   dados = preparar_solicitacao(compras, config["modelo"],config["temperatura"],config["num_predict"],config["system_prompt"],)
   logging.info("Envipao ando requisição ao LLM...")
   resposta = chamar_modelo(config["url"], dados, config["api_key"])
   texto = tratar_resposta(resposta)
   logging.info("Resposta recebida com sucesso")
   apresentar_resultado(texto)
  except (ValueError, RuntimeError) as erro:
   logging.warning("Execução interrompida:%s",erro)
   print(f"\nErro: {erro}")

if __name__ == "__main__":
  main()

 