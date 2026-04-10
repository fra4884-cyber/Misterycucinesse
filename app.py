from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

# CORS esplicito — accetta da qualsiasi origine
CORS(app, resources={r"/api/*": {"origins": "*"}})

@app.route('/api/search', methods=['POST', 'OPTIONS'])
def search():
    # Gestisce il preflight OPTIONS del browser
    if request.method == 'OPTIONS':
        response = jsonify({})
        response.headers['Access-Control-Allow-Origin'] = '*'
        response.headers['Access-Control-Allow-Methods'] = 'POST, OPTIONS'
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
        return response, 200

    data = request.get_json()
    query = data.get('query', '')

    risposta = {
        "query_ricevuta": query,
        "risultati": [
            {"nome": "Tachipirina 1000mg", "minsan": "012345", "prezzo": "€ 4.50"},
            {"nome": "Tachipirina 500mg",  "minsan": "012346", "prezzo": "€ 3.20"}
        ],
        "totale": 2
    }

    response = jsonify(risposta)
    response.headers['Access-Control-Allow-Origin'] = '*'
    return response
