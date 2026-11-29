# API : CHAMADOS DE SUPORTE

**UFCA - ANÁLISE E DESENVOLVIMENTO DE SISTEMAS**

**Estudante:** Beatriz Benigno de Vasconcelos

## Objetivo do projeto

Primeira API com Flask: criar uma API de chamados de suporte. Nesta etapa, a aplicação expõe apenas a rota inicial, que confirma que a API está no ar.

## Como instalar as dependências

Pré-requisito: ter o Python instalado.

Abra o terminal na pasta do projeto, a que contém os arquivos `app.py`, `pyproject.toml` e `uv.lock`, e rode:

```bash
pip install uv
uv sync --locked
```

O `uv sync --locked` cria o ambiente virtual (`.venv`) e instala exatamente as versões registradas no `uv.lock`.

## Como executar a aplicação

Na mesma pasta (onde está o `app.py`), rode:

```bash
uv run flask run
```

O `uv run` usa o ambiente virtual do projeto automaticamente. Se preferir ativar o ambiente manualmente:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux / Mac
source .venv/bin/activate

flask run
```

O servidor sobe em `http://127.0.0.1:5000`. Para parar, use `Ctrl + C`.

-
Para o Codespaces:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Como acessar a rota inicial

Abra `http://127.0.0.1:5000/` no navegador ou use o terminal:

```bash
curl -i http://localhost:5000/
```

No PowerShell, use `curl.exe` em vez de `curl`.

Resposta esperada:

- **Status:** `200 OK`
- **Content-Type:** `application/json`
- **Corpo:**

```json
{"mensagem": "API de chamados em funcionamento"}
```

## Endpoints

| Método | Rota | Descrição | Resposta |
|---|---|---|---|
| GET | `/` | Rota inicial | `200` com `{"mensagem": "API de chamados em funcionamento"}` |
| POST | `/chamados` | Cadastra um chamado | `201` com o chamado criado |
| GET | `/chamados` | Lista todos os chamados | `200` com um array JSON (`[]` se vazio) |
| GET | `/chamados/{id}` | Consulta um chamado pelo id | `200` com o chamado, ou `404` com `{"mensagem": "Chamado não encontrado"}` |

Os dados ficam em memória e são perdidos ao reiniciar o servidor.

## Exemplo de cadastro

Requisição:

```
POST http://127.0.0.1:5000/chamados
Content-Type: application/json

{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Resposta (`201 Created`):

```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "id": 1,
  "prioridade": "media",
  "solicitante": "Ana",
  "status": "aberto",
  "titulo": "Impressora sem conexão"
}
```