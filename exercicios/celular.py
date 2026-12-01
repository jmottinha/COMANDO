class Celular:
    def __init__(self, marca, modelo, armazenamento, bateria= 100, ligado=False):
        self.marca = marca
        self.modelo = modelo
        self.armazenamento = armazenamento
        self.bateria = bateria
        self.ligado = ligado

def ligar(self):
    if self.bateria > 0:
        self.ligado = True
        print(f"{self.marca} {self.modelo} está ligado")
    else:
        print(f"{self.marca} {self.modelo} está sem bateria.")

def desligar(self):
    self.bateria = False
    print(f"{self.marca} {self.modelo} está desligado.")

def usar(self, consumo):
    if not self.ligado:
        print("O celular está desligado. ")
        return

def exibir (self):

    status = "ligado" if  self.ligado else "desligado"
    print(f"{self.marca} {self.modelo} // {self.armazenamento} GB / Bateria :{self.bateria} % / {status}")
