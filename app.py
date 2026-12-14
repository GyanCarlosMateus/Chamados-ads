from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST em memória para gerenciamento de chamados de suporte.",
        "version": "1.0.0",
    },
    "tags": [
        {
            "name": "Status",
            "description": "Verificação de disponibilidade da API.",
        },
        {
            "name": "Chamados",
            "description": "Operações de cadastro, consulta, atualização e remoção de chamados.",
        },
    ],
}

swagger = Swagger(app, template=swagger_template)

chamados: list[dict] = []
proximo_id = 1


def _buscar_chamado(chamado_id: int) -> dict | None:
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado
    return None


@app.get("/")
def index():
    """
    Verifica se a API está em funcionamento
    Retorna uma mensagem simples confirmando que a API está ativa.
    ---
    tags:
      - Status
    produces:
      - application/json
    responses:
      200:
        description: API em funcionamento
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def criar_chamado():
    """
    Cadastrar um novo chamado
    Cria um chamado em memória com identificador inteiro incremental e status inicial "aberto".
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: corpo
        description: Dados do chamado a ser cadastrado
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
    """
    global proximo_id

    dados = request.get_json(silent=True) or {}

    novo_chamado = {
        "id": proximo_id,
        "titulo": dados.get("titulo"),
        "descricao": dados.get("descricao"),
        "solicitante": dados.get("solicitante"),
        "prioridade": dados.get("prioridade"),
        "status": "aberto",
    }

    chamados.append(novo_chamado)
    proximo_id += 1

    return jsonify(novo_chamado), 201


@app.get("/chamados")
def listar_chamados():
    """
    Listar todos os chamados
    Retorna a lista de todos os chamados armazenados em memória ou [] quando vazia.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados cadastrados
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: A impressora do laboratório não aparece na rede.
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: aberto
    """
    return jsonify(chamados), 200


@app.get("/chamados/<int:chamado_id>")
def obter_chamado(chamado_id: int):
    """
    Consultar chamado por identificador
    Busca um chamado específico pelo seu ID inteiro.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
        example: 1
    responses:
      200:
        description: Chamado encontrado
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = _buscar_chamado(chamado_id)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return jsonify(chamado), 200


@app.put("/chamados/<int:chamado_id>")
def atualizar_chamado(chamado_id: int):
    """
    Atualizar um chamado existente
    Atualiza titulo, descricao, solicitante, status e prioridade preservando o ID.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
        example: 1
      - in: body
        name: corpo
        description: Campos editáveis do chamado
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão - Corrigido
            descricao:
              type: string
              example: Cabo de rede substituído e fila normalizada.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão - Corrigido
            descricao:
              type: string
              example: Cabo de rede substituído e fila normalizada.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: alta
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = _buscar_chamado(chamado_id)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    dados = request.get_json(silent=True) or {}

    chamado["titulo"] = dados.get("titulo")
    chamado["descricao"] = dados.get("descricao")
    chamado["solicitante"] = dados.get("solicitante")
    chamado["status"] = dados.get("status")
    chamado["prioridade"] = dados.get("prioridade")

    return jsonify(chamado), 200


@app.delete("/chamados/<int:chamado_id>")
def remover_chamado(chamado_id: int):
    """
    Excluir um chamado por identificador
    Remove o chamado da memória e retorna HTTP 204 sem corpo em caso de sucesso.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
        example: 1
    responses:
      204:
        description: Chamado removido com sucesso (sem conteúdo)
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            chamados.pop(indice)
            return "", 204

    return jsonify({"mensagem": "Chamado não encontrado"}), 404
