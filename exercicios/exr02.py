livros = [
    {
        "codigo": "FAW00",
        "titulo": "Café com Deus Pai",
        "autor": "Júnior Rostirola.",
        "ano": 2007
    },
    {
        "codigo": "FAW01",
        "titulo": "O menino do pijama listrado",
        "autor": "John Boyne.",
        "ano": 2006
    },
    {
        "codigo": "FAW00",
        "titulo": "O Vendedor de Sonhos",
        "autor": "Augusto Cury",
        "ano": 2008
    }
]


print("Segundo livro:", livros[1]["titulo"])





for livro in livros:
    print("Código: ", livro["codigo"])
    print("========================================")
    print("Título: ", livro["titulo"])
    print("========================================")
    print("Autor: ", livro["autor"])
    print("========================================")
    print("Ano de Lançamento: ", livro["ano"])
    print()
    print("-------------------//-------------------")
           

    
        
