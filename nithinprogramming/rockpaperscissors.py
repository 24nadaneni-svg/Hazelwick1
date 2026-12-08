import random


player = input("rock, paper or scissors? ").lower()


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

else:

print("You lose!")