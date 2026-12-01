import random

choices = ["rock", "paper", "scissors"]

player = input("Choose rock, paper, or scissors: ").lower()

computer = random.choice(choices)

print("You chose:", player)
print("Computer chose:", computer)

if player == computer:
    print("It's a tie!")

elif player == "rock":
    if computer == "scissors":
        print("You win! 🎉")
    else:
        print("Computer wins! 😭")

elif player == "paper":
    if computer == "rock":
        print("You win! 🎉")
    else:
        print("Computer wins! 😭")

elif player == "scissors":
    if computer == "paper":
        print("You win! 🎉")
    else:
        print("Computer wins! 😭")

else:
    print("Invalid choice!")
