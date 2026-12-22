# Agrupador de Compras por Categoria (LLM)

Aplicação Python pelo terminal que recebe uma lista de compras ou gastos pessoais e utiliza um modelo de linguagem local (via Ollama) para organizar os itens por categoria.



## Problema Escolhido
 Para a primeiro fluxo com LLM foi escolhido organizar as compras por categoria 


## Publico Alvo
    Pessoas que  fazem  compras ao supermercado e que desejam  ter o controle dos gastos das compras 


## Justificativa 
    Foi  utilizado LLM OLLAMA, pois não precisa de api key e pode ser executado localmente.

## Funcionamento da Solução

No terminal o usuario digita  os  itens da compra  e o  LLM retorna os itens organizados por categoria.

## Limitações do projeto  
  Este projeto somente e executado localmente.


## Link do video



## Instalação

1. Clone o repositório e entre na pasta do projeto.
2. Crie e ative o ambiente virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```

## Configuração de acesso ao serviço

Este projeto utiliza o **Ollama** rodando localmente (`http://localhost:11434/api/chat`), que **não exige chave de API** para uso local.

1. Instale o Ollama e baixe o modelo utilizado:
   ```bash
   ollama run gemma3:4b
   ```
2. Copie o arquivo `.env.example` para `.env` e ajuste os valores se necessário (não coloque credenciais reais no repositório).

## Execução (teste real)

Com o Ollama aberto no computador, execute:

```powershell
python main.py
```

### Exemplo de entrada e saída

**Entrada:**
```text
Digite suas compras: cafe 18 , pneu 200 , dipirona 100
```

**Saída:**
```text
--- Gastos organizados ---
* Alimentação/Lazer: Café (R$ 18)
* Saúde: Dipirona (R$ 100)
* Transporte/Manutenção: Pneu (R$ 200)
```

## Testes simulados (credenciais)

Como o Ollama local não exige autenticação, os cenários de **credencial ausente** e **credencial inválida** são validados por testes simulados (com `unittest.mock`), sem expor segredos:

```powershell
python -m unittest test_main.py
```
## Requisitos e tecnologias

- **Python:** 3.13
- **Bibliotecas principais:**
  - `requests` (comunicação HTTP com a API local do Ollama)
  - `python-dotenv` (carregamento de variáveis de ambiente via `.env`)
  - `logging` e `unittest` (registros de execução e testes simulados, nativos do Python)

* os parametros OLLAMA_TEMPERATURE, OLLAMA_NUM_PREDICT e OLLAMA_SYSTEM_PROMPT podem ser ajustados no .env