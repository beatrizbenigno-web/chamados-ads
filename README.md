# API : CHAMADOS DE SUPORTE

**UFCA - ANÁLISE E DESENVOLVIMENTO DE SISTEMAS**

**Estudante:** Beatriz Benigno de Vasconcelos

## Objetivo do projeto

API REST em Flask para gerenciamento de chamados de suporte em memória (CRUD completo), com documentação interativa gerada com Flasgger (Swagger 2.0).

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
## Como testar

Com o servidor rodando (`uv run flask run`), reinicie-o antes de testar para a lista começar vazia e os ids em 1.

**Opção 1: arquivo `request.http`** (extensão REST Client do VS Code)

O repositório inclui o arquivo `request.http` com todas as requisições. Abra-o no VS Code e clique em **Send Request** acima de cada uma.

**Opção 2: curl**

```bash
# Rota inicial: 200
curl -i http://localhost:5000/

# Lista vazia: 200 e []
curl -i http://localhost:5000/chamados

# Cadastro: 201
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}'

# Consulta por id existente: 200
curl -i http://localhost:5000/chamados/1

# Consulta por id inexistente: 404
curl -i http://localhost:5000/chamados/99
```

No Windows PowerShell, use `curl.exe` no lugar de `curl`. As aspas do JSON do `POST` costumam dar problema nele, então para o cadastro prefira o `request.http` ou o Postman.

**Opção 3: Postman**

Envie as requisições para `http://localhost:5000`. No `POST /chamados`, escolha **Body > raw > JSON** e use o JSON do exemplo de cadastro.

## Execução no Codespaces

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Nesse caso, use o endereço público da porta 5000 no lugar de `http://localhost:5000`.


## Documentação da API (Swagger)

Com o servidor em execução, acesse:

- **Swagger UI:** `[http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/)`
- **Especificação Swagger JSON:** `[http://127.0.0.1:5000/apispec_1.json](http://127.0.0.1:5000/apispec_1.json)`

## Endpoints

| Método | Rota | Descrição | Resposta |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Rota inicial | `200` com `{"mensagem": "API de chamados em funcionamento"}` |
| `POST` | `/chamados` | Cadastra um chamado | `201` com o chamado criado |
| `GET` | `/chamados` | Lista todos os chamados | `200` com um array JSON (`[]` se vazio) |
| `GET` | `/chamados/{id}` | Consulta um chamado pelo id | `200` com o chamado, ou `404` com `{"mensagem": "Chamado não encontrado"}` |
| `PUT` | `/chamados/{id}` | Atualiza os campos editáveis de um chamado | `200` com o chamado atualizado, ou `404` com `{"mensagem": "Chamado não encontrado"}` |
| `DELETE` | `/chamados/{id}` | Remove um chamado pelo id | `204` sem corpo, ou `404` com `{"mensagem": "Chamado não encontrado"}` |

Os dados ficam em memória e são perdidos ao reiniciar o servidor.

## Exemplo de cadastro

Requisição:

```http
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

## Como testar

Com o servidor rodando (`uv run flask run`), reinicie-o antes de testar para a lista começar vazia e os ids em 1.

**Opção 1: Swagger UI (recomendado)**

Acesse `[http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/)`, expanda a rota desejada, clique em **Try it out**, preencha os campos e clique em **Execute**.

**Opção 2: arquivo `request.http`** (extensão REST Client do VS Code)

O repositório inclui o arquivo `request.http` com as requisições. Abra-o no VS Code e clique em **Send Request** acima de cada uma.

**Opção 3: curl**

```bash
# Rota inicial: 200
curl -i http://localhost:5000/

# Lista vazia: 200 e []
curl -i http://localhost:5000/chamados

# Cadastro: 201
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}'

# Consulta por id existente: 200
curl -i http://localhost:5000/chamados/1

# Atualização: 200
curl -i -X PUT http://localhost:5000/chamados/1 \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Impressora sem conexão", "descricao": "A impressora do laboratório não aparece na rede.", "solicitante": "Ana Maria", "status": "em_andamento", "prioridade": "media"}'

# Exclusão: 204
curl -i -X DELETE http://localhost:5000/chamados/1

# Consulta por id inexistente: 404
curl -i http://localhost:5000/chamados/99
```

No Windows PowerShell, use `curl.exe` no lugar de `curl`.

## Registro de Testes

O roteiro completo e os resultados dos testes manuais executados pela Swagger UI estão registrados em [`TESTES.md`](./TESTES.md).