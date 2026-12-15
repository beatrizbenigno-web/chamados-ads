# API : CHAMADOS DE SUPORTE

**UFCA - ANÁLISE E DESENVOLVIMENTO DE SISTEMAS**

**Estudante:** Beatriz Benigno de Vasconcelos

## Objetivo do projeto

API REST em Flask para gerenciamento de chamados de suporte com persistência em banco de dados SQLite (CRUD completo), com documentação interativa gerada com Flasgger (Swagger 2.0).

## Requisitos e instalação das dependências

Pré-requisito: ter o Python instalado.

Abra o terminal na pasta do projeto (a que contém `app.py`, `pyproject.toml` e `uv.lock`) e rode:

```bash
pip install uv
uv sync --locked
```

O `uv sync --locked` cria o ambiente virtual (`.venv`) e instala exatamente as versões registradas no `uv.lock`.

## Iniciar o banco de dados

Na mesma pasta (onde está o `app.py`), rode:

```bash
uv run flask --app app init-db
```

Esse comando cria o arquivo `instance/chamados.sqlite` a partir do `schema.sql`, sem apagar registros de um banco já existente. Para recomeçar do zero, apague esse arquivo e rode o comando de novo.

## Como executar a aplicação

Na mesma pasta, rode:

```bash
uv run flask --app app run
```

O servidor sobe em `http://127.0.0.1:5000`. Para parar, use `Ctrl + C`.

## Execução no Codespaces

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Nesse caso, use o endereço público da porta 5000 no lugar de `http://127.0.0.1:5000`. Em um projeto recém-baixado, rode o `init-db` antes.

## Documentação da API (Swagger)

Com o servidor em execução, acesse:

- **Swagger UI:** [http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/)
- **Especificação Swagger JSON:** [http://127.0.0.1:5000/apispec_1.json](http://127.0.0.1:5000/apispec_1.json)

## Endpoints

| Método | Rota | Descrição | Resposta |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Rota inicial | `200` com `{"mensagem": "API de chamados em funcionamento"}` |
| `POST` | `/chamados` | Cadastra um chamado | `201` com o chamado criado, ou `400` se algum campo obrigatório estiver ausente ou vazio |
| `GET` | `/chamados` | Lista todos os chamados | `200` com um array JSON (`[]` se vazio) |
| `GET` | `/chamados/{id}` | Consulta um chamado pelo id | `200` com o chamado, ou `404` com `{"mensagem": "Chamado não encontrado"}` |
| `PUT` | `/chamados/{id}` | Atualiza os campos editáveis de um chamado | `200` com o chamado atualizado, `400` se algum campo estiver ausente ou vazio, ou `404` com `{"mensagem": "Chamado não encontrado"}` |
| `DELETE` | `/chamados/{id}` | Remove um chamado pelo id | `204` sem corpo, ou `404` com `{"mensagem": "Chamado não encontrado"}` |

Os dados são armazenados localmente em SQLite (`instance/chamados.sqlite`) e permanecem salvos mesmo após reiniciar o servidor.

### Campos e validação

- **`POST`:** `titulo`, `descricao`, `solicitante` e `prioridade` são obrigatórios e devem ser textos não vazios. O `id` é gerado pela API e o `status` inicial é `aberto`.
- **`PUT`:** além desses quatro, o `status` também é obrigatório. O `id` não muda.
- **Campo ausente ou vazio:** a API responde `400` com uma mensagem, por exemplo:

```json
{"mensagem": "O campo titulo está vazio. Por favor, preencha"}
```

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

## Exemplo de atualização

Requisição (`PUT /chamados/{id}`, trocando `{id}` pelo id retornado no cadastro):

```http
PUT http://127.0.0.1:5000/chamados/1
Content-Type: application/json

{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana Maria",
  "prioridade": "media",
  "status": "em_andamento"
}
```

Resposta (`200 OK`): o chamado atualizado, com o mesmo `id`.

## Como testar

Acesse [http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/), expanda a rota desejada, clique em **Try it out**, preencha os campos e clique em **Execute**.

Como os dados ficam salvos no banco, para começar um teste com a lista vazia apague o arquivo `instance/chamados.sqlite` e rode o `init-db` de novo.

## Registro de Testes

O roteiro completo e os resultados dos testes manuais executados pela Swagger UI estão registrados em [`TESTES.md`](./TESTES.md).