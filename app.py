from flask import Flask, jsonify, request

app = Flask(__name__)

chamados: list[dict] = []
proximo_id = 1


@app.get("/")
def index():
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def criar_chamado():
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
    return jsonify(chamados), 200


@app.get("/chamados/<int:chamado_id>")
def obter_chamado(chamado_id: int):
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404