#Exercício 1 — Cadastro de um Produto (Slide 32)

# 1 e 2. Dicionário preenchido diretamente no código
produto = {
    "codigo": "P001",
    "nome": "Teclado Mecânico",
    "preco": 250.00,
    "quantidade": 15
}

# 3. Mostre cada informação em uma linha acessando pelas chaves
print("Código:", produto["codigo"])
print("Nome:", produto["nome"])
print("Preço: R$", produto["preco"])
print("Quantidade:", produto["quantidade"])

# 4. Altere a quantidade disponível e apresente o novo valor
produto["quantidade"] = 12
print("Nova quantidade disponível:", produto["quantidade"])