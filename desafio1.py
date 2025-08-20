# DESAFIO 1 - Calcular valor do frete com base no peso
peso = float(input("Digite o peso da encomenda (em kg): "))

if peso <= 1:
    frete = 5
elif peso <= 5:
    frete = 10
else:
    frete = 20

print(f"O valor do frete é: R${frete}")
