import random

print("Olá, seja bem-vindo ao jogo de adivinhar o número!")
print("O objetivo do jogo é simples: você deve tentar adivinhar um número que eu escolhi aleatoriamente entre 1 e 100.")
print("Você terá 10 tentativas para acertar o número correto. Boa sorte!\n")
input("Pressione Enter para começar...")

numero_secreto = random.randint(1, 100)
tentativas = 0
max_tentativas = 10

while tentativas < max_tentativas:
    try:
        palpite = int(input("Digite o seu palpite: "))
    except ValueError:
        print("Por favor, digite um número válido.\n")
        continue

    tentativas += 1

    if palpite < numero_secreto:
        print("Muito baixo!")
    elif palpite > numero_secreto:
        print("Muito alto!")
    else:
        print(
            f"Parabéns! Você acertou o número {numero_secreto} em {tentativas} tentativas!\n")
        break

    if tentativas < max_tentativas:
        print(
            f"Você tem {max_tentativas - tentativas} tentativas restantes.\n")
    else:
        print(
            f"Suas tentativas acabaram! O número secreto era {numero_secreto}.\n")
