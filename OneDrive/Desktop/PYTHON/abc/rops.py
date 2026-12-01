import random
choices = ["rock", "paper", "scissor"]
player = input( "choose rock, paper or scissor:" )
computer = random.choice(choices)
print( "you chose:", player )
print( "computer chose:", computer )
if player == computer:
    print(" its a tie! ")
elif player == "rock":
    if computer == "paper":
        print("computer wins!")
    else:
         print("you win")
elif player == "paper":
    if computer == "scissor":
        print("computer wins!")
    else:
        print("you win")
elif player == "scissor":
    if computer == "rock":
        print("computer wins!")
    else:
        print("you win")

else:
    print("invalid input")

command = ""
while command != "quit":    