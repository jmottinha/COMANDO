#Exercício 3 — Cadastro de Alunos (Slide 34)

# 1. Comece com uma lista vazia
alunos = []

# 2. Repetição para solicitar os dados de três alunos
for i in range(3):
    print(f"\n--- Cadastro do {i + 1}º Aluno ---")
    matricula = input("Matrícula: ").strip()
    nome = input("Nome: ").strip()
    idade = int(input("Idade: "))  # Armazenada como número inteiro

    # 3. Crie um novo dicionário a cada repetição e adicione com append()
    novo_aluno = {
        "matricula": matricula,
        "nome": nome,
        "idade": idade
    }
    alunos.append(novo_aluno)

# 4. Apresente os dados de todos os alunos utilizando for
print("\n=== ALUNOS CADASTRADOS ===")
for aluno in alunos:
    print("Matrícula:", aluno["matricula"], "| Nome:", aluno["nome"], "| Idade:", aluno["idade"], "anos")

# 5. Mostre a quantidade total de alunos cadastrados usando len()
print("\nTotal de alunos cadastrados:", len(alunos))