# DESAFIO 2 - Contar consoantes em uma string
texto = input("Digite uma frase: ")

consoantes = "bcdfghjklmnpqrstvwxyz"
contador = 0

for letra in texto.lower():
    if letra in consoantes:
        contador += 1

print(f"Número de consoantes: {contador}")
