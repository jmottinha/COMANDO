class Produto:

    def __init__(self, nome: str, preco: float, estoque: int):
        
 
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
   
    def adicionar_estoque(self, quantidade: int) -> bool:
        if quantidade < 0:
            print("A quantidade que você tentou colocar é menor ou igual o zero!")
            return False    
        else:
            self.estoque += quantidade
            print(f"Parabéns! Você adicionou {quantidade} de produtos no estoque!")
            return True

    
    
    def remover_estoque(self, quantidade: int) -> bool:
        if quantidade < 0:
            print("A quantidade que você tentou remover é menor ou igual o zero!")
            return False
        
        elif quantidade > self.estoque:
            print("A quantidade que você tentou remover é maior que o estoque disponível!")
            return False
        
        else:
            self.estoque -= quantidade
            print(f"Parabéns! Você removeu {quantidade} produtos do estoque com sucesso!")
            return quantidade

    
    
    def calcular_valor_total(self) -> float:
        return self.preco * self.estoque





