#15. Mini-sistema integrado

estoque = ["Cabo HDMI", "Adaptador USB"]

while True:
    print("\n--- CONTROLE DE ESTOQUE ---")
    print("1-Listar | 2-Adicionar | 3-Remover | 4-Sair")
    opcao = input("Opção: ")

    match opcao:
        case "1":
            print("Itens em estoque:")
            for item in estoque:
                print("-", item)
        case "2":
            novo_item = input("Nome do novo produto: ")
            estoque.append(novo_item)
            print("Produto cadastrado!")
        case "3":
            item_remover = input("Nome do produto para remover: ")
            if item_remover in estoque:
                estoque.remove(item_remover)
                print("Produto removido!")
            else:
                print("Registro não encontrado.")
        case "4":
            print("Saindo do sistema...")
            break
        case _:
            print("Opção inválida.")