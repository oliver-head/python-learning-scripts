import random

number = random.randint(1, 100)
attempts = 0

print("I'm thinking of a number between 1 and 100.")

while True:
    guess = input("Take a guess (or type quit): ").strip()
    if guess.lower() == "quit":
        print("The number was", number)
        break
    if not guess.isdigit():
        print("Please enter a number.")
        continue

    guess = int(guess)
    attempts += 1
    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print("You got it in", attempts, "guesses!")
        break
