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
| `POST` | `/chamados` | Cadastra um chamado | `201` com o chamado criado ou `400` para dados inválidos |
| `GET` | `/chamados` | Lista todos os chamados | `200` com um array JSON (`[]` se vazio) |
| `GET` | `/chamados/{id}` | Consulta um chamado pelo id | `200` com o chamado ou `404` se não encontrado` |
| `PUT` | `/chamados/{id}` | Atualiza os campos editáveis de um chamado | `200` com o chamado atualizado, `400` para dados inválidos ou `404` se não encontrado. |
| `DELETE` | `/chamados/{id}` | Remove um chamado pelo id | `204` sem corpo, ou `404` com `{"message": "Chamado não encontrado"}` |

Os dados são armazenados localmente em SQLite (`instance/chamados.sqlite`) e permanecem salvos mesmo após reiniciar o servidor.

### Campos e validação

- **Cadastro de chamados**: realizado pela rota `POST /chamados`.
  - Campos obrigatórios: `titulo`, `descricao`, `solicitante` e `prioridade`.
  - O `id` é gerado automaticamente pelo banco de dados, e o `status` inicial é definido como `aberto`.
  - O cliente não deve enviar os campos `id` ou `status` no cadastro.

- **Atualização de chamados**: realizada pela rota `PUT /chamados/{id}`.
  - Campos obrigatórios: `titulo`, `descricao`, `solicitante`, `status` e `prioridade`.
  - O `id` deve ser informado na URL e não pode ser alterado. Todos os campos obrigatórios devem ser enviados na atualização.

- **Validações gerais**: nas operações de cadastro e atualização, a API verifica:
  - Presença dos campos obrigatórios.
  - Valores nulos.
  - Tipos de dados incorretos.
  - Textos vazios ou contendo somente espaços.
  - Campos extras não são aceitos.

- **Valores aceitos nos campos Prioridade e Status**:
  - `prioridade`: `alta`, `media`, `baixa`.
  - `status`: `aberto`, `em_andamento`, `fechado`.

## Padronização das respostas

### Dados inválidos — HTTP 400

Quando os dados enviados no cadastro ou na atualização não passam pelas validações, a API retorna uma mensagem geral e os erros identificados por campo.

Exemplo:
```
{
    "message": "Dados inválidos.",
    "errors": {
        "titulo": "Campo obrigatório.",
        "prioridade": "Use um dos seguintes valores: baixa, media, alta."
    }
}
```

### Chamado não encontrado — HTTP 404

Quando uma consulta, atualização ou exclusão utiliza um ID inexistente, a API retorna:

{
    "message": "Chamado não encontrado"
}

As operações recusadas por dados inválidos não devem cadastrar nem alterar registros no banco de dados.


## Exemplo de cadastro

Requisição:

```
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Resposta (`201 Created`):

```
{
  "id": 1,
  "titulo": "Impressora sem conexão"
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto",
}
```

## Exemplo de atualização

Requisição (`PUT /chamados/{id}`, colocando`{id}` pelo id retornado no cadastro):

```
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