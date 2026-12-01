import csv


def mostrar_menu():
    print("\n====== CINEPYTHON ======")
    print("1 - Cadastrar filme")
    print("2 - Listar filmes")
    print("3 - Remover filme")
    print("4 - Atualizar filme")
    print("5 - Salvar alterações no CSV")
    print("0 - Sair")
    return input("Escolha uma opção: ").strip()


def validar_duracao(texto):
    # Confere os caracteres antes da conversão para inteiro.
    texto = texto.strip()
    if texto == "":
        return False
    for caractere in texto:
        if caractere not in "0123456789":
            return False
    # Pelo menos um algarismo diferente de zero indica um valor positivo.
    # A conversão também pode recusar entradas excessivamente longas.
    try:
        return int(texto) > 0
    except ValueError:
        return False


def codigo_existe(filmes, codigo):
    for filme in filmes:
        if filme["codigo"].lower() == codigo.strip().lower():
            return True
    return False


def titulo_existe(filmes, titulo):
    for filme in filmes:
        if filme["titulo"].lower() == titulo.strip().lower():
            return True
    return False


def mostrar_classificacoes(classificacoes):
    print("\nCLASSIFICAÇÕES DISPONÍVEIS:")
    for classificacao in classificacoes:
        print("-", classificacao)


def buscar_filme_por_codigo(filmes, codigo):
    codigo = codigo.strip().lower()

    for filme in filmes:
        if filme["codigo"].lower() == codigo:
            return filme

    return None


def cadastrar_filme(filmes, classificacoes):
    codigo = input("Código do filme: ").strip()
    titulo = input("Título do filme: ").strip()
    genero = input("Gênero do filme: ").strip()

    if codigo == "" or titulo == "" or genero == "":
        print("Código, título e gênero são obrigatórios.")
        return False
    if codigo_existe(filmes, codigo):
        print("Este código já está cadastrado.")
        return False
    if titulo_existe(filmes, titulo):
        print("Este filme já está cadastrado.")
        return False

    duracao_texto = input("Duração em minutos inteiros: ").strip()
    if not validar_duracao(duracao_texto):
        print("A duração deve ser um inteiro maior que zero.")
        return False

    mostrar_classificacoes(classificacoes)
    escolha = input("Classificação do filme: ").strip().upper()
    if escolha not in classificacoes:
        print("Classificação inválida.")
        return False

    filmes.append({
        "codigo": codigo,
        "titulo": titulo,
        "genero": genero,
        "duracao": int(duracao_texto),
        "classificacao": escolha
    })
    return True


def listar_filmes(filmes):
    if len(filmes) == 0:
        print("Nenhum filme cadastrado.")
        return
    for filme in filmes:
        print("--------------------")
        print("Código:", filme["codigo"])
        print("Título:", filme["titulo"])
        print("Gênero:", filme["genero"])
        print("Duração:", filme["duracao"], "minutos")
        print("Classificação:", filme["classificacao"])


def remover_filme(filmes):
    codigo = input(
        "Código do filme que deseja remover: "
    ).strip()

    filme_encontrado = buscar_filme_por_codigo(
        filmes,
        codigo
    )

    if filme_encontrado is None:
        print("Filme não encontrado.")
        return False

    print("\nFILME SELECIONADO:")
    listar_filmes([filme_encontrado])

    confirmacao = input(
        "Digite S para confirmar a exclusão: "
    ).strip().upper()

    if confirmacao != "S":
        print("Exclusão cancelada.")
        return False

    filmes.remove(filme_encontrado)

    return True


def atualizar_filme(filmes, classificacoes):
    codigo = input(
        "Código do filme que deseja atualizar: "
    ).strip()

    filme_encontrado = buscar_filme_por_codigo(
        filmes,
        codigo
    )

    if filme_encontrado is None:
        print("Filme não encontrado.")
        return False

    print("\nDADOS ATUAIS:")
        listar_filmes([filme_encontrado])
    
    # Entradas temporárias: o registro ainda não muda.
    novo_titulo = input("Novo título: ").strip()
    novo_genero = input("Novo gênero: ").strip()

    duracao_texto = input(
        "Nova duração em minutos: "
    ).strip()

    mostrar_classificacoes(classificacoes)

    nova_classificacao = input(
        "Nova classificação: "
    ).strip().upper()

    if novo_titulo == "" or novo_genero == "":
        print("Título e gênero são obrigatórios.")
        return False

    for filme in filmes:
        # Ignora o próprio registro.
        if filme["codigo"].lower() != codigo.lower():
            if filme["titulo"].lower() == novo_titulo.lower():
                print("Outro filme já possui esse título.")
                return False

    if not validar_duracao(duracao_texto):
        print("A duração deve ser um inteiro positivo.")
        return False

    if nova_classificacao not in classificacoes:
        print("Classificação inválida.")
        return False

    # Altera somente depois de validar tudo.
    filme_encontrado["titulo"] = novo_titulo
    filme_encontrado["genero"] = novo_genero
    filme_encontrado["duracao"] = int(duracao_texto)
    filme_encontrado["classificacao"] = nova_classificacao

    return True


