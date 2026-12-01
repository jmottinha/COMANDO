import cinePython 


def ler_filmes_csv(caminho):
    """Lê um arquivo CSV de filmes e retorna uma lista de dicionários."""
    filmes_lidos = []

    with open(caminho, "r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")

        for linha in leitor:
            filme = {
                "codigo": linha["codigo"].strip(),
                "titulo": linha["titulo"].strip(),
                "genero": linha["genero"].strip(),
                "duracao": int(linha["duracao"].strip()),
                "classificacao": linha["classificacao"].strip(),
            }
            filmes_lidos.append(filme)

    return filmes_lidos


def listar_filmes(filmes):
    """Exibe os filmes recebidos na lista informada."""
    if not filmes:
        print("\nNenhum filme cadastrado.")
        return

    for filme in filmes:
        print(
            f"[{filme['codigo']}] {filme['titulo']} | "
            f"Gênero: {filme['genero']} | "
            f"Duração: {filme['duracao']} min | "
            f"Classificação: {filme['classificacao']}"
        )


def mostrar_menu():
    """Exibe as opções disponíveis no menu principal."""
    print("\n=== MENU DE FILMES ===")
    print("1 - Cadastrar filme")
    print("2 - Listar filmes cadastrados")
    print("5 - Ler filmes do CSV")
    print("0 - Sair")


def executar_menu(filmes, classificacoes, caminho_csv):
    """Controla o fluxo principal do menu e integra a leitura do CSV."""
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            codigo = input("Código: ").strip()
            titulo = input("Título: ").strip()
            genero = input("Gênero: ").strip()

            try:
                duracao = int(input("Duração (min): ").strip())
            except ValueError:
                print("Duração inválida. Digite um número inteiro.")
                continue

            classificacao = input(f"Classificação {classificacoes}: ").strip().upper()
            if classificacao not in classificacoes:
                print("Classificação inválida.")
                continue

            filmes.append(
                {
                    "codigo": codigo,
                    "titulo": titulo,
                    "genero": genero,
                    "duracao": duracao,
                    "classificacao": classificacao,
                }
            )
            print("Filme cadastrado com sucesso!")

        elif opcao == "2":
            print("\nFILMES CADASTRADOS:")
            listar_filmes(filmes)

        elif opcao == "5":
            try:
                filmes_lidos = ler_filmes_csv(caminho_csv)
            except FileNotFoundError:
                print("Arquivo filmes.csv não encontrado.")
            except (KeyError, ValueError):
                print("Confira o cabeçalho e as durações do CSV.")
            else:
                print("\nFILMES LIDOS DO ARQUIVO:")
                listar_filmes(filmes_lidos)

        elif opcao == "0":
            print("Encerrando o programa...")
            break

        else:
            print("Opção inválida. Tente novamente.")