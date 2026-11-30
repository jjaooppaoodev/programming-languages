import random
import string
import os

os.system("cls")


def gerar_palavrapasse(tamanho):
    caracters = string.ascii_letters + string.digits + "!@#$%"
    return "".join(random.choice(caracters) for _ in range(tamanho))


tamanho = int(input("Quantos caracteres queres que a palavrapasse tenha?: "))
print(gerar_palavrapasse(tamanho))
