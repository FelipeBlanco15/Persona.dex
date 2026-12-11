from flask import Flask, jsonify, abort, request, send_from_directory
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder=os.path.join(BASE_DIR, "static"), static_url_path="")

DATA_DIR = os.path.join(BASE_DIR, "data")
PERSONAS = []

for fname in sorted(os.listdir(DATA_DIR)):
    if fname.endswith(".json"):
        with open(os.path.join(DATA_DIR, fname), encoding="utf-8") as f:
            PERSONAS.extend(json.load(f))

# Gera os IDs sequenciais (#001, #002...) a partir da ordem de carregamento
for i, persona in enumerate(PERSONAS, start=1):
    persona["id"] = i

import re
import unicodedata

SPRITE_DIR = os.path.join(BASE_DIR, "static", "sprites")
ARQUIVOS_SPRITES = os.listdir(SPRITE_DIR) if os.path.isdir(SPRITE_DIR) else []

def normalizar_nome(nome):
    nome = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", nome.lower())

for persona in PERSONAS:
    chave = normalizar_nome(persona["name"])
    persona["sprite"] = None
    for arquivo in ARQUIVOS_SPRITES:
        if normalizar_nome(os.path.splitext(arquivo)[0]) == chave:
            persona["sprite"] = f"/sprites/{arquivo}"
            break


@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.get("/api/personas")
def list_personas():
    """
    Filtros opcionais:
      ?game=Persona 5
      ?arcana=Fool
      ?q=izanagi
    """
    game = request.args.get("game")
    arcana = request.args.get("arcana")
    q = request.args.get("q", "").lower()

    results = PERSONAS
    if game:
        results = [p for p in results if p["game"].lower() == game.lower()]
    if arcana:
        results = [p for p in results if p["arcana"].lower() == arcana.lower()]
    if q:
        results = [p for p in results if q in p["name"].lower()]

    return jsonify({"count": len(results), "results": results})


@app.get("/api/personas/<int:persona_id>")
def get_persona(persona_id):
    persona = next((p for p in PERSONAS if p["id"] == persona_id), None)
    if persona is None:
        abort(404, description="Persona não encontrada")
    return jsonify(persona)


@app.get("/api/arcanas")
def list_arcanas():
    arcanas = sorted({p["arcana"] for p in PERSONAS})
    return jsonify(arcanas)


@app.get("/api/games")
def list_games():
    games = sorted({p["game"] for p in PERSONAS})
    return jsonify(games)


@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": str(e.description)}), 404


if __name__ == "__main__":
        app.run(debug=True, port=5001)