def ler_filmes_csv(caminho, classificacoes):
    # Retorna uma coleção separada. Não modifica o cadastro principal.
    filmes_lidos = []
    campos = ("codigo", "titulo", "genero", "duracao", "classificacao")
    with open(caminho, "r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")
        if leitor.fieldnames is None:
            raise ValueError("O CSV está vazio ou não possui cabeçalho.")
        for campo in campos:
            if campo not in leitor.fieldnames:
                raise ValueError("Campo ausente no cabeçalho: " + campo)

        for linha in leitor:
            # Campos ausentes ou extras indicam uma linha malformada.
            if None in linha:
                raise ValueError("Há uma linha com colunas extras.")
            for campo in campos:
                if linha[campo] is None:
                    raise ValueError("Há uma linha com campos ausentes.")

            codigo = linha["codigo"].strip()
            titulo = linha["titulo"].strip()
            genero = linha["genero"].strip()
            duracao_texto = linha["duracao"].strip()
            classificacao = linha["classificacao"].strip().upper()

            if codigo == "" or titulo == "" or genero == "":
                raise ValueError("O CSV contém campos obrigatórios vazios.")
            if codigo_existe(filmes_lidos, codigo):
                raise ValueError("O CSV contém código repetido: " + codigo)
            if titulo_existe(filmes_lidos, titulo):
                raise ValueError("O CSV contém título repetido: " + titulo)
            if not validar_duracao(duracao_texto):
                raise ValueError("Duração inválida no filme: " + codigo)
            if classificacao not in classificacoes:
                raise ValueError("Classificação inválida no filme: " + codigo)

            filmes_lidos.append({
                "codigo": codigo,
                "titulo": titulo,
                "genero": genero,
                "duracao": int(duracao_texto),
                "classificacao": classificacao
            })
    return filmes_lidos


def salvar_filmes_csv(caminho, filmes):
    campos = ("codigo", "titulo", "genero", "duracao", "classificacao")

    with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos, delimiter=";")
        escritor.writeheader()
        escritor.writerows(filmes)


def executar_menu(filmes, classificacoes, caminho_csv):
    alteracoes_pendentes = False

    while True:
        opcao = mostrar_menu()

        if opcao == "1":
            if cadastrar_filme(filmes, classificacoes):
                alteracoes_pendentes = True
                print("Filme cadastrado na memória.")
                print("Utilize a opção 5 para salvar.")

        elif opcao == "2":
            listar_filmes(filmes)

        elif opcao == "3":
            if remover_filme(filmes):
                alteracoes_pendentes = True
                print("Filme removido da memória.")
                print("Utilize a opção 5 para salvar.")

        elif opcao == "4":
            if atualizar_filme(filmes, classificacoes):
                alteracoes_pendentes = True
                print("Filme atualizado na memória.")
                print("Utilize a opção 5 para salvar.")

        elif opcao == "5":
            try:
                salvar_filmes_csv(caminho_csv, filmes)
            except (OSError, UnicodeError, ValueError, csv.Error) as erro:
                print("Não foi possível salvar:", erro)
                print("As alterações continuam na memória.")
            else:
                alteracoes_pendentes = False
                print("Dados salvos no CSV com sucesso!")

        elif opcao == "0":
            if alteracoes_pendentes:
                confirmacao = input(
                    "Há alterações não salvas. "
                    "Sair sem salvar? Digite S para confirmar: "
                ).strip().upper()

                if confirmacao != "S":
                    continue

            print("Encerrando o CinePython...")
            break

        else:
            print("Opção inválida. Tente novamente.")