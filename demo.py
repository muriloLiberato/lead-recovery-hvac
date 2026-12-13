import sqlite3
import smtplib
from email.message import EmailMessage
from google.colab import userdata

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE leads (name TEXT, phone TEXT UNIQUE, issue TEXT, status TEXT)")

URGENT_WORDS = ["not cooling", "stopped cooling", "no cold air", "no heat", "not heating",
                "burning smell", "smoke", "sparking", "leaking", "breaker"]


def classify_lead(lead):
    issue = lead["Issue"].strip().lower()
    if lead["Name"].strip() == "":
        return "Rejected - missing name"
    if len(lead["Phone"].strip()) < 10:
        return "Rejected - invalid phone"
    for word in URGENT_WORDS:
        if word in issue:
            return "Urgent"
    return "Normal"


def send_alert(lead, status):
    user = userdata.get("EMAIL_REMETENTE")
    password = userdata.get("EMAIL_SENHA_APP")
    msg = EmailMessage()
    msg["Subject"] = "URGENT lead: new service request"
    msg["From"] = user
    msg["To"] = user
    msg.set_content(
        "Name: " + lead["Name"] + "\n"
        "Phone: " + lead["Phone"] + "\n"
        "Issue: " + lead["Issue"] + "\n"
        "Status: " + status
    )
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(user, password)
            server.send_message(msg)
        return True
    except Exception:
        return False


def process_lead(lead):
    try:
        status = classify_lead(lead)
    except (KeyError, TypeError):
        return "Incomplete data"
    try:
        cur.execute("INSERT INTO leads VALUES (?, ?, ?, ?)",
                    (lead["Name"], lead["Phone"], lead["Issue"], status))
        conn.commit()
    except sqlite3.IntegrityError:
        return "Duplicate lead"
    if status == "Urgent":
        if send_alert(lead, status):
            return status + " (alert sent)"
        return status + " (alert failed)"
    return status


demo_leads = [
    {"Name": "Mike", "Phone": "(555) 123-4567", "Issue": "My AC stopped cooling and it is 100 degrees"},
    {"Name": "Anna", "Phone": "(555) 000-1111", "Issue": "I want a quote to install a new system"},
    {"Name": "Carlos", "Phone": "12345", "Issue": "Water on the floor"},
    {"Name": "Mike", "Phone": "(555) 123-4567", "Issue": "My AC stopped cooling and it is 100 degrees"},
    {"Name": "Paul"},
]

print("=== DEMO: HVAC Lead Recovery ===")
for lead in demo_leads:
    print(lead.get("Name", "?"), "->", process_lead(lead))

cur.execute("SELECT status, COUNT(*) FROM leads GROUP BY status")
print("Report:", dict(cur.fetchall()))
