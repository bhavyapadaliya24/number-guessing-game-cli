
from random import randint

print("Welcome to the Number Guessing Game!")
print("Good luck!")

try:
    with open("high_score.txt", "r") as file:
        high_score = int(file.read())

except (FileNotFoundError, ValueError):
    high_score = 0


while True:

    while True:
        print("\nChoose Difficulty Level:")
        print("1. Easy (1-10)")
        print("2. Medium (1-50)")
        print("3. Hard (1-100)")

        difficulty = input("Enter your choice (1-3): ").strip()

        if difficulty == "1":
            end_range = 10
            max_tries = 5
            score = 10
        elif difficulty == "2":
            end_range = 50
            max_tries = 7
            score = 20
        elif difficulty == "3":
            end_range = 100
            max_tries = 10
            score = 30
        else:
            print("Invalid choice! Please select a valid difficulty level.")
            continue

        break

    print(f"\nYou have {max_tries} attempts.")

    num = randint(1, end_range)
    user_num = -1
    tries = 0

    while tries < max_tries:
        user_input = input(f"\nEnter Number to Guess (1-{end_range}): ").strip()

        if not user_input.isdigit():
            print("Invalid Input! Please enter a number.")
            continue

        user_num = int(user_input)

        if user_num < 1 or user_num > end_range:
            print(f"Please enter a number between 1 and {end_range}.")
            continue

        tries += 1

        difference = abs(user_num - num)
        if difference <= 2:
            message = "You're very close!"
        elif difference <= 5:
            message = "You're close!"
        else:
            message = "You're far from the number."

        if user_num == num:
            print(f"\nYou guessed the number {num} in {tries} tries.")
           
            break

        
        elif user_num > num:
            score = max(0, score - 2)
            print("The number is smaller. Remaining tries:", max_tries - tries)
        else:
            score = max(0, score - 2)
            print(f"The number is bigger. Remaining tries: {max_tries - tries}")
            
        print(message)

    if tries == max_tries and user_num != num:
        print("\nGame Over! You've used all your attempts.")
        print(f"The correct number was {num}.")

    print(f"Your score: {score}")

    if high_score < score:
        high_score = score
        print("Congratulations! You've set a new high score!")

        with open("high_score.txt", "w") as file:
            file.write(str(high_score))

    print(f"Current High Score: {high_score}")


    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()

        if play_again == "yes" or play_again == "no":
            break

        print("Invalid choice! Please enter yes or no.")

    if play_again != "yes":
        print("Thank you for playing! Goodbye!")
        break
