# Rock Paper Scissor Game

import random

while True:

    computer = random.choice([1, -1, 0])

    youstr = input("Enter your choice Rock, Paper, Scissor: ").lower()

    youdict = {"rock": 1, "paper": -1,"scissor": 0}

    reverseDict = {1: "Rock",-1: "Paper",0: "Scissor"}
    if youstr not in youdict:
        print("Please enter valid input")
        continue

    you = youdict[youstr]
    print(f"\nYou chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")
    if computer == you:
        print("It's a Draw")
    else:
        if computer == 1 and you == -1:
            print("You Win!")
        elif computer == 1 and you == 0:
            print("You Lose!")
        elif computer == -1 and you == 0:
            print("You Win!")
        elif computer == -1 and you == 1:
            print("You Lose!")
        elif computer == 0 and you == 1:
            print("You Win!")
        elif computer == 0 and you == -1:
            print("You Lose!")
    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Game Over")
        break