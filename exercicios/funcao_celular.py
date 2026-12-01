class Celular:
    def __init__(self, marca, modelo, armazenamento, bateria=100, ligado=False):
        self.marca = marca
        self.modelo = modelo
        self.armazenamento = armazenamento
        self.bateria = bateria
        self.ligado = ligado

    def ligar(self):
        if self.bateria > 0:
            self.ligado = True
            print(f"{self.marca} {self.modelo} ligado.")
        else:
            print("Sem bateria. Conecte o carregador antes de ligar.")

    def desligar(self):
        self.ligado = False
        print(f"{self.marca} {self.modelo} desligado.")

    def usar(self, consumo):
        if not self.ligado:
            print("O celular está desligado.")
            return

        self.bateria = max(0, self.bateria - consumo)
        print(f"Bateria atual: {self.bateria}%")

        if self.bateria == 0:
            self.desligar()

    def exibir_info(self):
        status = "Ligado" if self.ligado else "Desligado"
        print(f"{self.marca} {self.modelo} // {self.armazenamento}GB // Bateria: {self.bateria}% // {status}")


