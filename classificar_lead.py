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


assert classificar_lead({"Nome": "Maria", "Telefone": "(555) 123-4567", "Problema": "Não gela / não esquenta"}) == "Urgente"
assert classificar_lead({"Nome": "", "Telefone": "(555) 123-4567", "Problema": "Vazamento"}) == "Rejeitado - falta o nome"
assert classificar_lead({"Nome": "Carlos", "Telefone": "12345", "Problema": "Vazamento"}) == "Rejeitado - telefone inválido"
assert classificar_lead({"Nome": "Ana", "Telefone": "(555) 000-1111", "Problema": "Vazamento"}) == "Normal"

print("Todos os testes passaram!")
