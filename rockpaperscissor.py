import random
list1 = ["rock", "paper", "scissors"]
ymark = 0
cmark = 0
for i in range(5):
    computer = random.choice(list1) #The computer randomly selects one option (rock, paper, or scissors) from list1.
    your = input("rock paper scissors:")
    print("Computer output ", computer)
    if your != "rock" and your != "paper" and your != "scissors":
        print("invalid input")
    elif your == computer:
        print("its a tie")
    elif ((your == "rock" and computer == "paper") or (your == "paper" and computer == "scissors") or (your == "scissors" and computer == "rock")):
        cmark += 1
        print("computer wins")
    else:
        ymark += 1
        print("You win")


if cmark > ymark:
    print("Computer is the winner, better luck next time")
elif ymark > cmark:
    print("Congratulations, you are the winner")
else:
    cmark == ymark
    print("Its a tie")





