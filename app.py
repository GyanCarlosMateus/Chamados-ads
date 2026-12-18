import os
import sqlite3
from flask import Flask, jsonify, request
from flasgger import Swagger

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INSTANCE_DIR = os.path.join(BASE_DIR, "instance")
DB_PATH = os.path.join(INSTANCE_DIR, "chamados.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "schema.sql")

PRIORIDADES_VALIDAS = {"baixa", "media", "alta"}
STATUS_VALIDOS = {"aberto", "em_andamento", "resolvido", "fechado"}

app = Flask(__name__, instance_path=INSTANCE_DIR)

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST com persistência em SQLite para gerenciamento de chamados de suporte.",
        "version": "2.0.0",
    },
    "tags": [
        {"name": "Status", "description": "Verificação de disponibilidade da API."},
        {"name": "Chamados", "description": "Operações CRUD persistidas em SQLite."},
    ],
}

swagger = Swagger(app, template=swagger_template)


def get_connection() -> sqlite3.Connection:
    os.makedirs(INSTANCE_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    os.makedirs(INSTANCE_DIR, exist_ok=True)
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema_sql = f.read()
    with get_connection() as conn:
        conn.executescript(schema_sql)
        conn.commit()


def row_to_dict(row: sqlite3.Row) -> dict:
    return {
        "id": row["id"],
        "titulo": row["titulo"],
        "descricao": row["descricao"],
        "solicitante": row["solicitante"],
        "prioridade": row["prioridade"],
        "status": row["status"],
    }


def validar_campos_obrigatorios(dados: dict, campos: list[str]) -> str | None:
    if not isinstance(dados, dict):
        return "Corpo da requisição deve ser um objeto JSON válido."
    for campo in campos:
        valor = dados.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo '{campo}' é obrigatório e deve ser uma string não vazia."
    return None


@app.cli.command("init-db")
def init_db_command():
    """Inicializa o banco de dados SQLite sem apagar dados existentes."""
    init_db()
    print(f"Banco de dados inicializado em: {DB_PATH}")


@app.get("/")
def healthcheck():
    """
    Verifica se a API está em funcionamento
    ---
    tags:
      - Status
    produces:
      - application/json
    responses:
      200:
        description: API ativa
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def criar_chamado():
    """
    Cadastrar um novo chamado no SQLite
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: body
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
      400:
        description: Dados inválidos na requisição
    """
    dados = request.get_json(silent=True)
    erro = validar_campos_obrigatorios(dados, ["titulo", "descricao", "solicitante", "prioridade"])
    if erro:
        return jsonify({"mensagem": erro}), 400

    prioridade = dados["prioridade"].strip().lower()
    if prioridade not in PRIORIDADES_VALIDAS:
        return jsonify({
            "mensagem": f"Prioridade inválida. Use uma de: {', '.join(sorted(PRIORIDADES_VALIDAS))}."
        }), 400

    titulo = dados["titulo"].strip()
    descricao = dados["descricao"].strip()
    solicitante = dados["solicitante"].strip()
    status_inicial = "aberto"

    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status)
            VALUES (?, ?, ?, ?, ?)
            """,
            (titulo, descricao, solicitante, prioridade, status_inicial),
        )
        conn.commit()
        novo_id = cursor.lastrowid
        row = conn.execute("SELECT * FROM chamados WHERE id = ?", (novo_id,)).fetchone()

    return jsonify(row_to_dict(row)), 201


@app.get("/chamados")
def listar_chamados():
    """
    Listar todos os chamados cadastrados no SQLite
    ---
    tags:
      - Chamados
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados
    """
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM chamados ORDER BY id ASC").fetchall()
    return jsonify([row_to_dict(r) for r in rows]), 200


@app.get("/chamados/<int:chamado_id>")
def obter_chamado(chamado_id: int):
    """
    Consultar chamado por ID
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
        example: 1
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()

    if row is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return jsonify(row_to_dict(row)), 200


@app.put("/chamados/<int:chamado_id>")
def atualizar_chamado(chamado_id: int):
    """
    Atualizar chamado existente no SQLite preservando o ID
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
        example: 1
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
            - status
          properties:
            titulo:
              type: string
              example: Impressora sem conexão - Resolvido
            descricao:
              type: string
              example: Cabo de rede reconectado no switch.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: resolvido
    responses:
      200:
        description: Chamado atualizado com sucesso
      400:
        description: Dados inválidos na requisição
      404:
        description: Chamado não encontrado
    """
    dados = request.get_json(silent=True)
    erro = validar_campos_obrigatorios(
        dados, ["titulo", "descricao", "solicitante", "prioridade", "status"]
    )
    if erro:
        return jsonify({"mensagem": erro}), 400

    prioridade = dados["prioridade"].strip().lower()
    if prioridade not in PRIORIDADES_VALIDAS:
        return jsonify({
            "mensagem": f"Prioridade inválida. Use uma de: {', '.join(sorted(PRIORIDADES_VALIDAS))}."
        }), 400

    status = dados["status"].strip().lower()
    if status not in STATUS_VALIDOS:
        return jsonify({
            "mensagem": f"Status inválido. Use uma de: {', '.join(sorted(STATUS_VALIDOS))}."
        }), 400

    titulo = dados["titulo"].strip()
    descricao = dados["descricao"].strip()
    solicitante = dados["solicitante"].strip()

    with get_connection() as conn:
        existente = conn.execute("SELECT id FROM chamados WHERE id = ?", (chamado_id,)).fetchone()
        if existente is None:
            return jsonify({"mensagem": "Chamado não encontrado"}), 404

        conn.execute(
            """
            UPDATE chamados
               SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ?
             WHERE id = ?
            """,
            (titulo, descricao, solicitante, prioridade, status, chamado_id),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()

    return jsonify(row_to_dict(row)), 200


@app.delete("/chamados/<int:chamado_id>")
def excluir_chamado(chamado_id: int):
    """
    Excluir chamado pelo ID no SQLite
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
        example: 1
    responses:
      204:
        description: Chamado excluído com sucesso (sem corpo)
      404:
        description: Chamado não encontrado
    """
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM chamados WHERE id = ?", (chamado_id,))
        conn.commit()

    if cursor.rowcount == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return "", 204


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
