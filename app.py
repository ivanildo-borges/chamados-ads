from flask import Flask, request
from flasgger import Swagger

# Criando a aplicação Flask, ou seja, nossa API
app = Flask(__name__)
# Criar a interface da documentação da API
swagger = Swagger(
    app,
    config={"auth": {}},
    merge=True,
    template={
        "swagger": "2.0",
        "info": {
            "title": "API de Chamados",
            "description": "Projeto da disciplina ADS0021",
            "version": "1.0.0"
        },
        "definitions": {
            "Chamado": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer", "example": 1},
                    "titulo": {"type": "string", "example": "Impressora sem conexão"},
                    "descricao": {
                        "type": "string",
                        "example": "A impressora não aparece na rede"
                    },
                    "solicitante": {"type": "string", "example": "Ana"},
                    "status": {"type": "string", "example": "aberto"},
                    "prioridade": {"type": "string", "example": "media"}
                }
            },
            "Erro": {
                "type": "object",
                "properties": {
                    "mensagem": {
                        "type": "string",
                        "example": "Chamado não encontrado"
                    }
                }
            }
        }
    },
)

"""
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
    """
    Verificar disponibilidade da API.
    ---
    tags:
      - Sistema
    responses:
      200:
        description: API em funcionamento.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }

# Rota para criar um novo chamado
@app.post("/chamados")
def create_chamado():
    """
    Cadastrar um chamado.
    ---
    tags:
      - Chamados
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado com sucesso.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado criado com sucesso
            chamado:
              $ref: '#/definitions/Chamado'
    """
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
def read_chamados():
    """
    Listar todos os chamados.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados; retorna um array vazio quando não há registros.
        schema:
          type: array
          items:
            $ref: '#/definitions/Chamado'
    """
    return chamados

# Rota para buscar um chamado específico pelo ID
@app.get("/chamados/<int:chamado_id>")
def read_chamado_by_id(chamado_id):
    """
    Consultar um chamado pelo identificador.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
        example: 1
    responses:
      200:
        description: Chamado encontrado.
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Erro'
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
    return {"mensagem": "Chamado não encontrado"}, 404

# Rota para atualizar um chamado
@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """
    Atualizar os campos editáveis de um chamado existente.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado a atualizar.
        example: 1
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, status, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora voltou a falhar
            descricao:
              type: string
              example: A impressora desconecta após reiniciar
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em atendimento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado; o identificador permanece inalterado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado atualizado com sucesso
            chamado:
              $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Erro'
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            dados = request.get_json()
            campos_editaveis = (
                "titulo",
                "descricao",
                "solicitante",
                "status",
                "prioridade",
            )
            for campo in campos_editaveis:
                chamado[campo] = dados[campo]
            return {
                "mensagem": "Chamado atualizado com sucesso",
                "chamado": chamado
            }, 200
    return {"mensagem": "Chamado não encontrado"}, 404

# Rota para excluir um chamado
@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """
    Excluir um chamado existente.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado a excluir.
        example: 1
    responses:
      204:
        description: Chamado excluído sem conteúdo na resposta.
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Erro'
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            chamados.pop(indice)
            return "", 204
    return {"mensagem": "Chamado não encontrado"}, 404