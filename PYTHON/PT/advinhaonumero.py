import random
import os

os.system("cls")

numerosecreto = random.randint(1, 100)
tentativas = 0

while True:
    palpite = int(input("Advinha o número: (1-100): "))
    tentativas += 1

    if palpite < numerosecreto:
        print("O numero é mais alto")

    elif palpite > numerosecreto:
        print("O numero é mais baixo")

    else:
        print(f"Acertaste em {tentativas} tentativas")
