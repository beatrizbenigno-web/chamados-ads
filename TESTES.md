# Registro de Testes Manuais — API de Chamados

Testes executados pela Swagger UI (`[http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/)`) com o servidor recém-iniciado e dados em memória.

---

### Passo 1 — Listar sem registros
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** HTTP `200` e array vazio `[]`.
* **Status e resultado observados:** HTTP `200` com corpo `[]`.
* **Situação:** Sucesso

---

### Passo 2 — Cadastrar dois chamados diferentes
* **Operação executada:** `POST /chamados` (duas requisições)
* **JSON enviado (Chamado 1):**
```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "prioridade": "media",
  "solicitante": "Ana",
  "titulo": "Impressora sem conexão"
}
```
* **JSON enviado (Chamado 2):**
```json
{
  "descricao": "O computador não dá vídeo.",
  "prioridade": "media",
  "solicitante": "Beatriz",
  "titulo": "Computador não liga"
}
```
* **Resultado esperado:** HTTP `201` em ambos, com IDs distintos e `status` inicial `"aberto"`.
* **Status e resultado observados:** HTTP `201` em ambas as requisições.
  * **Retorno (Chamado 1):**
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
  * **Retorno (Chamado 2):**
  ```json
  {
    "descricao": "O computador não dá vídeo.",
    "id": 2,
    "prioridade": "media",
    "solicitante": "Beatriz",
    "status": "aberto",
    "titulo": "Computador não liga"
  }
  ```
* **Situação:** Sucesso

---

### Passo 3 — Listar os chamados
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** HTTP `200` com os dois registros cadastrados.
* **Status e resultado observados:** HTTP `200` com array JSON contendo os chamados de ID `1` (`Ana`) e ID `2` (`Beatriz`).
* **Situação:** Sucesso

---

### Passo 4 — Consultar cada chamado pelo ID
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** HTTP `200` e os dados correspondentes de cada chamado.
* **Status e resultado observados:** HTTP `200` em ambas as consultas, retornando exatamente os dados do chamado `1` (`Ana`) e do chamado `2` (`Beatriz`).
* **Situação:** Sucesso

---

### Passo 5 — Atualizar o primeiro chamado
* **Operação executada:** `PUT /chamados/1`
* **JSON enviado:**
```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "prioridade": "media",
  "solicitante": "Bruno",
  "status": "concluido",
  "titulo": "Impressora sem conexão"
}
```
* **Resultado esperado:** HTTP `200`, mesmo ID (`1`) e campos atualizados.
* **Status e resultado observados:** HTTP `200`, retornando `id: 1` preservado, `solicitante: "Bruno"` e `status: "concluido"`.
* **Situação:** Sucesso

---

### Passo 6 — Consultar os dois chamados novamente
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Primeiro chamado atualizado e segundo preservado.
* **Status e resultado observados:** HTTP `200`. O chamado `1` apareceu atualizado (`solicitante: "Bruno"`, `status: "concluido"`) e o chamado `2` permaneceu intacto (`solicitante: "Beatriz"`, `status: "aberto"`).
* **Situação:** Sucesso

---

### Passo 7 — Excluir o primeiro chamado
* **Operação executada:** `DELETE /chamados/1`
* **Resultado esperado:** HTTP `204`, sem corpo.
* **Status e resultado observados:** HTTP `204`, resposta sem corpo.
* **Situação:** Sucesso

---

### Passo 8 — Consultar o chamado excluído
* **Operação executada:** `GET /chamados/1`
* **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
* **Status e resultado observados:** HTTP `404` com corpo `{"mensagem": "Chamado não encontrado"}`.
* **Situação:** Sucesso

---

### Passo 9 — Listar novamente
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** HTTP `200` com apenas o segundo chamado.
* **Status e resultado observados:** HTTP `200` com array contendo apenas o chamado `2` (`Beatriz`, `Computador não liga`, `status: "aberto"`).
* **Situação:** Sucesso

---

### Passo 10 — Atualizar e excluir um ID inexistente
* **Operação executada:** `PUT /chamados/8`, `DELETE /chamados/8` e `GET /chamados` (verificação final)
* **JSON enviado no `PUT /chamados/8`:**
```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "prioridade": "media",
  "solicitante": "Ana Maria",
  "status": "em_andamento",
  "titulo": "Impressora sem conexão"
}
```
* **Resultado esperado:** HTTP `404` em ambas as operações, sem alterar os registros existentes.
* **Status e resultado observados:** HTTP `404` com `{"mensagem": "Chamado não encontrado"}` tanto no `PUT /chamados/8` quanto no `DELETE /chamados/8`. Na listagem seguinte (`GET /chamados`), retornou HTTP `200` mantendo apenas o chamado `2` inalterado.
* **Situação:** Sucesso
