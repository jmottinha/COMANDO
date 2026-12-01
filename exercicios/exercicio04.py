def validar_titulo(titulo):
    if titulo == "":
        return False
    else:
        return True


while True:
    digite_titulo = input("Insira o Título: ").strip()


    if validar_titulo(digite_titulo):
        print(digite_titulo)
        print("Filme Válido")
        break
    else:
        print("Título Obrigatório")
        

            

