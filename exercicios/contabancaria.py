

class Conta:
    def __init__(self, numero, titular, saldo=0):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f"Depositado: R${valor:.2f}. Novo saldo: R${self.saldo:.2f}")
        else:
            print(f"Valor de depósito deve ser positivo.")
            return False

    def sacar(self, valor):
        if 0 < valor <= self.saldo:
            self.saldo -= valor
            print(f"Sacado: R${valor:.2f}. Novo saldo: R${self.saldo:.2f}")
        else:
            print(f"Saldo insuficiente ou valor inválido para saque.")
            return False

    def consultar_saldo(self):
        print(f"Saldo atual: R${self.saldo:.2f}")


