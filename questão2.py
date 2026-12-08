print("Segunda questão, Calculo do valor final da compra")
print()


valor_compra = float(input("Digite o valor da compra: R$ "))

print("1 - A vista em dinheiro ou Pix")
print("2 - A vista no cartão")
print("3 - Parcelado")
forma_pagamento = int(input("Escolha a forma de pagamento: "))

if forma_pagamento == 1:
    valor_final = valor_compra * 0.90
elif forma_pagamento == 2:
    valor_final = valor_compra * 0.95
elif forma_pagamento == 3:
    parcelas = int(input("Digite o número de parcelas: "))
    if parcelas >= 4:
        valor_final = valor_compra * 1.15
    else:
        valor_final = valor_compra

print(f"Valor final a pagar: R$ {valor_final:.2f}")
