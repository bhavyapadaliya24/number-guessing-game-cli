

from random import randint

num = randint(1, 10)

print("Welcome to the Number Guessing Game!")

user_num = -1
tries = 0

while True:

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
        print("The number is smaller.")

    else:
        print("The number is bigger.")
