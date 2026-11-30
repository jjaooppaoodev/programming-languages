import random
import string
import os

os.system("cls")


def generate_password(length):
    characters = string.ascii_letters + string.digits + "!@#$%"
    return "".join(random.choice(characters) for _ in range(length))


length = int(input("How many characters do you want the password to have?: "))
print(generate_password(length))
