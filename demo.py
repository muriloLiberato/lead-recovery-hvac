import sqlite3
import smtplib
from email.message import EmailMessage
from google.colab import userdata

conexao = sqlite3.connect(":memory:")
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


def enviar_alerta(lead, status):
    usuario = userdata.get("EMAIL_REMETENTE")
    senha = userdata.get("EMAIL_SENHA_APP")
    msg = EmailMessage()
    msg["Subject"] = "ALERTA " + status + ": novo lead"
    msg["From"] = usuario
    msg["To"] = usuario
    msg.set_content(
        "Nome: " + lead["Nome"] + "\n"
        "Telefone: " + lead["Telefone"] + "\n"
        "Problema: " + lead["Problema"] + "\n"
        "Status: " + status
    )
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
            servidor.login(usuario, senha)
            servidor.send_message(msg)
        return True
    except Exception:
        return False


def processar_lead(lead):
    try:
        status = classificar_lead(lead)
    except (KeyError, TypeError):
        return "Dados incompletos"
    try:
        cursor.execute("INSERT INTO leads VALUES (?, ?, ?, ?)",
                       (lead["Nome"], lead["Telefone"], lead["Problema"], status))
        conexao.commit()
    except sqlite3.IntegrityError:
        return "Lead duplicado"
    if status == "Urgente":
        if enviar_alerta(lead, status):
            return status + " (alerta enviado)"
        return status + " (alerta falhou)"
    return status


leads_demo = [
    {"Nome": "Maria", "Telefone": "(555) 123-4567", "Problema": "Meu ar parou de gelar"},
    {"Nome": "Ana", "Telefone": "(555) 000-1111", "Problema": "Quero orçamento de instalação"},
    {"Nome": "Carlos", "Telefone": "12345", "Problema": "Vazamento"},
    {"Nome": "Maria", "Telefone": "(555) 123-4567", "Problema": "Meu ar parou de gelar"},
    {"Nome": "Paulo"},
]

print("=== DEMONSTRAÇÃO: Lead Recovery HVAC ===")
for lead in leads_demo:
    print(lead.get("Nome", "?"), "->", processar_lead(lead))

cursor.execute("SELECT status, COUNT(*) FROM leads GROUP BY status")
print("Relatório:", dict(cursor.fetchall()))
