#11. Adicionando registros

produtos = ["Teclado", "Mouse"]
novo_produto = input("Digite o nome do terceiro produto: ")

produtos.append(novo_produto)

for produto in produtos:
    print("Produto:", produto)