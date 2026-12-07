from flask import Flask, request
from flasgger import Swagger

#criando a aplicação Flask, ou seja, minha API
app = Flask(__name__)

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

"""
Variáveis para salvar os dados do chamado == TEMPORÁRIO
"""
chamados = []
proximo_id = 1

# campos que o cliente pode alterar no PUT (o id nunca muda)
campos_editaveis = ("titulo", "descricao", "solicitante", "status", "prioridade")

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

    # declara as variáveis
    global chamados
    global proximo_id

    #obtemos conteudo enviado via post -> lembrar de importar o request
    chamado = request.get_json()

    #adiciona o id e o status inicial do chamado
    chamado ["id"] = proximo_id
    chamado ["status"] = "aberto"

    #adiciona o chamado na lista de chamados
    chamados.append(chamado)

    #incrementa o proximo id
    proximo_id += 1

    # retorna o chamado criado e o status code: 201
    return chamado, 201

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
    global chamados
    return chamados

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
    for chamado in chamados:
        if chamado ["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404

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
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            # 2 - obter os dados enviados pelo cliente
            dados = request.get_json()

            # 3 - atualizar só os campos editáveis (o id e os outros chamados não mudam)
            for campo in campos_editaveis:
                if campo in dados:
                    chamado[campo] = dados[campo]

            #4 - retornar o resultado para o cliente
            return chamado, 200
        
    return {"mensagem": "Chamado não encontrado"}, 404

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
   for indice, chamado in enumerate(chamados):
           if chamado ["id"] == chamado_id:
               #2 - excluir o chamado da lista
               # o pop remove o elemento da lista e retorna o elemento removido
               chamados.pop(indice)
               return "", 204

   return {"mensagem": "Chamado não encontrado"}, 404

