import random

exact_number = random.randint(100, 200)
attempts = 0

while attempts < 3:
    guess = int(input(f"{attempts + 1}/3 Enter any number between 100 and 200: "))
    attempts += 1

    if guess == exact_number:
        print("You won the game, congrats!")
        break
    elif guess > exact_number:
        print("Please guess a lower number")
    else:
        print("Please enter a higher number")

if attempts == 3 and guess != exact_number:
    print(f"You lose the game. The correct number was {exact_number}.")
    