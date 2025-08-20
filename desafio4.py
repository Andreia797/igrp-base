# DESAFIO 4 - Agenda com opções de adicionar, visualizar, buscar e remover contatos

agenda = []

def adicionar_contato():
    nome = input("Digite o nome do contato: ")
    telefone = input("Digite o telefone: ")
    agenda.append({"nome": nome, "telefone": telefone})
    print("Contato adicionado com sucesso!")

def visualizar_contatos():
    if not agenda:
        print("Agenda vazia.")
    else:
        for i, contato in enumerate(agenda, 1):
            print(f"{i}. {contato['nome']} - {contato['telefone']}")

def buscar_contato():
    nome = input("Digite o nome para buscar: ")
    encontrados = [c for c in agenda if c["nome"].lower() == nome.lower()]
    if encontrados:
        for contato in encontrados:
            print(f"{contato['nome']} - {contato['telefone']}")
    else:
        print("Contato não encontrado.")

def remover_contato():
    nome = input("Digite o nome do contato para remover: ")
    for contato in agenda:
        if contato["nome"].lower() == nome.lower():
            agenda.remove(contato)
            print("Contato removido.")
            return
    print("Contato não encontrado.")

while True:
    print("\nMenu da Agenda:")
    print("1. Adicionar contato")
    print("2. Visualizar contatos")
    print("3. Buscar contato")
    print("4. Remover contato")
    print("5. Sair")
    
    opcao = input("Escolha uma opção (1-5): ")
    
    if opcao == "1":
        adicionar_contato()
    elif opcao == "2":
        visualizar_contatos()
    elif opcao == "3":
        buscar_contato()
    elif opcao == "4":
        remover_contato()
    elif opcao == "5":
        print("Saindo da agenda. Até logo!")
        break
    else:
        print("Opção inválida.")
