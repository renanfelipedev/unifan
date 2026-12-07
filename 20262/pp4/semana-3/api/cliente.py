import requests

BASE_URL = "http://127.0.0.1:5000"


def criar_enquete():
    # TODO: enviar POST para f"{BASE_URL}/enquetes"
    pass


def listar_enquetes():
    response = requests.get(f"{BASE_URL}/enquetes")
    if response.status_code == 200:
        enquetes = response.json()
        print("\n=== Enquetes Disponíveis ===")
        for enquete in enquetes.values():
            print(
                f"[{enquete['id']}] {enquete['pergunta']} "
                f"(Sim: {enquete['sim']} | Não: {enquete['nao']})"
            )
    else:
        print(f"Erro ao listar enquetes: {response.status_code}")


def votar():
    # TODO: enviar POST para f"{BASE_URL}/enquetes/{enquete_id}/votar"
    pass


def resultado():
    # TODO: enviar GET para f"{BASE_URL}/enquetes/{enquete_id}/resultado"
    pass


def menu():
    while True:
        print("\n=== Sistema de Enquetes ===")
        print("1. Listar enquetes")
        print("2. Criar enquete")
        print("3. Votar em uma enquete")
        print("4. Ver resultado de uma enquete")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()

        try:
            if opcao == "1":
                listar_enquetes()
            elif opcao == "2":
                criar_enquete()
            elif opcao == "3":
                votar()
            elif opcao == "4":
                resultado()
            elif opcao == "0":
                print("Encerrando cliente...")
                break
            else:
                print("Opção inválida.")
        except requests.exceptions.ConnectionError:
            print(f"Não foi possível conectar ao servidor em {BASE_URL}.")


if __name__ == "__main__":
    menu()
