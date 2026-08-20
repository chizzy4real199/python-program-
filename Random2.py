import random

while True:

    number = random.randint(1, 1000)

    print("\nI have a number between 1 and 1000.")
    print("Can you guess my number?")
    print("Please type your first guess.")

    while True:

        guess = int(input("Guess: "))

        if guess < number:
            print("Too low. Try again.")

        elif guess > number:
            print("Too high. Try again.")

        else:
            print("Excellent! You guessed the number!")

            choice = input("Would you like to play again (y or n)? ")

            if choice.lower() != "y":
                print("Thanks for playing!")
                exit()

            