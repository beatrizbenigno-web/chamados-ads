# Registro de Testes Manuais — API de Chamados

Testes executados pela Swagger UI com os dados salvos em SQLite. Os ids usados são os retornados pela API.

---

### PASSO 1 — Listar sem registros

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array vazio `[]`.
- **Status e resultado observados:** HTTP `200` com corpo `[]`.
- **Situação:** Sucesso

---

### PASSO 2 — Cadastre um chamado, reinicie a API e consulte o registro.


- **Resultado esperado:** HTTP `201`, com ID 1 e status inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201`
- **Retorno (Chamado 1):**

<img width="1099" height="677" alt="1" src="https://github.com/user-attachments/assets/b2402141-733f-4f0b-923a-bb9a4956b796" />


- **Situação:** Sucesso

### Após reiniciado + Consulta no: chamado.sqlite

<img width="1120" height="720" alt="2" src="https://github.com/user-attachments/assets/cbf3ac5d-13d2-4c20-9663-a3dd8c6ff782" />


### PASSO 3 - Atualize esse chamado, reinicie a API e confira os novos dados.

- **Operação:** `PUT /chamados/1` (Atualizar chamado)
- **Resultado esperado:** HTTP `200`, com os campos `titulo`, `descricao`, `solicitante`, `prioridade` e `status` atualizados, preservando o ID `1`.
- **Status e resultado observados:** HTTP `200`
- **Retorno (Chamado 2):**

<img width="1086" height="720" alt="PASSO 3" src="https://github.com/user-attachments/assets/3d6481e4-b9e0-4244-9d4e-441acddc46c0" />

### Após reiniciado + Consulta no: chamado.sqlite

<img width="1147" height="720" alt="PASSO 3 REINICIADO" src="https://github.com/user-attachments/assets/ea1a7da9-4d92-41b3-843a-a38c1e1b73c5" />

### PASSO 4 - Exclua o chamado, reinicie a API e confirme que a consulta retorna 404.

- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo.
- **Status e resultado observados:** HTTP `204`, resposta sem corpo.
- **Situação:** Sucesso

<img width="975" height="652" alt="PASSO 4 EXCLUIDP" src="https://github.com/user-attachments/assets/a3db4491-1b16-4689-8d17-adf25e8c36c3" />


### REINICIADO + CONSULTA

<img width="1100" height="691" alt="PASSO 4CONSULTA EXCLUIDO" src="https://github.com/user-attachments/assets/8b260514-fac1-4905-9674-9347c8bdbcf2" />


### PASSO 5 - Confira que atualizar ou excluir um chamado não modifica os demais.

<img width="820" height="691" alt="PASSO 5" src="https://github.com/user-attachments/assets/7ff7c2b0-f13e-4dd4-8107-c63c4556dee1" />

<img width="1139" height="720" alt="PASSO 5 CONSULTA BD" src="https://github.com/user-attachments/assets/487845ff-8852-4c70-8e64-7cd7e1309fe8" />

### PASSO 6 - Teste consulta, atualização e exclusão de IDs inexistentes.

#### CONSULTA: 

- **Operação executada:** `GET /chamados/7`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` com corpo `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso
  
<img width="640" height="671" alt="PASSO 6 CONSULTA" src="https://github.com/user-attachments/assets/a4a39a35-258a-47da-b659-11d2ec06edf4" />


#### ATUALIZAÇÃO
- **Operação:** `PUT /chamados/9`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` com corpo `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso

<img width="519" height="683" alt="PASSO 6 ATUAL" src="https://github.com/user-attachments/assets/057b4115-ee5c-4d4e-a2f6-a8dc7cd25bcc" />

#### EXCLUSÃO
- **Operação executada:** `DELETE /chamados/10`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` com corpo `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso

<img width="677" height="677" alt="PASSO 6 EXCLUIDO" src="https://github.com/user-attachments/assets/44a72598-9668-471a-94a9-4053df57938d" />
