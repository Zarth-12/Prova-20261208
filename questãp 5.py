print("Quinta questão, peso e altura de 25000 pessoas")
print()

import csv

alturas = []

with open("hw_25000.csv", "r") as arquivo:
    leitor = csv.reader(arquivo)

    for linha in leitor:
        try:
            altura = float(linha[1])
            alturas.append(altura)
        except ValueError:
            continue
menor = min(alturas)
maior = max(alturas)
media = sum(alturas) / len(alturas)

print(f"A Menor altura existente no arquivo é: {menor}")
print(f"A maior altura existende no arquivo é: {maior}")
print(f"A média das alturas do arquivo é: {media}")