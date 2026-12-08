print("Primeira questão, pedindo um número e calculando o resultado da função")
print()

def calcular_resultado(numero):
    return 3 * numero**2 - 3


numero = float(input("Digite um número (pode ter casas decimais): "))
resultado = calcular_resultado(numero)
print(f"O resultado é: {resultado:.2f}")