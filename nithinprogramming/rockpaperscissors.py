player_score=0
computer_score=0
import random
 
player = input("rock, paper or scissors? ").lower()
while player_score<2 and computer_score<2:
    while player != "rock"and player!="paper"and player !="scissors":
       player = input("rock, paper or scissors?").lower()
    
    number = random.randint(1, 3)
    if number == 1:
        computer = "rock"
    elif number == 2:
        computer = "paper"
    else:
        computer = "scissors"
    print("Computer chose", computer)
    if player == computer:
        print("It's a draw!")
    elif (player == "rock" and computer == "scissors") or \
        (player == "paper" and computer == "rock") or \
        (player == "scissors" and computer == "paper"):
        print("You win!")
        player_score = player_score+1
    else:
        print("You lose!")
    computer_score = computer_score+1