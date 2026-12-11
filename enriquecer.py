import json
import os
import re
import unicodedata

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
FONTE = os.path.join(BASE, "megaten-fusion-tool-master", "megaten-fusion-tool-master", "src", "app")

# Cada jogo tem uma lista de fontes. Se a persona não estiver na primeira, procura na seguinte.
FONTES = {
    "Persona 1": [
        os.path.join(FONTE, "p1", "data", "demon-data.json"),
    ],
    "Persona 2": [
        os.path.join(FONTE, "p2t", "data", "demon-data.json"),
        os.path.join(FONTE, "p2b", "data", "demon-data.json"),
    ],
    "Persona 3": [
        os.path.join(FONTE, "p3", "data", "fes-demon-data.json"),
        os.path.join(FONTE, "p3", "data", "van-demon-data.json"),
    ],
    "Persona 4": [
        os.path.join(FONTE, "p4", "data", "golden-demon-data.json"),
        os.path.join(FONTE, "p4", "data", "demon-data.json"),
    ],
    "Persona 5": [
        os.path.join(FONTE, "p5", "data", "roy-demon-data.json"),
        os.path.join(FONTE, "p5", "data", "demon-data.json"),
    ],
}

STATS = ["St", "Ma", "En", "Ag", "Lu"]


def normalizar(nome):
    nome = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", nome.lower())


def detalhes_de(dados):
    return {
        "inherits": dados.get("inherits"),
        "resists": dados.get("resists"),
        "stats": dict(zip(STATS, dados.get("stats", []))),
        "steps": dict(zip(STATS, dados.get("steps", []))),
        "skills": dados.get("skills", {}),
    }


def montar_indice(caminhos):
    indice = {}
    for caminho in caminhos:
        with open(caminho, encoding="utf-8") as f:
            fonte = json.load(f)
        for nome, dados in fonte.items():
            indice.setdefault(normalizar(nome), dados)
    return indice


for jogo, caminhos in FONTES.items():
    indice = montar_indice(caminhos)

    for fname in sorted(os.listdir(DATA)):
        if not fname.endswith(".json"):
            continue
        caminho = os.path.join(DATA, fname)
        with open(caminho, encoding="utf-8") as f:
            personas = json.load(f)

        do_jogo = [p for p in personas if p["game"] == jogo]
        if not do_jogo:
            continue

        achadas = 0
        nao_achadas = []
        for p in do_jogo:
            dados = indice.get(normalizar(p["name"]))
            if dados:
                p["detalhes"] = detalhes_de(dados)
                achadas += 1
            else:
                nao_achadas.append(p["name"])

        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(personas, f, ensure_ascii=False, indent=2)

        print(f"{fname}: {achadas} de {len(do_jogo)} personas com detalhes")
        if nao_achadas:
            print(f"  não encontradas: {', '.join(nao_achadas)}")

print("Pronto.")