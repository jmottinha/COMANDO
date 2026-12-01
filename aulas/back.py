filmes = [
    {
        "codigo": "F01",
        "titulo": "O Poderoso Chefão",
        "genero": "Crime, Drama",
        "duracao": 175
    } ,
    {
        
        "codigo": "F02",
        "titulo": "Forrest Gump: O Contador de Histórias",
        "genero": "Drama, Romance",
        "duracao": 142
    },
    {
        "codigo": "F03",
        "titulo": "A Origem",
        "genero": "Ação, Ficção Científica",
        "duracao": 148
    },
    {
        "codigo": "F04",
        "titulo": "O Senhor dos Anéis: A Sociedade do Anel",
        "genero": "Aventura, Fantasia",
        "duracao": 178
    },
    {
        "codigo": "F05",
        "titulo": "Pulp Fiction: Tempo de Violência",
        "genero": "Crime, Drama",
        "duracao": 154
    }  
]

print(filmes[1]["titulo"])

for filme in filmes:
    print("Codigo: ", filme["codigo"])
    print("--------------------------------------------")
    print("titulo: ", filme["titulo"])
    print("--------------------------------------------")
    print("duração: ", filme["duracao"])