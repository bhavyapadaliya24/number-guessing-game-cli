
from random import randint

num = randint(1, 10)

print("Welcome to the Number Guessing Game!")
print("You have only 5 attempts.")
print("Good luck!")

user_num = -1
tries = 0
max_tries = 5

while tries < max_tries:

    user_input = input("\nEnter Number to Guess (1-10): ").strip()

    if not user_input.isdigit():
        print("Invalid Input! Please enter a number.")
        continue

    user_num = int(user_input)

    if user_num < 1 or user_num > 10:
        print("Please enter a number between 1 and 10.")
        continue

    tries += 1

    if user_num == num:
        print(f"\nYou have guessed the number {num} in {tries} tries.")
        break

    elif user_num > num:
        print("The number is smaller. Remaining tries:", max_tries - tries)

    else:
        print("The number is bigger. Remaining tries:", max_tries - tries)

if tries == max_tries and user_num != num:
    print(f"\nGame Over! You've used all your attempts.")
    print(f"The correct number was {num}.")
