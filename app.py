from flask import Flask, request

app = Flask(__name__)

""""
    Variáveis temporárias para salvar os chamados
"""
chamados = []
proximo_id = 1

"""
    ROTAS DA APLICAÇÃO:
"""

# Rota inicial da aplicação
@app.get("/")
def inicio():
    return {
        "mensagem": "API de chamados em funcionamento"
    }

# Rota para criar um novo chamado
@app.post("/chamados")
def create_chamado():
    global chamados, proximo_id
    chamado = request.get_json()
    chamado["id"] = proximo_id      # adiciona um id ao chamado
    chamado["status"] = "aberto"    # define o status inicial do chamado como "aberto"
    chamados.append(chamado)
    proximo_id += 1
    return {
        "mensagem": "Chamado criado com sucesso",
        "chamado": chamado
    }, 201

# Rota para listar todos os chamados
@app.get("/chamados")
def get_chamados():
    global chamados
    return chamados

# Rota para buscar um chamado específico pelo ID
@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    global chamados
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
    return {"mensagem": "Chamado não encontrado"}, 404