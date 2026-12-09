from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

conexao = sqlite3.connect(":memory:", check_same_thread=False)
cursor = conexao.cursor()
cursor.execute("CREATE TABLE leads (nome TEXT, telefone TEXT, problema TEXT, status TEXT)")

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
    lead = request.get_json()
    status = classificar_lead(lead)
    cursor.execute(
        "INSERT INTO leads VALUES (?, ?, ?, ?)",
        (lead["Nome"], lead["Telefone"], lead["Problema"], status)
    )
    conexao.commit()
    return jsonify({"status": status})

@app.route("/relatorio", methods=["GET"])
def relatorio():
    cursor.execute("SELECT status, COUNT(*) FROM leads GROUP BY status")
    return jsonify(dict(cursor.fetchall()))

cliente = app.test_client()
cliente.post("/lead", json={"Nome": "Maria", "Telefone": "(555) 123-4567", "Problema": "Meu ar parou de gelar"})
cliente.post("/lead", json={"Nome": "Ana", "Telefone": "(555) 000-1111", "Problema": "Vazamento"})
cliente.post("/lead", json={"Nome": "Carlos", "Telefone": "12345", "Problema": "Orçamento de instalação"})

print(cliente.get("/relatorio").get_json())
