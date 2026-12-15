from flask import Flask, request, jsonify
from flasgger import Swagger

from pathlib import Path
from db import init_app, get_db

#criando a aplicação Flask, ou seja, minha API
app = Flask(__name__)

#criar uma pasta para salvar o banco de dados
#colocar o nome da pasta + arquivo de bd no config[DATASET]

Path(app.instance_path).mkdir(parents=True, exist_ok=True) #essa linha cria a pasta instance, caso ela não exista

app.config["DATABASE"] = str(Path(app.instance_path) / "chamados.sqlite")
#inicializar a aplicação com o banco de dados
init_app(app)


#criar a interface da documentação da API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "version": "1.0",
        "description": "Projeto da disciplina de ADS0021 - Desenvolvimento de APIs",
    },
})

# configurando a API para retornar os caracteres especiais corretamente
app.json.ensure_ascii = False

def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo, None)
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo {campo} está vazio. Por favor, preencha"
    return None
'''
Rotas da aplicação
'''

@app.get("/")
def inicio():
    """Rota inicial
    Verifica se a API está em funcionamento.
    ---
    tags:
      - Geral
    responses:
      200:
        description: API em funcionamento.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: "API de chamados em funcionamento"
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """Cadastrar Chamado
    Esta rota cadastra os chamados na API. O id é gerado pela API e o status inicial é "aberto".
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    parameters:
      - name: dados
        in: body
        required: true
        schema: 
            type: object
            required: ["titulo", "descricao", "solicitante", "prioridade"]
            properties:
                titulo:
                    type: string
                    example: "Impressora sem conexão"
                descricao:
                    type: string
                    example: "A impressora do laboratório não aparece na rede."
                solicitante:
                    type: string
                    example: "Ana"
                prioridade:
                    type: string
                    example: "media"
    responses:
        201:
            description: Chamado criado.
    """

    #obtemos conteudo enviado via post -> lembrar de importar o request
    dados = request.get_json(silent=True)  #silent=True evita que o flask retorne erro caso não seja enviado um json

    #validar os dados
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])

    if erro: 
        return {"mensagem": erro}, 400

    db = get_db()

    with db:
      cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade)"
            " VALUES (?, ?, ?, ?)",
            (dados["titulo"].strip(), dados["descricao"].strip(), dados["solicitante"].strip(), dados["prioridade"].strip())
        ) 

    chamado = db.execute("SELECT * FROM chamados WHERE id = ?",(cursor.lastrowid,)).fetchone()
    
    # retorna o chamado criado e o status code: 201
    return dict(chamado), 201

#aqui vamos criar a rota para listar todos os chamados

@app.get("/chamados")
def read_chamados():
    """Listar chamados
    Retorna todos os chamados cadastrados. Sem registros, retorna uma lista vazia.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados (vazia quando não há registros).
    """
    db = get_db()
    linhas = db.execute("SELECT * FROM chamados ORDER BY id").fetchall()
    return [dict(linha) for linha in linhas], 200

#nesse endpoint vamos criar a rota para buscar um chamado pelo id

@app.get("/chamados/<int:chamado_id>")
def read_chamado_by_id(chamado_id):
    """Consultar chamado por id
    Retorna o chamado que tem o id informado no caminho.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Chamado encontrado.
      404:
        description: Chamado não encontrado.
    """
    db = get_db()
    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()

    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return dict(chamado), 200

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualizar chamado
    Atualiza os campos editáveis de um chamado. O id é preservado.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: ["titulo", "descricao", "solicitante", "status", "prioridade"]
          properties:
            titulo:
              type: string
              example: "Impressora sem conexão"
            descricao:
              type: string
              example: "A impressora do laboratório não aparece na rede."
            solicitante:
              type: string
              example: "Ana Maria"
            status:
              type: string
              example: "em_andamento"
            prioridade:
              type: string
              example: "media"
    responses:
      200:
        description: Chamado atualizado, com o mesmo id.
      404:
        description: Chamado não encontrado.
    """
    #1 - localizar o chamado que o us/cliente quer editar
    dados = request.get_json(silent=True)
    erro = validar_dados(
        dados, ["titulo", "descricao", "solicitante", "prioridade", "status"]
    )

    if erro:
        return {"mensagem": erro}, 400

    db = get_db()
    with db:
        cursor = db.execute(
            "UPDATE chamados "
            "SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ? "
            "WHERE id = ?",
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"].strip(),
                dados["status"].strip(),
                chamado_id,
            ),
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()

    return dict(chamado), 200

@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
   """Excluir chamado
    Remove o chamado que tem o id informado.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
    responses:
      204:
        description: Chamado excluído (sem corpo).
      404:
        description: Chamado não encontrado.
    """
   
   # localizar o chamado que o us/cliente quer deletar
   db = get_db()
   with db:
        cursor = db.execute(
            "DELETE FROM chamados WHERE id = ?", (chamado_id,)
        )

   if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

   return "", 204

