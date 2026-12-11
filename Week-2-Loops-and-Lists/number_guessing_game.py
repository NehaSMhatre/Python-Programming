
# Task 3: Number Guessing Game

import random

secret_number = random.randint(1, 100)
tries = 0

print("Guess the number between 1 and 100!")

while True:
    guess = int(input("Enter your guess: "))
    tries += 1

    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("Correct! You guessed the number in", tries, "tries.")
        break
