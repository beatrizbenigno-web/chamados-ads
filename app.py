from flask import Flask, request

app = Flask(__name__)

app.json.ensure_ascii = False

"""
Variáveis para salvar os dados do chamado == TEMPORÁRIO
"""
chamados = []
proximo_id = 1

'''
Rotas da aplicação
'''

@app.get("/")
def inicio():
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """salva um chamado"""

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

@app.get("/chamados")
def get_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado ["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404