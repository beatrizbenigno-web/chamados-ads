# Registro de Testes Manuais — API de Chamados

Testes executados pela Swagger UI (`http://127.0.0.1:5000/apidocs/`) com o servidor recém-iniciado e dados em memória.

---

### Passo 1 — Listar sem registros

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array vazio `[]`.
- **Status e resultado observados:** HTTP `200` com corpo `[]`.
- **Situação:** Sucesso

---

### Passo 2 — Cadastrar dois chamados diferentes

- **Operação executada:** `POST /chamados` (duas requisições)
- **JSON enviado (Chamado 1):**

```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "prioridade": "media",
  "solicitante": "Ana",
  "titulo": "Impressora sem conexão"
}
```
<img width="697" height="451" alt="passo2(1)" src="https://github.com/user-attachments/assets/54b42e62-31c2-475a-8f2b-2258005fb0c9" />


- **JSON enviado (Chamado 2):**

```json
{
  "descricao": "A impressora não ta funcionando",
  "prioridade": "media",
  "solicitante": "Beatriz",
  "titulo": "Impressora sem funcionamento"
}
```
<img width="673" height="454" alt="passo2(2)" src="https://github.com/user-attachments/assets/80899c33-136d-4bbc-9aa0-afc01403fc84" />


- **Resultado esperado:** HTTP `201` em ambos, com IDs distintos e status inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201` em ambas as requisições.
  - **Retorno (Chamado 1):**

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

  - **Retorno (Chamado 2):**

```json
{
  "descricao": "A impressora não ta funcionando",
  "id": 2,
  "prioridade": "media",
  "solicitante": "Beatriz",
  "status": "aberto",
  "titulo": "Impressora sem funcionamento"
}
```

- **Situação:** Sucesso

---

### Passo 3 — Listar os chamados

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` com os dois registros cadastrados.
- **Status e resultado observados:** HTTP `200` com array JSON contendo os chamados de ID `1` (`Ana`) e ID `2` (`Beatriz`).
- **Situação:** Sucesso

<img width="680" height="516" alt="passo3" src="https://github.com/user-attachments/assets/7d17d602-a725-4b3e-848c-4a1d67414241" />

---

### Passo 4 — Consultar cada chamado pelo ID

- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** HTTP `200` e os dados correspondentes de cada chamado.
- **Status e resultado observados:** HTTP `200` em ambas as consultas, retornando exatamente os dados do chamado `1` (`Ana`) e do chamado `2` (`Beatriz`).
- **Situação:** Sucesso

---

### Passo 5 — Atualizar o primeiro chamado

- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**

```json
{
  "descricao": "notebook nao ta ligando.",
  "prioridade": "media",
  "solicitante": "Bruno",
  "status": "concluido",
  "titulo": "notebook sem funcionamento"
}
```

- **Resultado esperado:** HTTP `200`, mesmo ID (`1`) e campos atualizados.
- **Status e resultado observados:** HTTP `200`, preservando `id: 1` e atualizando os campos enviados:

```json
{
  "descricao": "notebook nao ta ligando.",
  "id": 1,
  "prioridade": "media",
  "solicitante": "Bruno",
  "status": "concluido",
  "titulo": "notebook sem funcionamento"
}
```

- **Situação:** Sucesso

<img width="698" height="413" alt="passo5" src="https://github.com/user-attachments/assets/81a1dabb-7000-4cd4-be90-35fbd750e7e5" />


---

### Passo 6 — Consultar os dois chamados novamente

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Primeiro chamado atualizado e segundo preservado.
- **Status e resultado observados:** HTTP `200`. O chamado `1` apareceu atualizado (`solicitante: "Bruno"`, `status: "concluido"`, `titulo: "notebook sem funcionamento"`) e o chamado `2` permaneceu intacto (`solicitante: "Beatriz"`, `status: "aberto"`, `titulo: "Impressora sem funcionamento"`).
- **Situação:** Sucesso

<img width="680" height="517" alt="passo6" src="https://github.com/user-attachments/assets/676e345b-cda4-4b26-bd52-ce95fd5da45a" />

---

### Passo 7 — Excluir o primeiro chamado

- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo.
- **Status e resultado observados:** HTTP `204`, resposta sem corpo.
- **Situação:** Sucesso

<img width="698" height="561" alt="passo7" src="https://github.com/user-attachments/assets/f12e8246-a094-449f-bc4f-81ea0732dd1b" />

---

### Passo 8 — Consultar o chamado excluído

- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` com corpo `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso

<img width="698" height="424" alt="passo8" src="https://github.com/user-attachments/assets/b6369e16-f6d4-45a2-9802-3b54354afc71" />

---

### Passo 9 — Listar novamente

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` com apenas o segundo chamado.
- **Status e resultado observados:** HTTP `200` com array contendo apenas o chamado `2` (`Beatriz`, `Impressora sem funcionamento`, `status: "aberto"`).
- **Situação:** Sucesso

<img width="676" height="568" alt="passo9" src="https://github.com/user-attachments/assets/9d69eda7-9df2-4982-aaf3-0557e5956740" />

---

### Passo 10 — Atualizar e excluir um ID inexistente

- **Operação executada:** `PUT /chamados/8`, `DELETE /chamados/8` e `GET /chamados` (verificação final)
- **JSON enviado no `PUT /chamados/8`:**
O corpo é enviado porque o `PUT` exige JSON, mas, como o id `8` não existe, a API não o aplica em nenhum registro.

```json
{
  "descricao": "notebook nao ta ligando.",
  "prioridade": "media",
  "solicitante": "Bruno",
  "status": "concluido",
  "titulo": "notebook sem funcionamento"
}
```

- **Resultado esperado:** HTTP `404` em ambas as operações, sem alterar os registros existentes.
- **Status e resultado observados:** HTTP `404` com `{"mensagem": "Chamado não encontrado"}` tanto no `PUT /chamados/8` quanto no `DELETE /chamados/8`. Na listagem seguinte (`GET /chamados`), retornou HTTP `200` mantendo apenas o chamado `2` inalterado.
- **Situação:** Sucesso

1: <img width="1084" height="598" alt="passo10-delete-idnãoexiste" src="https://github.com/user-attachments/assets/f98dee09-4c03-4115-9d79-ddda7ba1f1c5" />

2:
<img width="700" height="407" alt="passo10(2)-put-naoexiste" src="https://github.com/user-attachments/assets/f64b14cf-d68f-4ec5-9adf-b270971be0d8" />
