#Exercício 2 — Organizando uma Biblioteca (Slide 33)

# 1 e 2. Lista com três dicionários de livros
livros = [
    {
        "codigo": "L001",
        "titulo": "Entendendo Algoritmos",
        "autor": "Aditya Y. Bhargava",
        "ano": 2017
    },
    {
        "codigo": "L002",
        "titulo": "Código Limpo",
        "autor": "Robert C. Martin",
        "ano": 2009
    },
    {
        "codigo": "L003",
        "titulo": "O Programador Pragmático",
        "autor": "Andrew Hunt",
        "ano": 1999
    }
]

# 3. Mostre somente o título do segundo livro
print("Segundo livro:", livros[1]["titulo"])

# 4. Altere o ano do primeiro livro
livros[0]["ano"] = 2018

# 5. Utilize for para apresentar título e autor de todos os livros
print("\n--- ACERVO DA BIBLIOTECA ---")
for livro in livros:
    print("Título:", livro["titulo"], "| Autor:", livro["autor"])