# 1 e 2. Lista de dicionários com as chaves solicitadas
filmes = [
    {
        "codigo": "F001",
        "titulo": "Toy Story",
        "genero": "Animação",
        "duracao": 81
    },
    {
        "codigo": "F002",
        "titulo": "Interestelar",
        "genero": "Ficção científica",
        "duracao": 169
    },
    {
        "codigo": "F003",
        "titulo": "Divertida Mente",
        "genero": "Animação",
        "duracao": 95
    }
]

# 3. Mostre apenas o título do segundo filme (índice 1)
print("Título do segundo filme:", filmes[1]["titulo"])

# 4. Altere a duração do primeiro filme (índice 0)
filmes[0]["duracao"] = 85

# 5. Percorra a lista apresentando código, título e duração
print("\n--- LISTA DE FILMES ---")
for filme in filmes:
    print("Código:", filme["codigo"], "| Título:", filme["titulo"], "| Duração:", filme["duracao"], "min")