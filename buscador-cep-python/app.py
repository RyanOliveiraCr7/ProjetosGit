import requests


# =========================
# Função 1 - Buscar por CEP
# =========================
def buscar_cep(cep):
    cep = cep.replace("-", "").strip()

    if len(cep) != 8 or not cep.isdigit():
        print("CEP inválido! Use 8 dígitos.")
        return

    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        resposta = requests.get(url, timeout=5)
        dados = resposta.json()

        if dados.get("erro"):
            print("CEP não encontrado.")
            return

        print("\n=== RESULTADO ===")
        print("CEP:       ", dados.get("cep"))
        print("Logradouro:", dados.get("logradouro"))
        print("Bairro:    ", dados.get("bairro"))
        print("Cidade:    ", dados.get("localidade"), "-", dados.get("uf"))
        print("DDD:       ", dados.get("ddd"))
        print("=================\n")

    except requests.exceptions.ConnectionError:
        print("Erro de conexão. Verifique sua internet.")


# ==================================
# Função 2 - Buscar por Endereço
# ==================================
def buscar_endereco(uf, cidade, logradouro):
    url = f"https://viacep.com.br/ws/{uf}/{cidade}/{logradouro}/json/"

    try:
        resposta = requests.get(url, timeout=5)
        dados = resposta.json()

        if not dados:
            print("Nenhum endereço encontrado.")
            return

        print(f"\n{len(dados)} resultado(s) encontrado(s):")

        for item in dados:
            print("\nCEP:       ", item.get("cep"))
            print("Logradouro:", item.get("logradouro"))
            print("Bairro:    ", item.get("bairro"))
            print("Cidade:    ", item.get("localidade"), "-", item.get("uf"))

    except requests.exceptions.ConnectionError:
        print("Erro de conexão. Verifique sua internet.")


# =========================
# Menu principal
# =========================
while True:
    print("\n===== BUSCADOR DE CEP =====")
    print("1 - Buscar endereço pelo CEP")
    print("2 - Buscar CEP pelo endereço")
    print("0 - Sair")

    opcao = input("\nEscolha: ")

    if opcao == "1":
        cep = input("Digite o CEP: ")
        buscar_cep(cep)

    elif opcao == "2":
        uf = input("Estado (ex: SP): ").upper()
        cidade = input("Cidade (ex: SaoPaulo): ")
        logradouro = input("Logradouro (ex: Avenida Paulista): ")
        buscar_endereco(uf, cidade, logradouro)

    elif opcao == "0":
        print("Até mais!")
        break

    else:
        print("Opção inválida.")