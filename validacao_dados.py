CAMPOS_CADASTRO = ("titulo", "descricao", "solicitante", "prioridade")
CAMPOS_EDICAO = CAMPOS_CADASTRO + ("status",)

# global de prioridades
PRIORIDADES = ("baixa", "media", "alta")

# global de status
STATUS = ("aberto", "em_andamento", "fechado")

def validar_dados(dados, campos_permitidos):
    if not isinstance(dados, dict):
        return {"corpo": "Envie um objeto JSON"}
    
    erros = {}

    for campo in campos_permitidos:
        # 1 SE O CAMPO FOI PREENCHIDO
        if campo not in dados:
            erros[campo] = "Campo obrigatório"
        else:
        
            # 2 SE O VALOR DO CAMPO É NULO
            valor = dados.get(campo)
            if valor is None:
                erros[campo] = "O valor não pode ser nulo"

            # 3 SE O VALOR NÃO É STRING   
            elif not isinstance(valor, str):
                erros[campo] = "O campo deve ser do tipo string."
                
            #4 SE É VAZIO
            elif not valor.strip():
                erros[campo] = "O campo não pode estar vazio."

    #5. CAMPOS NÃO PERMITIDOS
    for campo in dados:
        if campo not in campos_permitidos:
            erros[campo] = "Campo não permitido nessa operação"

    #6 VALIDAÇÃO DE PRIORIDADE
    opcoes_por_campo = {
        "prioridade": PRIORIDADES,
        "status": STATUS 
    }

    for campo, opcoes in opcoes_por_campo.items():
        # se o campo de opções foi enviado and não contém erros and o valor não está entre as opções válidas
        if campo in campos_permitidos and campo not in erros and dados.get(campo) not in opcoes:
            erros[campo] = "Use um dos seguintes valores:" + ", ".join(opcoes)+ "."

    return erros
