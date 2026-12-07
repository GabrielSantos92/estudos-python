valor = float(input("Digite o valor do produto: "))

if valor > 500:
    desconto = valor * 0.10
elif valor > 200:
    desconto = valor * 0.05
else:
    desconto = 0

valor_final = valor - desconto

print(f"Desconto aplicado: R${desconto:.2f}")
print(f"Valor final do produto: R${valor_final:.2f}")