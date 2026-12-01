from cod_disp import Produto

def main():

    produto1 = Produto("Teclado", 150.00, 10)
    res1 = produto1.remover_estoque(0)
    print(f"Resultado da remoção de estoque: {res1}")
    
    
    produto2 = Produto("Mouse", 80.00, 20)
    res2 = produto2.remover_estoque(0)
    print(f"Resultado da remoção de estoque: {res2}")
    

    for produto in (produto1, produto2):
        print(f"Produto: {produto.nome}, Preço: {produto.preco}, Estoque: {produto.estoque}")


    print("=====================================================================================")
    print(f"Valor total do estoque do {produto1.nome}: R${produto1.calcular_valor_total():.2f}")
    print(f"Valor total do estoque do {produto2.nome}: R${produto2.calcular_valor_total():.2f}")
    


if __name__ == "__main__":
    main()