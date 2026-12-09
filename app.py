from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

conexao = sqlite3.connect(":memory:", check_same_thread=False)
cursor = conexao.cursor()
cursor.execute("CREATE TABLE leads (nome TEXT, telefone TEXT UNIQUE, problema TEXT, status TEXT)")

def classificar_lead(lead):
    problema = lead["Problema"].strip().lower()
    if lead["Nome"].strip() == "":
        return "Rejeitado - falta o nome"
    elif len(lead["Telefone"].strip()) < 10:
        return "Rejeitado - telefone inválido"
    elif "gela" in problema or "esquent" in problema:
        return "Urgente"
    else:
        return "Normal"

@app.route("/lead", methods=["POST"])
def receber_lead():
    lead = request.get_json(silent=True)
    try:
        status = classificar_lead(lead)
    except (KeyError, TypeError):
        return jsonify({"erro": "Dados incompletos"}), 400
    try:
        cursor.execute("INSERT INTO leads VALUES (?, ?, ?, ?)",
                       (lead["Nome"], lead["Telefone"], lead["Problema"], status))
        conexao.commit()
    except sqlite3.IntegrityError:
        return jsonify({"erro": "Lead duplicado"}), 409
    return jsonify({"status": status}), 201

@app.route("/relatorio", methods=["GET"])
def relatorio():
    cursor.execute("SELECT status, COUNT(*) FROM leads GROUP BY status")
    return jsonify(dict(cursor.fetchall()))

cliente = app.test_client()
leads_teste = [
    {"Nome": "Maria", "Telefone": "(555) 123-4567", "Problema": "Meu ar parou de gelar"},
    {"Nome": "Maria", "Telefone": "(555) 123-4567", "Problema": "Vazamento"},
    {"Nome": "Carlos"},
    {"Nome": "Ana", "Telefone": "(555) 000-1111", "Problema": "Vazamento"},
]
for lead in leads_teste:
    r = cliente.post("/lead", json=lead)
    print(r.status_code, r.get_json())

print(cliente.get("/relatorio").get_json())
