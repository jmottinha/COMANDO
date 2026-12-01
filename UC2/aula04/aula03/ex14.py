#14. Menu de consultas

filmes = ["Matrix", "Avatar"]

while True:
    print("\n1-Listar | 2-Adicionar | 3-Sair")
    opcao = input("Escolha uma opção: ")

    match opcao:
        case "1":
            for filme in filmes:
                print("-", filme)
        case "2":
            novo = input("Nome do filme: ")
            filmes.append(novo)
            print("Filme adicionado!")
        case "3":
            print("Encerrando o sistema...")
            break
        case _:
            print("Opção inválida.")