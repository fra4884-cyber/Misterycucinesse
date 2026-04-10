from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

# ✅ CORS corretto e sufficiente
CORS(
    app,
    resources={r"/api/*": {"origins": "*"}},
    supports_credentials=False,
)

@app.route("/")
def home():
    return "Backend FarmaSearch attivo ✅"

@app.route("/api/search", methods=["POST"])
def search():
    data = request.get_json(force=True)
    query = data.get("query", "")

    return jsonify({
        "query_ricevuta": query,
        "risultati": [
            {"nome": "Tachipirina 1000mg", "minsan": "012345", "prezzo": "€ 4.50"},
            {"nome": "Tachipirina 500mg",  "minsan": "012346", "prezzo": "€ 3.20"}
        ],
        "totale": 2
    })
