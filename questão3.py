print("Terceira questão, solicitação de 12 numeros")
print()

numeros = []

for i in range(12):
    numero = float(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)

numeros.sort()

print("Os 10 valores do meio são:")

for i in range(1, 11):
    print(numeros[i])