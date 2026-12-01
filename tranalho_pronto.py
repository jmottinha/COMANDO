alunos = []

print("\n==== Sistema Educacional ====")
print("1 - Realizar matricula")
print("2 - Listar")
print("3 - Atualizar dados da matricula")
print("4 - Remover aluno")
print("5 - Sair")

while True:
    escolha = input("Escolha uma opção: ").strip()

    if escolha == "1":
        print("\n==== CADASTRO DE ALUNO ====")

        nome = input("Nome: ").strip().title()
        idade_str = input("Idade: ").strip()
        turma_str = input("Turma: ").strip()
        contato_str = input("Contato: ").strip()
        nota_str = input("Nota do aluno: ").strip()
        matricula_str = input("Matrícula: ").strip()

        
        if (
            nome == ""
            or idade_str == ""
            or turma_str == ""
            or contato_str == ""
            or matricula_str == ""
            or nota_str == ""
        ):
            print("Preencha todos os campos!")
        else:
            idade = int(idade_str)
            turma = int(turma_str)
            contato = int(contato_str)
            nota = int(nota_str)
            matricula = int(matricula_str)

            matricula_existe = False
            for aluno in alunos:
                if aluno["matricula"] == matricula:
                    matricula_existe = True
                    break

            if matricula_existe:
                print("Matrícula já cadastrada!")
            else:
                novo_aluno = {
                    "nome": nome,
                    "idade": idade,
                    "turma": turma,
                    "contato": contato,
                    "nota": nota,
                    "matricula": matricula,
                }
                alunos.append(novo_aluno)
                print("Aluno cadastrado com sucesso!")

    elif escolha == "2":
        print("\n==== Alunos ====")

        if not alunos:
            print("Nenhum aluno cadastrado!")
        else:
            for aluno in alunos:
                print(
                    f"Nome: {aluno['nome']} | Idade: {aluno['idade']} | "
                    f"Turma: {aluno['turma']} | Contato: {aluno['contato']} | "
                    f"Nota: {aluno['nota']} | Matrícula: {aluno['matricula']}"
                )

    elif escolha == "3":
        print("\n=== ATUALIZAR DADOS DA MATRÍCULA ===")
        codigo_str = input("Número da matrícula que deseja atualizar: ").strip()

        if not codigo_str.isdigit():
            print("Matrícula inválida! Digite apenas números.")
            continue

        codigo = int(codigo_str)
        aluno_encontrado = None

        for aluno in alunos:
            if aluno["matricula"] == codigo:
                aluno_encontrado = aluno
                break

        if aluno_encontrado is None:
            print("Matrícula não encontrada! Operação cancelada.")
        else:
            print("\nDADOS ATUAIS:")
            print(
                f"Nome: {aluno_encontrado['nome']} | Idade: {aluno_encontrado['idade']} | "
                f"Turma: {aluno_encontrado['turma']} | Contato: {aluno_encontrado['contato']} | "
                f"Nota: {aluno_encontrado['nota']} | Matrícula: {aluno_encontrado['matricula']}"
            )
            
                 
            
        novo_nome = input("Digite o nome do aluno: ").strip().title()
        nova_matricula_str = input("Digite o novo número da matrícula: ").strip()
        nova_idade_str = input("Idade: ").strip()
        nova_turma_str = input("Turma: ").strip()
        novo_contato_str = input("Contato: ").strip()
        nova_nota_str = input("Nota do aluno: ").strip()

        if (
            novo_nome == ""
            or nova_matricula_str == ""
            or nova_idade_str == ""
            or nova_turma_str == ""
            or novo_contato_str == ""
            or nova_nota_str == ""
        ):
            print("Preencha todos os campos!")
        else:
            nova_matricula = int(nova_matricula_str)

            matricula_duplicada = False
            for aluno in alunos:
                if aluno is not aluno_encontrado and aluno["matricula"] == nova_matricula:
                    matricula_duplicada = True
                    break

                if matricula_duplicada:
                    print("Já existe outro aluno com essa nova matrícula!")
                else:
                    aluno_encontrado["nome"] = novo_nome
                    aluno_encontrado["matricula"] = nova_matricula
                    aluno_encontrado["idade"] = int(nova_idade_str)
                    aluno_encontrado["turma"] = int(nova_turma_str)
                    aluno_encontrado["contato"] = int(novo_contato_str)
                    aluno_encontrado["nota"] = int(nova_nota_str)
                    print("Dados atualizados com sucesso!")

    elif escolha == "4":
        print("\n==== REMOVER ALUNO ====")
        codigo_str = input("Número da matrícula do aluno que deseja remover: ").strip()

        if not codigo_str.isdigit():
            print("Matrícula inválida! Digite apenas números.")
            continue

        codigo = int(codigo_str)
        aluno_encontrado = None

        for aluno in alunos:
            if aluno["matricula"] == codigo:
                aluno_encontrado = aluno
                break

        if aluno_encontrado is None:
            print("Matrícula não encontrada.")
        else:
            alunos.remove(aluno_encontrado)
            print("Aluno removido com sucesso!")

    elif escolha == "5":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida! Escolha entre 1 e 5.")