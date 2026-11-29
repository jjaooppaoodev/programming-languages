import random
import os

os.system("cls")


computador = random.choice(["pedra", "papel", "tesoura"])
  user = input("Escolhe pedra,papel ou tesoura: ").lower()


print(f"O computador escolheu {computador}")

if user == computador:
    print("Empate")
elif user == "pedra" and computador == "tesoura":
    print("Tu ganhaste!")
elif user == "tesoura" and computador == "papel":
    print("Tu ganhaste!")
elif user == "papel" and computador == "pedra":
    print("Tu ganhaste!")

else:
    print("Tu perdeste:c")

