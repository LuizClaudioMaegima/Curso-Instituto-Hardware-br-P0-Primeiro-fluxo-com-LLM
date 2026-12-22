# Relatório de Execução — P0

## Evolução por nível
- **Básico:** script em Python no terminal usando Ollama (`gemma3:4b`) para agrupar compras por categoria, com `.env` e `requirements.txt`.
- **Intermediário:** separação em 6 funções + `main()`, validação de entrada vazia e erros previsíveis, testes simulados (`test_main.py`), `.env.example`, `README.md` e Pull Request.
- **Avançado:** parâmetros do LLM (`OLLAMA_TEMPERATURE`, `OLLAMA_NUM_PREDICT`, `OLLAMA_SYSTEM_PROMPT`) no `.env`, registros seguros com `logging`, mais testes locais e validação em ambiente virtual limpo.

## Decisões principais
1. **Rodar LLM localmente com Ollama (`gemma3:4b`):** alternativa considerada foi API em nuvem; escolhido pela gratuidade, privacidade e facilidade de rodar em 16 GB de RAM.
2. **Testes simulados com `unittest.mock`:** alternativa seria usar API paga para testar `401`; escolhido para validar credencial ausente/inválida sem expor segredos.

## Testes e resultados
| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
|-------|---------------------|--------------------|------------------|
| Entrada vazia | Pressionar Enter sem texto | Mensagem amigável sem traceback | `Erro: Digite pelo menos uma compra:` |
| Ollama fechado | Serviço local desligado | Mensagem clara de conexão | `Erro: Não foi possivel conectar ao LLM` |
| Timeout | Primeira carga do modelo (>30s) | Mensagem de tempo esgotado | `Erro: Tempo esgotado...` (ajustado para `timeout=120`) |
| Chamada real | `"cafe 18 , pneu 200 , dipirona 100"` | Itens agrupados por categoria | Sucesso |
| Testes simulados | `python -m unittest test_main.py` | 5 testes passando sem chamar LLM | `Ran 5 tests in 0.007s - OK` |

## Falhas e limitações
- **Timeout na primeira carga do modelo:** o Ollama demorou mais que 30s para carregar o `gemma3:4b` na memória; identificado no teste real, tratado aumentando para `timeout=120`.
- **Limitação:** depende de o Ollama estar instalado e aberto localmente, e o tempo de resposta varia conforme o hardware.

## Uso de IA no desenvolvimento
- **Ferramenta utilizada:** DIO Agent (assistente de mentoria).
- **Tarefa delegada:** orientação passo a passo na estruturação, tratamento de erros, testes simulados e Git.
- **Resultado aproveitado e verificação:** cada função e teste foi escrito, ajustado e validado localmente no terminal (`python main.py` e `unittest`).

## Reflexão final
- **Principais aprendizados:
*Adquiri conhecimento  no  o OLLama
*Adquiri conhecimento em como tratar erros e validação da aplicação
*Adquiri conhecimento em como  fazer a documentação no github

- **Competência mais desenvolvida:** 
*Busca pelo conhecimento novo  
- **Aspecto que ainda precisa ser aprimorado:
* Agilidade na entrega do projeto