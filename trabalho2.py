def atualizar_cadastro(nome, matricula):
    codigo = input( "Número da matricula que deseja atualizar: ").strip
    
    matricula_encontrada = matricula
    

    if matricula_encontrada is None:
        print("Matricula não encontrada.")
        return False
    else:
        print("\nDADOS ATUAIS:")
            alunos([matricula_encontrada])
        return 


def remover_aluno(nome, matricula):
    codigo = input(
        "Código da matricula que deseja remover: "
    ).strip()

    matricula_encontrada = matricula

    if matricula_encontrada is None:
        print("Aluno não encontrado.")
        return False


    confirmacao = input(
        "Digite S para confirmar a exclusão: "
    ).strip().upper()

    if confirmacao != "S":
        print("Exclusão cancelada.")
        return False

    matricula.remove(matricula_encontrada)

    return True