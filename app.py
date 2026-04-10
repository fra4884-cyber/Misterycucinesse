from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # abilita chiamate dal browser

@app.route('/api/search', methods=['POST'])
def search():
    data = request.get_json()
    query = data.get('query', '')

    risposta = {
        "query_ricevuta": query,
        "risultati": [
            {"nome": "Tachipirina 1000mg", "minsan": "012345", "prezzo": "€ 4.50"},
            {"nome": "Tachipirina 500mg", "minsan": "012346", "prezzo": "€ 3.20"}
        ],
        "totale": 2
    }

    return jsonify(risposta)

if __name__ == '__main__':
    app.run()
