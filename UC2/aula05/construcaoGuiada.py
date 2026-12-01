# 1. Criar uma lista com dois filmes em formato de dicionário
# 2. Solicitar: codigo, titulo e duracao

filmes = [
    {
        "filme" : "Vingadores",
        "codigo" : "F001",
        "titulo" : "Vingadores",
        "duracao" : "120"
    },
    {
        "filme" : "Vingadores a Era de Ultron",
        "codigo" : "F002",
        "titulo" : "Vingadores a Era de Ultron",
        "duracao" : "120"
    }
]

# 3. Validação do Código (não vazio e não duplicado)
while True:
    codigo = input("Insira o código do filme: ").strip()

    if codigo == "":
        print("Erro: Código inválido! O código não pode estar vazio. Digite novamente.\n")
    else:
        codigo_encontrado = False
        for item in filmes:
            if item["codigo"].lower() == codigo.lower():
                codigo_encontrado = True
                break
        
        if codigo_encontrado:
            print("Erro: Este código já existe! Digite novamente.\n")
        else:
            print("Código registrado com sucesso!\n")
            break

# 4. Validação do Título (não vazio e não duplicado)
while True:
    titulo = input("Insira qual é o título do filme: ").strip()

    if titulo == "":
        print("Erro: Título inválido! O título não pode estar vazio. Digite novamente.\n")
    else:
        titulo_encontrado = False
        for item in filmes:
            if item["titulo"].lower() == titulo.lower():
                titulo_encontrado = True
                break
        
        if titulo_encontrado:
            print("Erro: Este título de filme já está cadastrado! Digite novamente.\n")
        else:
            print("Título registrado com sucesso!\n")
            break

# 5. Solicitação da Duração
duracao = input("Insira qual é a duração do filme: ").strip()

# 6. Criar o dicionário do novo filme e adicionar à lista
novo_filme = {
    "filme": titulo,
    "codigo": codigo,
    "titulo": titulo,
    "duracao": duracao
}

filmes.append(novo_filme)
print("\nFilme adicionado com sucesso à lista de filmes!")

# Exibindo a lista atualizada para conferência
print("\nLista atualizada de filmes:")
for f in filmes:
    print(f)