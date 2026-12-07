from flask import Flask, jsonify, request

app = Flask(__name__)

enquetes: list[int, dict] = {
    1: {
        "id": 1,
        "pergunta": "Devemos adotar Python no próximo projeto?",
        "sim": 0,
        "nao": 0,
    },
    2: {
        "id": 2,
        "pergunta": "Vocês preferem reuniões diárias de 15 minutos?",
        "sim": 0,
        "nao": 0,
    },
    3: {
        "id": 3,
        "pergunta": "Devemos fazer deploy na sexta-feira à tarde?",
        "sim": 0,
        "nao": 0,
    },
    4: {
        "id": 4,
        "pergunta": "Vale a pena usar SQLite na versão inicial?",
        "sim": 0,
        "nao": 0,
    },
}

proximo_id = 5

@app.post("/enquetes")
def criar_enquete():
    pass


@app.get("/enquetes")
def listar_enquetes():
    return jsonify(enquetes), 200


@app.post("/enquetes/<int:enquete_id>/votar")
def votar(enquete_id: int):
    pass


@app.get("/enquetes/<int:enquete_id>/resultado")
def resultado(enquete_id: int):
    pass


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)