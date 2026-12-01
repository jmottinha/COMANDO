import random

numero = random.randint(100000, 999999)
matricula = f"MAT-{numero}"


def remover_aluno():
    numero = random.randint(100000, 999999)
    matricula = f"MAT-{numero}"
    return input("Digite o Nmr da matricula: ")
    
if matricula == numero:
    print("Aluno Encontrado")

else: 
    print("Matrícula Inválida ou inexistente")



