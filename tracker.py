import json
from datetime import datetime

DATA_FILE = "data.json"

def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def add_application():
    company = input("Empresa: ")
    position = input("Cargo: ")
    status = input("Status (Aplicado / Entrevista / Rejeitado / Aprovado): ")

    application = {
        "empresa": company,
        "cargo": position,
        "status": status,
        "data": datetime.now().strftime("%d/%m/%Y")
    }

    data = load_data()
    data.append(application)
    save_data(data)

    print("✅ Vaga adicionada com sucesso!")

def list_applications():
    data = load_data()
    if not data:
        print("Nenhuma vaga cadastrada.")
        return

    for i, app in enumerate(data, start=1):
        print(f"\n{i}. {app['empresa']} - {app['cargo']}")
        print(f"   Status: {app['status']} | Data: {app['data']}")

def menu():
    while True:
        print("\n=== Job Application Tracker ===")
        print("1 - Adicionar vaga")
        print("2 - Listar vagas")
        print("0 - Sair")

        choice = input("Escolha: ")

        if choice == "1":
            add_application()
        elif choice == "2":
            list_applications()
        elif choice == "0":
            break
        else:
            print("Opção inválida!")

menu()