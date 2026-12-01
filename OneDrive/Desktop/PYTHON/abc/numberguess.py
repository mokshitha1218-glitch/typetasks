import random
number = random.randint(1,100)
print("lets play number guessing game")
print("i have selected a number between 1 to 100")
while True:
    guess = int(input("enter your guess:"))
    if guess < number:
        print("too low")
    elif number < guess:
        print("too high") 
    else:
        print("you win!")   

