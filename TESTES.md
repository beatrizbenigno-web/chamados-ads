# Registro de Testes Manuais — API de Chamados

Testes executados pela Swagger UI com os dados salvos em SQLite. Os ids usados são os retornados pela API.

---

## PASSO 1 — Listar sem registros

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array vazio `[]`.
- **Status e resultado observados:** HTTP `200` com corpo `[]`.
- **Situação:** Sucesso

---

## PASSO 2 — Cadastre um chamado, reinicie a API e consulte o registro.


- **Resultado esperado:** HTTP `201`, com ID 1 e status inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201`
- **Retorno (Chamado 1):**
- **Situação:** Sucesso

![](docs/1.png)


## Após reiniciado + Consulta no: chamado.sqlite

![](docs/2.png)

## PASSO 3 - Atualize esse chamado, reinicie a API e confira os novos dados.

- **Operação:** `PUT /chamados/1` (Atualizar chamado)
- **Resultado esperado:** HTTP `200`, com os campos `titulo`, `descricao`, `solicitante`, `prioridade` e `status` atualizados, preservando o ID `1`.
- **Status e resultado observados:** HTTP `200`
- **Retorno (Chamado 2):**

![](docs/PASSO%203.png)


## Após reiniciado + Consulta no: chamado.sqlite
 
 ![](docs/PASSO%203%20REINICIADO.png)

## PASSO 4 - Exclua o chamado, reinicie a API e confirme que a consulta retorna 404.

- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo.
- **Status e resultado observados:** HTTP `204`, resposta sem corpo.
- **Situação:** Sucesso

## REINICIADO + CONSULTA

![](docs/PASSO%204%20EXCLUIDP.png)

![](docs/PASSO%204CONSULTA%20EXCLUIDO.png)

## PASSO 5 - Confira que atualizar ou excluir um chamado não modifica os demais.

![](docs/PASSO%205.png)

![](docs/PASSO%205%20CONSULTA%20BD.png)

## PASSO 6 - Teste consulta, atualização e exclusão de IDs inexistentes.

### CONSULTA: 

- **Operação executada:** `GET /chamados/7`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` com corpo `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso
  
<img width="640" height="671" alt="PASSO 6 CONSULTA" src="https://github.com/user-attachments/assets/a4a39a35-258a-47da-b659-11d2ec06edf4" />

### ATUALIZAÇÃO
- **Operação:** `PUT /chamados/9`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` com corpo `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso

### EXCLUSÃO
- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo.
- **Status e resultado observados:** HTTP `204`, resposta sem corpo.
- **Situação:** Sucesso