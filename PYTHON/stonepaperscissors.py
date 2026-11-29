import random
import os

os.system("cls")


computer = random.choice(["stone", "paper", "scissors"])
user = input("Choose stone,paper or scissor: ").lower()


print(f"The computer chose {computer}")

if user == computer:
    print("draw")
elif user == "stone" and computer == "scissors":
    print("You win!")
elif user == "scissosr" and computer == "paper":
    print("You win!")
elif user == "paper" and computer == "stone":
    print("You win!")

else:
    print("You lost:c")
