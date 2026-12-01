class veiculo: # Classe
   
    def __init__( # Inicializador
            self,
            marca: str = "",
            modelo: str = "",
            ano: int = 0,
            preco: float = 0.0,
            ligado: bool = False,
    ): 
    self.marca = marca # Atributos
    self.modelo = modelo
        





def ligar(self): #Metódo
    if not self.ligado:
        self.ligado = True
        print(f"{self.modelo} agora está ligado")
    else:
        print(f"{self.modelo} ja estava ligado")

def desligar(self):
    self.ligado = False
    print(f"{self.modelo} foi desligado") 