from pathlib import Path
from funcoes import executar_menu, ler_filmes_csv


if __name__ == "__main__":
    filmes = []
    classificacoes = ("L", "10", "12", "14", "16", "18")

    # Localiza o CSV junto a este arquivo, mesmo com o terminal em outra pasta.
    caminho_csv = (
        Path(__file__).resolve().parent / "filmes.csv"
    )
    

    try:
        filmes = ler_filmes_csv(caminho_csv, classificacoes)

    except (OSError, UnicodeError, ValueError, csv.Error) as erro:
        print("Não foi possível carregar o cadastro", erro)
        print("Confira o CSV antes de iniciar novamente.")

    else:    
        executar_menu(filmes, classificacoes, caminho_csv)
