from funcao_celular import Celular

def main():
    
    celular1 = Celular("Apple", "iPhone 15", 128, 85, True)

    
    celular2 = Celular(
        modelo="Galaxy S24",
        marca="Samsung",
        ligado=True,
        armazenamento=256,
        bateria=60
    )

    
    celular3 = Celular("Motorola", "Edge 50", 512)

    
    for celular in (celular1, celular2, celular3):
        celular.exibir_info()


if __name__ == "__main__":
    main()
