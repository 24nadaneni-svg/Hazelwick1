import random

score = 0

print("Maths Quiz Game")
print("Answer 20 questions!\n")

for question in range(1, 21):
    num1 = random.randint(1, 12)
    num2 = random.randint(1, 12)

    operation = random.choice(["+", "-", "*", "/"])

    if operation == "+":
        answer = num1 + num2

    elif operation == "-":
        answer = num1 - num2

    elif operation == "*":
        answer = num1 * num2

    else:  # Division
        answer = num1
        num1 = num1 * num2  # Makes division come out as a whole number

    user_answer = float(input(f"Q{question}: {num1} {operation} {num2} = "))

    if user_answer == answer:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The answer was {answer}\n")

print(f"Game Over! Your final score is {score}/20")