from flask import Flask, request
from flasgger import Swagger
from pathlib import Path
from db import get_db, init_app

# Criando a aplicação Flask, ou seja, nossa API
app = Flask(__name__)

# criar uma pasta para salvar o banco de dados
Path(app.instance_path).mkdir(parents=True, exist_ok=True)

# colocar o nome dessa pasta + arquivo de db no config["DATABASE"]
app.config["DATABASE"] = str(Path(app.instance_path) / "chamados.sqlite")

# inicializar aplicação do db
init_app(app)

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

# Valida se os dados recebidos na requisição são válidos
def validar_dados(dados, campos):
    """
      Validar os dados recebidos na requisição.
    """
    if not isinstance(dados, dict):
        return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo, None)
        if not isinstance(valor, str) or not valor.strip():
            return f"Campo '{campo}' está vazio. Preencha, por favor."
    return None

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
            status:
              type: string
              example: aberto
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
    dados = request.get_json()

    # validar os dados recebidos
    erro = validar_dados(dados, ("titulo", "descricao", "solicitante", "prioridade"))
    if erro:
        return {"mensagem": erro}, 400

    # salvar os dados no bd
    db = get_db()
    with db:
      cursor = db.execute(
          "INSERT INTO chamados (titulo, descricao, solicitante, prioridade)"
          "VALUES (?, ?, ?, ?)",
          (dados["titulo"].strip(), dados["descricao"].strip(), dados["solicitante"].strip(), dados["prioridade"].strip())
      )
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return {
        "mensagem": "Chamado criado com sucesso",
        "chamado": dict(chamado)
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
    db = get_db()
    chamados = db.execute("SELECT * FROM chamados").fetchall()
    return [dict(chamado) for chamado in chamados], 200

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
    db = get_db()
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()
    if chamado:
        return dict(chamado), 200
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
    db = get_db()
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()
    if not chamado:
        return {"mensagem": "Chamado não encontrado"}, 404
    dados = request.get_json()
    campos_editaveis = (
      "titulo",
      "descricao",
      "solicitante",
      "status",
      "prioridade",
    )
    erro = validar_dados(dados, campos_editaveis)
    if erro:
        return {"mensagem": erro}, 400
    db.execute(
        "UPDATE chamados SET titulo = ?, descricao = ?, solicitante = ?, status = ?, prioridade = ? WHERE id = ?",
        tuple(dados[campo].strip() for campo in campos_editaveis) + (chamado_id,)
    )
    db.commit()
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()
    return {
        "mensagem": "Chamado atualizado com sucesso",
        "chamado": dict(chamado)
    }, 200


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
    db = get_db()
    cursor = db.execute("DELETE FROM chamados WHERE id = ?", (chamado_id,))
    if cursor.rowcount:
        db.commit()
        return "", 204
    return {"mensagem": "Chamado não encontrado"}, 404