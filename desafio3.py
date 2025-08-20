# DESAFIO 3 - Jogo de adivinhação com dicas
import random

numero_secreto = random.randint(1, 100)
tentativas = 0

while True:
    tentativa = int(input("Adivinhe o número entre 1 e 100: "))
    tentativas += 1
    diferenca = abs(tentativa - numero_secreto)

    if tentativa == numero_secreto:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        break
    elif diferenca > 30:
        print("Muito frio")
    elif diferenca > 15:
        print("Frio")
    elif diferenca > 5:
        print("Quente")
    else:
        print("Muito quente")
