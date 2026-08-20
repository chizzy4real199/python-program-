import random

def generate_question():
    num1 = random.randint(0, 9)
    num2 = random.randint(0, 9)

    while True:
        answer = int(input(f"How much is {num1} times {num2}? "))

        if answer == num1 * num2:
            print("Very good!\n")
            break
        else:
            print("No. Please try again.\n")

while True:
    generate_question()