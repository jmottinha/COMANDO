# Lista que armazenará os dicionários dos filmes.
filmes = []

# Opções fixas de classificação.
classificacoes = ("L", "10", "12", "14", "16", "18")

while True:
    print("\n===== CINEPYTHON =====")
    print("1 - Cadastrar filme")
    print("2 - Listar filmes")
    print("3 - Remover filme")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        # Nesta versão, o código é armazenado como texto.
        codigo = input("Código do filme: ").strip()
        titulo = input("Título do filme: ").strip()
        genero = input("Gênero do filme: ").strip()

        # Verifica os campos obrigatórios antes de continuar.
        if codigo == "" or titulo == "" or genero == "":
            print("Código, título e gênero são obrigatórios.")

        else:
            # Percorre os registros para verificar duplicidades.
            codigo_repetido = False
            titulo_repetido = False

            for filme in filmes:
                if filme["codigo"] == codigo:
                    codigo_repetido = True

                if filme["titulo"] == titulo:
                    titulo_repetido = True

            if codigo_repetido:
                print("Este código já está cadastrado.")

            elif titulo_repetido:
                print("Este filme já está cadastrado.")

            else:
                # Recebe a duração como texto antes da conversão.
                duracao_texto = input(
                    "Duração em minutos inteiros: "
                ).strip()

                # Aceita apenas os algarismos de 0 a 9.
                duracao_valida = duracao_texto != ""

                for caractere in duracao_texto:
                    if caractere not in "0123456789":
                        duracao_valida = False

                if not duracao_valida:
                    print("Digite a duração usando números inteiros.")

                else:
                    duracao = int(duracao_texto)

                    if duracao <= 0:
                        print("A duração deve ser maior que zero.")

                    else:
                        print("\nCLASSIFICAÇÕES DISPONÍVEIS:")

                        # Utiliza a tupla para apresentar as opções.
                        for classificacao in classificacoes:
                            print("-", classificacao)

                        escolha = input(
                            "Classificação do filme: "
                        ).strip()

                        # Utiliza a tupla para validar a escolha.
                        if escolha not in classificacoes:
                            print("Classificação inválida.")

                        else:
                            # Monta o dicionário do novo filme.
                            novo_filme = {
                                "codigo": codigo,
                                "titulo": titulo,
                                "genero": genero,
                                "duracao": duracao,
                                "classificacao": escolha
                            }

                            # Acrescenta o registro à lista.
                            filmes.append(novo_filme)

                            print("Filme cadastrado com sucesso!")

    elif opcao == "2":
        if len(filmes) == 0:
            print("Nenhum filme cadastrado.")

        else:
            print("\nFILMES CADASTRADOS:")

            # Cada elemento da lista agora é um dicionário.
            for filme in filmes:
                print("--------------------")
                print("Código:", filme["codigo"])
                print("Título:", filme["titulo"])
                print("Gênero:", filme["genero"])
                print("Duração:", filme["duracao"], "minutos")
                print("Classificação:", filme["classificacao"])

    elif opcao == "3":
        titulo = input(
            "Digite o título do filme para remover: "
        ).strip()

        # Guarda o registro encontrado para removê-lo
        # depois que o percurso da lista terminar.
        filme_encontrado = None

        for filme in filmes:
            if filme["titulo"] == titulo:
                filme_encontrado = filme
                break

        # None representa a ausência de um registro encontrado.
        if filme_encontrado is None:
            print("Filme não encontrado.")

        else:
            filmes.remove(filme_encontrado)
            print("Filme removido com sucesso!")

    elif opcao == "0":
        print("Encerrando o CinePython...")
        break

    else:
        print("Opção inválida. Tente novamente.")