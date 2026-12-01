#1. Crie uma função que se chame calcular_total
#2. Crie dois parâmetros, sendo eles: qtd_prod, preco_unitario 
#3. A função DEVERÁ retornar o valor total

def calcular_total(qtd_prod, preco_unitario):
    return qtd_prod + preco_unitario

valor_total1 = calcular_total(5, 10)
valor_total2 = calcular_total(2, 20)

print(valor_total1)
print(valor_total2)