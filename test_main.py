import unittest
from unittest.mock import MagicMock, patch
import main


class TestAgrupadorCompras(unittest.TestCase):
  @patch("main.load_dotenv")
  @patch.dict(
      "os.environ",
      {
          "OLLAMA_URL": "http://localhost:11434/api/chat",
          "OLLAMA_MODEL": "gemma3:4b",
          "OLLAMA_API_KEY": "",
      },
      clear=True,
  )
  def test_credencial_ausente(self, _mock_dotenv):
    with self.assertRaises(ValueError):
      main.carregar_configuracao(exigir_chave=True)

  @patch("main.requests.post")
  def test_credencial_invalida(self, mock_post):
    resposta_falsa = MagicMock()
    resposta_falsa.status_code = 401
    mock_post.return_value = resposta_falsa

    with self.assertRaises(RuntimeError):
      main.chamar_modelo("http://localhost:11434/api/chat", {}, api_key="chave-falsa")
   
  def test_preparar_solicitacao(self):
    dados = main.preparar_solicitacao(
        "leite 5", "gemma3:4b", temperatura=0.2, num_predict=100, system_prompt="Teste"
    )
    self.assertEqual(dados["model"], "gemma3:4b")
    self.assertEqual(dados["options"]["temperature"], 0.2)
    self.assertEqual(dados["options"]["num_predict"], 100)
    self.assertEqual(dados["messages"][0]["role"], "system")

  def test_tratar_resposta_valida(self):
    resposta_falsa = MagicMock()
    resposta_falsa.json.return_value = {"message": {"content": "Alimentação: Leite"}}
    self.assertEqual(main.tratar_resposta(resposta_falsa), "Alimentação: Leite")

  def test_tratar_resposta_vazia(self):
    resposta_falsa = MagicMock()
    resposta_falsa.json.return_value = {"message": {"content": "   "}}
    with self.assertRaises(ValueError):
      main.tratar_resposta(resposta_falsa)




if __name__ == "__main__":
  unittest.main()