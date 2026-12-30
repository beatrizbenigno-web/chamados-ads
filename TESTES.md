# Registro de Testes Manuais — API de Chamados

Testes executados pela Swagger UI com os dados salvos em SQLite. Os ids usados são os retornados pela API.

---

## - Listar sem registros

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array vazio `[]`.
- **Status e resultado observados:** HTTP `200` com corpo `[]`.
- **Situação:** Sucesso

---

## - Cadastro válido

 **Operação executada:** `POST /chamados`
- **Resultado esperado:** HTTP `201`, com ID 1 e status inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201`
- **Retorno:** 
``` bash
{
  "descricao": "string",
  "id": 1,
  "prioridade": "baixa",
  "solicitante": "string",
  "status": "aberto",
  "titulo": "string"
}
```

- **Situação:** Sucesso


## - Campo obrigatório ausente

- **Operação executada:** `POST /chamados`
- **Resultado esperado:** HTTP `400` com mensagem ("Campo obrigatório")
- **Status e resultado observados:** HTTP `400`
- **Situação:** Sucesso
- **Retorno**: 
``` bash
{
  "errors": {
     "descricao": "Campo obrigatório"
  },
  "message": "Dados inválidos"
}
```
## - Campo nulo, tipo incorreto ou texto vazio

Com entrada:
``` bash
{
  "descricao": "string",
  "prioridade": "abc",
  "solicitante": "string",
  "titulo": "string"
}
```

- **Operação executada:** `POST /chamados`
- **Resultado esperado:** HTTP `400` com mensagem ("prioridade": "Use um dos seguintes valores:baixa, media, alta.")
- **Status e resultado observados:** HTTP `400`
- **Situação:** Sucesso
- **Retorno**: 
``` bash
{
  "errors": {
    "prioridade": "Use um dos seguintes valores:baixa, media, alta."
  },
  "message": "Dados inválidos"
}
```

## - Status inválido na atualização

Teste no ID1:
``` bash
{
  "descricao": "string",
  "prioridade": "baixa",
  "solicitante": "string",
  "status": "coisa",
  "titulo": "string"
}
``` 
- **Operação executada:** `PUT /chamados/{chamado_id}`
- **Resultado esperado:** HTTP `400` com mensagem ("status": "Use um dos seguintes valores:aberto, em_andamento, fechado.")
- **Status e resultado observados:** HTTP `400`
- **Situação:** Sucesso
- **Retorno**: 
``` bash
{
  "errors": {
    "status": "Use um dos seguintes valores:aberto, em_andamento, fechado."
  },
  "message": "Dados inválidos"
}
```
## - Mais de um campo inválido
Testes com ID 1:
``` bash
{
  "prioridade": "abc",
  "solicitante": "string",
  "status": "coisa",
  "titulo": "string"
}
```
- **Operação executada:** `PUT /chamados/{chamado_id}`
- **Resultado esperado:** HTTP `400` com mensagem identificando os campos inválidos. E banco não registra a atualização inválida.
- **Status e resultado observados:** HTTP `400`
- **Situação:** Sucesso
- **Retorno**: 
``` bash
{
 "errors": {
    "descricao": "Campo obrigatório",
    "prioridade": "Use um dos seguintes valores:baixa, media, alta.",
    "status": "Use um dos seguintes valores:aberto, em_andamento, fechado."
  },
  "message": "Dados inválidos"
}
```
## - Atualização válida

Teste com id 1

- **Operação executada:** `PUT /chamados/{chamado_id}`
- **Resultado esperado:** HTTP `200` com corpo atualizado. E banco registra a atualização no mesmo ID.
- **Status e resultado observados:** HTTP `200`
- **Situação:** Sucesso
- **Retorno**: 
``` bash
{
  "descricao": "string",
  "id": 1,
  "prioridade": "baixa",
  "solicitante": "string",
  "status": "fechado",
  "titulo": "string"
}
```

### CONSULTA: 

- **Operação executada:** `GET /chamados/7`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` com corpo `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso

### ATUALIZAÇÃO
- **Operação:** `PUT /chamados/9`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` com corpo `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso

### EXCLUSÃO
- **Operação executada:** `DELETE /chamados/10`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` com corpo `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso

