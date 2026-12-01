#06. Classificação de nota

nota = float(input("Digite a nota (0 a 10): "))

if nota >= 9:
    print("Excelente.")
elif nota >= 6:
    print("Aprovado.")
else:
    print("Precisa revisar.")