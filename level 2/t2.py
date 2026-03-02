import random

def number_guesser():
    low = int(input("Enter range start: "))
    high = int(input("Enter range end: "))
    number = random.randint(low, high)
    attempts = 0

    print(f"Guess the number between {low} and {high}!")
    while True:
        guess = int(input("Your guess: "))
        attempts += 1

        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print(f"🎉 Correct! The number was {number}. Attempts: {attempts}")
            break

number_guesser()