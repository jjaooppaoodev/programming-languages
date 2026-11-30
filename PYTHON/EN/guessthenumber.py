import random
import os

os.system("cls")

secretnumber = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Guess the number: (1-100): "))
    attempts += 1

    if guess < secretnumber:
        print("The number is higher")

    elif guess > secretnumber:
        print("The number is lower")

    else:
        print(f"You got it in {attempts} attempts!")
