from pathlib import Path
from funcoes import executar_menu


if __name__ == "__main__":
    filmes = []
    classificacoes = ("L", "10", "12", "14", "16", "18")

    # Localiza o CSV na mesma pasta deste arquivo, independentemente de onde o terminal foi aberto.
    caminho_csv = Path(__file__).resolve().parent / "filmes.csv"

    executar_menu(filmes, classificacoes, caminho_csv)