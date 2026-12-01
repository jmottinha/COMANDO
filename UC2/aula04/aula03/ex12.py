#12. Removendo com segurança

filmes = ["Matrix", "Avatar", "Shrek"]
remover_filme = input("Digite o título do filme para remover: ")

if remover_filme in filmes:
    filmes.remove(remover_filme)
    print("Filme removido com sucesso!")
else:
    print("Registro não encontrado.")

print("Lista final:", filmes)