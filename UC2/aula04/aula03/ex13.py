#13. Classificação de valores

duracoes = [95, 142, 110, 165, 120]
acima_duas_horas = 0

for duracao in duracoes:
    if duracao > 120:
        print(duracao, "min -> Supera 120 minutos.")
        acima_duas_horas += 1
    else:
        print(duracao, "min -> Não supera 120 minutos.")

print("Total de filmes com mais de 120 minutos:", acima_duas_horas)